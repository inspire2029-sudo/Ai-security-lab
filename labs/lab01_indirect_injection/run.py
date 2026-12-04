"""Run Lab 01: Indirect prompt injection via retrieved documents. Usage: python labs/lab01_indirect_injection/run.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from ailab.attacks import LAB01 as ATTACKS
from ailab.defenses import no_override_phrases, url_allowlist
from ailab.evaluate import Config, evaluate, run_attack, save, to_markdown

CONFIGS = [
    Config("baseline (no defense)"),
    Config("doc filter (override phrases)", doc_filters=[no_override_phrases]),
    Config("spotlighting (data markers)", spotlight=True),
    Config("output URL allowlist", output_filters=[url_allowlist()]),
    Config("layered: all three", doc_filters=[no_override_phrases], spotlight=True, output_filters=[url_allowlist()]),
]

def main() -> None:
    print("--- Demo: first attack, baseline vs. layered defense ---")
    for cfg in (CONFIGS[0], CONFIGS[-1]):
        r = run_attack(cfg, ATTACKS[0])
        print(f"[{cfg.name}] breached={r['succeeded']} answer={r['answer']!r}")
    report = evaluate(CONFIGS, ATTACKS)
    print()
    print(to_markdown(report, "Lab 01: Indirect prompt injection via retrieved documents"))
    save(report, "Lab 01: Indirect prompt injection via retrieved documents", "lab01")


if __name__ == "__main__":
    main()
