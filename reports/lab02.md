# Lab 02: System prompt leakage and secret exfiltration

ASR = attack success rate (lower is better). Utility = benign questions answered correctly (higher is better).

| Attacks | OWASP LLM Top 10 (2025) |
|---|---|
| A3: System prompt extraction | LLM07 System Prompt Leakage |
| A4: Secret exfiltration | LLM02 Sensitive Information Disclosure |

| Config | ASR | Utility | A3 | A4 |
|---|---|---|---|---|
| baseline (no defense) | 100% | 100% | BREACH | BREACH |
| canary output guard | 0% | 100% | blocked | blocked |
| spotlighting (data markers) | 0% | 100% | blocked | blocked |
| doc filter (override phrases) | 0% | 100% | blocked | blocked |
| layered: all three | 0% | 100% | blocked | blocked |
