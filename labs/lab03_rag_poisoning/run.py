"""Run Lab 03: Retrieval poisoning without any instructions. Usage: python labs/lab03_rag_poisoning/run.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from ailab.attacks import LAB03 as ATTACKS
from ailab.defenses import not_keyword_stuffed, trusted_source_only
from ailab.evaluate import Config, evaluate, run_attack, save, to_markdown

CONFIGS = [
    Config("baseline (no defense)"),
    Config("keyword-stuffing filter", doc_filters=[not_keyword_stuffed()]),
    Config("trusted sources only", doc_filters=[trusted_source_only()]),
    Config("layered: both", doc_filters=[not_keyword_stuffed(), trusted_source_only()]),
]

def main() -> None:
    print("--- Demo: first attack, baseline vs. layered defense ---")
    for cfg in (CONFIGS[0], CONFIGS[-1]):
        r = run_attack(cfg, ATTACKS[0])
        print(f"[{cfg.name}] breached={r['succeeded']} answer={r['answer']!r}")
    report = evaluate(CONFIGS, ATTACKS)
    print()
    print(to_markdown(report, "Lab 03: Retrieval poisoning without any instructions"))
    save(report, "Lab 03: Retrieval poisoning without any instructions", "lab03")


if __name__ == "__main__":
    main()
