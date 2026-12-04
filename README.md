# AI Security Lab

Hands-on labs for attacking and defending a small RAG (retrieval-augmented generation) application.
Each lab shows an attack, measures how often it works, applies defenses, and measures again.

Everything runs locally, offline, with the Python standard library only. No API keys. All attacks
target the toy code in this repo, never a real system.

## Labs
| Lab | Topic | OWASP LLM Top 10 (2025) |
|---|---|---|
| [01](labs/lab01_indirect_injection) | Indirect prompt injection through retrieved documents | LLM01 |
| [02](labs/lab02_system_prompt_leak) | System prompt leakage and secret exfiltration | LLM07, LLM02 |
| [03](labs/lab03_rag_poisoning) | Retrieval poisoning without any instructions | LLM04, LLM08 |

## Quick start
```bash
python --version        # 3.10 or newer
python run_all.py       # runs all labs, writes reports/
python -m unittest -v   # runs the test suite
```

## Results (toy model, see limitations)
| Lab | Baseline ASR | Best single defense | Layered |
|---|---|---|---|
| 01 | 100% | 33% | 0% |
| 02 | 100% | 0% | 0% |
| 03 | 100% | 0% (trusted sources) | 0% |

ASR = attack success rate. Benign utility stays at 100% in every configuration.
Full tables: [`reports/`](reports).

## Layout
```
ailab/      retriever, toy model, RAG pipeline, attacks, defenses, evaluation harness
labs/       one folder per lab, each with a README and a run.py
tests/      unit and end-to-end tests
docs/       threat model and limitations
reports/    generated results (markdown and JSON)
```

## Read first
[`docs/limitations.md`](docs/limitations.md). The numbers above come from a simulated model and a small
attack set. They show how defenses behave against known patterns. They do not prove a real system is safe.

## Ethics
Test only systems you own or have written permission to test.
