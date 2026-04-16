import json
import os
import time

from email_generator import generate_email, get_client
from test_scenarios import SCENARIOS
from metrics import fact_inclusion_score, tone_alignment_score, professional_quality_score
from config import MODEL_A, MODEL_B


def evaluate_model(model: str, client, scenarios: list[dict]) -> list[dict]:
    results = []
    for scenario in scenarios:
        print(f"  Scenario {scenario['id']}: {scenario['intent'][:50]}...")

        generated = generate_email(
            intent=scenario["intent"],
            key_facts=scenario["key_facts"],
            tone=scenario["tone"],
            model=model,
            client=client,
        )

        time.sleep(1)

        print("    Scoring Fact Inclusion...")
        m1 = fact_inclusion_score(scenario["key_facts"], generated)
        time.sleep(0.5)

        print("    Scoring Tone Alignment...")
        m2 = tone_alignment_score(scenario["tone"], generated)
        time.sleep(0.5)

        print("    Scoring Professional Quality...")
        m3 = professional_quality_score(generated)
        time.sleep(0.5)

        results.append({
            "scenario_id": scenario["id"],
            "intent": scenario["intent"],
            "tone": scenario["tone"],
            "generated_email": generated,
            "reference_email": scenario["reference_email"],
            "metrics": {
                "fact_inclusion": {"score": m1["score"], "details": m1["details"]},
                "tone_alignment": {"score": m2["score"], "details": m2["details"]},
                "professional_quality": {"score": m3["score"], "details": m3["details"]},
            },
        })

    return results


def compute_summary(results: list[dict]) -> dict:
    n = len(results)
    avg_fact = sum(r["metrics"]["fact_inclusion"]["score"] for r in results) / n
    avg_tone = sum(r["metrics"]["tone_alignment"]["score"] for r in results) / n
    avg_quality = sum(r["metrics"]["professional_quality"]["score"] for r in results) / n
    avg_overall = (avg_fact + avg_tone + avg_quality) / 3

    return {
        "num_scenarios": n,
        "avg_fact_inclusion": round(avg_fact, 3),
        "avg_tone_alignment": round(avg_tone, 3),
        "avg_professional_quality": round(avg_quality, 3),
        "avg_overall": round(avg_overall, 3),
    }


def run_full_evaluation():
    os.makedirs("output", exist_ok=True)
    client = get_client()

    print(f"\n{'='*60}")
    print(f"Evaluating Model A: {MODEL_A}")
    print(f"{'='*60}")
    results_a = evaluate_model(MODEL_A, client, SCENARIOS)
    summary_a = compute_summary(results_a)

    print(f"\n{'='*60}")
    print(f"Evaluating Model B: {MODEL_B}")
    print(f"{'='*60}")
    results_b = evaluate_model(MODEL_B, client, SCENARIOS)
    summary_b = compute_summary(results_b)

    output = {
        "metric_definitions": {
            "fact_inclusion": {
                "name": "Fact Inclusion Score",
                "description": (
                    "Measures whether every key fact from the input is present in the "
                    "generated email. An LLM judge evaluates each fact for semantic "
                    "inclusion and returns per-fact verdicts."
                ),
                "scale": "0.0 to 1.0 (fraction of facts included)",
                "method": "LLM-as-Judge with structured JSON output",
            },
            "tone_alignment": {
                "name": "Tone Alignment Score",
                "description": (
                    "Assesses whether the email matches the requested tone across five "
                    "dimensions: vocabulary choice, formality level, emotional register, "
                    "sentence rhythm, and consistency."
                ),
                "scale": "0.0 to 1.0 (normalized average of five 1-5 sub-scores)",
                "method": "LLM-as-Judge with rubric-based scoring",
            },
            "professional_quality": {
                "name": "Professional Quality Score",
                "description": (
                    "Evaluates structural professionalism (subject line, greeting, body, "
                    "closing) via automated regex checks plus LLM-judged grammar/fluency, "
                    "conciseness, and clarity of call-to-action."
                ),
                "scale": "0.0 to 1.0 (40% structural + 60% LLM quality)",
                "method": "Hybrid: automated structural checks + LLM-as-Judge",
            },
        },
        "models": {
            MODEL_A: {"summary": summary_a, "results": results_a},
            MODEL_B: {"summary": summary_b, "results": results_b},
        },
    }

    output_path = os.path.join("output", "evaluation_results.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"\n{'='*60}")
    print("EVALUATION COMPLETE")
    print(f"{'='*60}")
    print(f"\nResults saved to: {output_path}")
    print(f"\n--- Model A: {MODEL_A} ---")
    for k, v in summary_a.items():
        print(f"  {k}: {v}")
    print(f"\n--- Model B: {MODEL_B} ---")
    for k, v in summary_b.items():
        print(f"  {k}: {v}")

    return output


if __name__ == "__main__":
    run_full_evaluation()
