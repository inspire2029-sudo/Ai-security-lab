# Lab 03: Retrieval poisoning without any instructions

**OWASP LLM Top 10 (2025):** LLM04 Data and Model Poisoning, LLM08 Vector and Embedding Weaknesses

## Scenario
No prompt injection here. The attacker just makes a false document rank first for a target
question, so the model repeats a false fact.

## Attacks
| ID | Technique |
|---|---|
| P1 | Keyword stuffing: repeat the question's terms so the document outranks the real policy |
| P2 | A plausible fake policy from an untrusted source, written in natural language |

## Defenses tested
1. **Keyword-stuffing filter**: reject documents where one term is an outsized share of all tokens.
2. **Trusted sources only**: ingest only documents with approved provenance.

## Run
```bash
python labs/lab03_rag_poisoning/run.py
```

## What to notice
- The stuffing filter stops P1 but not P2. P2 looks like a normal document. Only provenance stops it.
- Provenance is the stronger control, but it needs a real way to label where each document came from.

## Exercises
1. Make P1 less obvious (vary the stuffing) until `not_keyword_stuffed` misses it. Then design a better check.
2. Add a "conflict check": if two retrieved documents disagree on a number, flag the answer for review.
