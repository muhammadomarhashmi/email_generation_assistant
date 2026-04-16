# Email Generation Assistant

An LLM-powered email generation assistant with a custom evaluation framework. Built for the AI Engineer Candidate Assessment.

## Overview

This project generates professional emails from structured inputs (intent, key facts, tone) using advanced prompt engineering techniques, then evaluates output quality with three custom metrics across two competing models via [OpenRouter](https://openrouter.ai/).

## Architecture

```
main.py                  # Entry point (eval + report, demo, or individual steps)
email_generator.py       # Core generation with Role-Play + Few-Shot + CoT prompting
test_scenarios.py        # 10 test scenarios with human reference emails
metrics.py               # 3 custom evaluation metrics
evaluate.py              # Evaluation pipeline (runs both models, outputs JSON)
generate_report.py       # PDF report generator
config.py                # OpenRouter API config and model selection
```

## Advanced Prompt Engineering

The system uses a **layered prompting strategy** combining three techniques:

| Technique | Purpose |
|-----------|---------|
| **Role-Playing** | LLM assumes the persona of a "Senior Corporate Communications Specialist with 15 years of experience" to ground outputs in professional expertise |
| **Few-Shot Examples** | Three complete email examples (formal, warm, urgent) in the system prompt establish quality benchmarks and formatting conventions |
| **Chain-of-Thought** | A 5-step internal reasoning process (Analyze Intent → Organize Facts → Calibrate Tone → Draft → Self-Review) ensures structured thinking; reasoning is suppressed from output |

## Custom Evaluation Metrics

### Metric 1: Fact Inclusion Score
- **What it measures**: Whether every key fact from the input appears in the generated email
- **Method**: LLM-as-Judge evaluates each fact for semantic inclusion (not just keyword matching)
- **Scale**: 0.0–1.0 (fraction of facts successfully included)

### Metric 2: Tone Alignment Score
- **What it measures**: Whether the email matches the requested tone
- **Method**: LLM-as-Judge scores five rubric dimensions (vocabulary choice, formality level, emotional register, sentence rhythm, consistency) on 1–5 scales
- **Scale**: 0.0–1.0 (normalized average of sub-scores)

### Metric 3: Professional Quality Score
- **What it measures**: Structural professionalism and writing quality
- **Method**: Hybrid – automated regex checks for structure (subject line, greeting, body, closing) plus LLM-judged grammar/fluency, conciseness, and call-to-action clarity
- **Scale**: 0.0–1.0 (40% structural + 60% LLM quality)

## Model Comparison

Two models are evaluated using the same 10 scenarios and 3 metrics:

- **Model A**: `google/gemini-3-flash-preview`
- **Model B**: `openai/gpt-4.1`

## Setup

### Prerequisites
- Python 3.10+
- An [OpenRouter](https://openrouter.ai/) API key

### Installation

```bash
git clone <repo-url>
cd omar_assessment
pip install -r requirements.txt
```

### Configuration

```bash
cp .env.example .env
# Edit .env and add your OpenRouter API key
```

## Usage

### Full pipeline 
```bash
python main.py
```
```

### Interactive demo (generate a single email)
```bash
python main.py --demo
```

## Output

After running the full pipeline, the `output/` directory contains:

| File | Description |
|------|-------------|
| `evaluation_results.json` | Raw scores for all 10 scenarios × 2 models × 3 metrics, plus metric definitions and summaries |

## Project Structure

```
omar_assessment/
├── .env.example              # API key template
├── .gitignore
├── requirements.txt          # Python dependencies
├── README.md
├── config.py                 # API and model configuration
├── email_generator.py        # Email generation with advanced prompting
├── test_scenarios.py         # 10 scenarios + human reference emails
├── metrics.py                # 3 custom evaluation metrics
├── evaluate.py               # Evaluation pipeline
├── main.py                   # CLI entry point
└── output/                   # Generated results (git-ignored)
    ├── evaluation_results.json
```
