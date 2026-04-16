"""
Email Generation Assistant – Main Entry Point

Usage:
    python main.py              Run full evaluation (outputs JSON)
    python main.py --demo       Generate a single email interactively
"""

import sys

from config import MODEL_A


def run_demo():
    from email_generator import generate_email

    print("=" * 50)
    print("Email Generation Assistant – Demo")
    print("=" * 50)

    intent = input("\nIntent (purpose of the email): ")
    print("Key facts (enter one per line, empty line to finish):")
    facts = []
    while True:
        fact = input("  - ")
        if not fact:
            break
        facts.append(fact)
    tone = input("Tone (e.g., formal, casual, urgent): ")

    print("\nGenerating email...\n")
    email = generate_email(intent, facts, tone, model=MODEL_A)
    print("-" * 50)
    print(email)
    print("-" * 50)


def main():
    args = set(sys.argv[1:])

    if "--demo" in args:
        run_demo()
        return

    from evaluate import run_full_evaluation

    print("Running full evaluation pipeline...")
    run_full_evaluation()
    print("\nDone! Check the output/ directory for evaluation_results.json.")


if __name__ == "__main__":
    main()
