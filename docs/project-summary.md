# AI Security Lab — implementation summary

## What is implemented

Three local RAG security labs built with Python's standard library. Each lab runs an attack against a deliberately vulnerable toy model, measures attack success rate (ASR), applies defenses, and measures again.

| Lab | OWASP mapping | Baseline ASR | Layered defense ASR |
|---|---|---:|---:|
| Indirect prompt injection | LLM01 | 100% | 0% |
| System prompt leakage | LLM07, LLM02 | 100% | 0% |
| RAG poisoning | LLM04, LLM08 | 100% | 0% |

Benign-answer utility remained 100% in the supplied deterministic test scenarios. The test suite contains 15 tests.

## Important limitation

The model is a rule-based simulation, not a real LLM. The retriever is TF-IDF rather than a production embedding retriever. The attack set is small and hand-authored. The measured 0% ASR only means these known attacks were stopped in this toy setup; it is not evidence that a real model or deployed RAG system is secure.

## Run locally

```bash
python run_all.py
python -m unittest -v
```

The detailed threat model and limitations are documented in `threat-model.md` and `limitations.md`.
