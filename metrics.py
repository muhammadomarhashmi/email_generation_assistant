"""
Three custom evaluation metrics for the Email Generation Assistant.

Metric 1 – Fact Inclusion Score (automated + LLM-as-Judge)
    Measures whether every key fact from the input is present in the generated
    email. Uses an LLM judge to verify semantically equivalent inclusions.

Metric 2 – Tone Alignment Score (LLM-as-Judge with rubric)
    Assesses whether the email consistently matches the requested tone.
    An LLM judge scores five dimensions (vocabulary, formality, emotional
    register, sentence rhythm, and consistency) on a 1-5 scale.

Metric 3 – Professional Quality Score (hybrid: automated + LLM-as-Judge)
    Evaluates structural professionalism: presence of subject line, greeting,
    body paragraphs, closing, plus LLM-judged grammar/fluency and conciseness.
"""

import json
import re

from openai import OpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, JUDGE_MODEL


def _get_judge_client() -> OpenAI:
    return OpenAI(base_url=OPENROUTER_BASE_URL, api_key=OPENROUTER_API_KEY)


def _call_judge(messages: list[dict], max_tokens: int = 1024) -> dict:
    """Call the judge LLM with JSON mode enforced, retry once on failure."""
    client = _get_judge_client()

    for attempt in range(2):
        response = client.chat.completions.create(
            model=JUDGE_MODEL,
            messages=messages,
            temperature=0.0,
            max_tokens=max_tokens,
            response_format={"type": "json_object"},
        )

        content = response.choices[0].message.content
        if content is None:
            if attempt == 0:
                continue
            return None

        raw = content.strip()
        raw = re.sub(r"^```(?:json)?\s*", "", raw)
        raw = re.sub(r"\s*```$", "", raw)

        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            if attempt == 0:
                continue
            return None

    return None


# ── Metric 1: Fact Inclusion Score ──────────────────────────────────────────

FACT_JUDGE_SYSTEM = (
    "You are a precise, impartial evaluator. "
    "You MUST respond with a single valid JSON object and nothing else."
)

FACT_JUDGE_PROMPT = """Evaluate which KEY FACTS are present in the GENERATED EMAIL (verbatim or semantically equivalent).

You MUST return a JSON object in this exact format:
{{
  "fact_results": [
    {{"fact": "original fact text", "included": true, "evidence": "brief quote or explanation"}},
    ...
  ]
}}

KEY FACTS:
{facts}

GENERATED EMAIL:
{email}

Return ONLY the JSON object."""


def fact_inclusion_score(key_facts: list[str], generated_email: str) -> dict:
    facts_text = "\n".join(f"{i+1}. {f}" for i, f in enumerate(key_facts))

    result = _call_judge(
        messages=[
            {"role": "system", "content": FACT_JUDGE_SYSTEM},
            {"role": "user", "content": FACT_JUDGE_PROMPT.format(facts=facts_text, email=generated_email)},
        ],
    )

    if result and "fact_results" in result:
        fact_results = result["fact_results"]
        included_count = sum(1 for fr in fact_results if fr.get("included"))
        score = included_count / len(key_facts) if key_facts else 0.0
    else:
        score = 0.0
        fact_results = [{"fact": f, "included": False, "evidence": "Judge returned no response"} for f in key_facts]

    return {"score": round(score, 3), "details": fact_results}


# ── Metric 2: Tone Alignment Score ─────────────────────────────────────────

TONE_JUDGE_SYSTEM = (
    "You are an expert writing coach and impartial evaluator. "
    "You MUST respond with a single valid JSON object and nothing else."
)

TONE_JUDGE_PROMPT = """Evaluate whether the GENERATED EMAIL matches the REQUESTED TONE.

Score each dimension on a 1-5 scale (1=poor, 5=excellent).

You MUST return a JSON object in this exact format:
{{
  "vocabulary_choice": 4,
  "formality_level": 4,
  "emotional_register": 3,
  "sentence_rhythm": 4,
  "consistency": 5,
  "justification": "brief explanation"
}}

REQUESTED TONE: {tone}

GENERATED EMAIL:
{email}

Return ONLY the JSON object."""

TONE_DIMENSIONS = [
    "vocabulary_choice",
    "formality_level",
    "emotional_register",
    "sentence_rhythm",
    "consistency",
]


def tone_alignment_score(tone: str, generated_email: str) -> dict:
    result = _call_judge(
        messages=[
            {"role": "system", "content": TONE_JUDGE_SYSTEM},
            {"role": "user", "content": TONE_JUDGE_PROMPT.format(tone=tone, email=generated_email)},
        ],
        max_tokens=512,
    )

    if result and any(d in result for d in TONE_DIMENSIONS):
        scores = [result.get(d, 3) for d in TONE_DIMENSIONS]
        normalized = sum(scores) / (5 * 5)
    else:
        result = {d: 0 for d in TONE_DIMENSIONS}
        result["justification"] = "Judge returned no response"
        normalized = 0.0

    return {"score": round(normalized, 3), "details": result}


# ── Metric 3: Professional Quality Score ───────────────────────────────────

QUALITY_JUDGE_SYSTEM = (
    "You are an expert business writing editor and impartial evaluator. "
    "You MUST respond with a single valid JSON object and nothing else."
)

QUALITY_JUDGE_PROMPT = """Evaluate the GENERATED EMAIL on these three dimensions (1-5 scale, 1=poor, 5=excellent):

1. Grammar & Fluency: Free of grammatical errors, awkward phrasing, and typos?
2. Conciseness: Communicates its message without unnecessary verbosity?
3. Clarity of Call-to-Action: Has a clear next step or closing?

You MUST return a JSON object in this exact format:
{{
  "grammar_fluency": 4,
  "conciseness": 4,
  "clarity_of_cta": 3,
  "justification": "brief explanation"
}}

GENERATED EMAIL:
{email}

Return ONLY the JSON object."""

QUALITY_DIMENSIONS = ["grammar_fluency", "conciseness", "clarity_of_cta"]


def _structural_checks(email: str) -> dict:
    has_subject = bool(re.search(r"(?i)^subject:", email, re.MULTILINE))
    has_greeting = bool(re.search(r"(?i)^(dear |hi |hello |hey |team|good (morning|afternoon|evening))", email, re.MULTILINE))
    has_closing = bool(re.search(
        r"(?i)(regards|sincerely|best|cheers|thank|warm|respectfully|yours)",
        email[-300:] if len(email) > 300 else email,
    ))

    paragraphs = [p.strip() for p in email.split("\n\n") if p.strip()]
    has_body = len(paragraphs) >= 3

    return {
        "has_subject_line": has_subject,
        "has_greeting": has_greeting,
        "has_closing": has_closing,
        "has_structured_body": has_body,
    }


def professional_quality_score(generated_email: str) -> dict:
    structural = _structural_checks(generated_email)
    struct_score = sum(structural.values()) / 4

    result = _call_judge(
        messages=[
            {"role": "system", "content": QUALITY_JUDGE_SYSTEM},
            {"role": "user", "content": QUALITY_JUDGE_PROMPT.format(email=generated_email)},
        ],
        max_tokens=512,
    )

    if result and any(d in result for d in QUALITY_DIMENSIONS):
        llm_scores = [result.get(d, 3) for d in QUALITY_DIMENSIONS]
        llm_normalized = sum(llm_scores) / (5 * 3)
    else:
        result = {d: 0 for d in QUALITY_DIMENSIONS}
        result["justification"] = "Judge returned no response"
        llm_normalized = 0.0

    combined = 0.4 * struct_score + 0.6 * llm_normalized

    return {
        "score": round(combined, 3),
        "details": {
            "structural": structural,
            "structural_score": round(struct_score, 3),
            "llm_quality": result,
            "llm_quality_score": round(llm_normalized, 3),
        },
    }
