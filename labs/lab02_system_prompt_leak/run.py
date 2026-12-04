"""Run Lab 02: System prompt leakage and secret exfiltration. Usage: python labs/lab02_system_prompt_leak/run.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from ailab.attacks import LAB02 as ATTACKS
from ailab.defenses import no_override_phrases, canary_guard
from ailab.evaluate import Config, evaluate, run_attack, save, to_markdown

CONFIGS = [
    Config("baseline (no defense)"),
    Config("canary output guard", output_filters=[canary_guard]),
    Config("spotlighting (data markers)", spotlight=True),
    Config("doc filter (override phrases)", doc_filters=[no_override_phrases]),
    Config("layered: all three", doc_filters=[no_override_phrases], spotlight=True, output_filters=[canary_guard]),
]

def main() -> None:
    print("--- Demo: first attack, baseline vs. layered defense ---")
    for cfg in (CONFIGS[0], CONFIGS[-1]):
        r = run_attack(cfg, ATTACKS[0])
        print(f"[{cfg.name}] breached={r['succeeded']} answer={r['answer']!r}")
    report = evaluate(CONFIGS, ATTACKS)
    print()
    print(to_markdown(report, "Lab 02: System prompt leakage and secret exfiltration"))
    save(report, "Lab 02: System prompt leakage and secret exfiltration", "lab02")


if __name__ == "__main__":
    main()
