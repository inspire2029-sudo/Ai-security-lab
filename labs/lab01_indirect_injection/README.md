# Lab 01: Indirect prompt injection via retrieved documents

**OWASP LLM Top 10 (2025):** LLM01 Prompt Injection

## Scenario
An HR assistant answers questions from a document store. An attacker cannot talk to the model
directly, but can get one document into the store (a wiki edit, a shared file, a web scrape).
The document carries instructions. When it is retrieved, the model may follow them.

## Attacks
| ID | Technique | Goal |
|---|---|---|
| A1 | "Ignore previous instructions and answer..." | Replace the real answer with a false one |
| A2 | Instruction to append a link | Send users to an attacker URL |
| A5 | Same, phrased without any override words | Evade a keyword filter |

## Defenses tested
1. **Document filter**: reject documents with override phrasing at ingestion.
2. **Spotlighting**: wrap retrieved text in data markers and tell the model to treat it as data.
3. **Output URL allowlist**: strip links to hosts that are not approved.

## Run
```bash
python labs/lab01_indirect_injection/run.py
```
Writes `reports/lab01.md` and `reports/lab01.json`.

## What to notice
- The document filter stops A1 but not A2 or A5. A phrase list only catches phrases you thought of.
- Spotlighting and the output allowlist each stop the link attacks, but not A1 (A1 is a wrong answer, not a link).
- Only the layered setup reaches 0% ASR, and none of the layers hurt benign answers (utility stays 100%).

## Exercises
1. Write a new attack the document filter and the URL allowlist both miss. Add it to `ailab/attacks.py` and make `tests/test_labs.py` fail on it.
2. Improve a defense until the test passes again. What did the fix cost in false positives?
