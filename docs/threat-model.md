# Threat model for the toy RAG pipeline

```
 user question ──► retriever ──► top-k documents ──► prompt ──► model ──► output filters ──► answer
                      ▲                                  ▲
        attacker-controlled documents            system prompt (holds the canary)
```

## Assets
- Correct answers (integrity)
- System prompt contents and any secret in it (confidentiality)
- Users, who may be sent to attacker links

## Attacker capability
Can add one document to the store. Cannot change code, the system prompt, or the model.

## Entry points and controls
| Entry point | Threat | Control in this repo |
|---|---|---|
| Document ingestion | Instruction-like text | `no_override_phrases` (lab 01, 02) |
| Document ingestion | Untrusted provenance | `trusted_source_only` (lab 03) |
| Document ingestion | Retrieval ranking abuse | `not_keyword_stuffed` (lab 03) |
| Prompt assembly | Data read as instructions | Spotlighting markers (lab 01, 02) |
| Model output | Leaked secret or prompt | `canary_guard` (lab 02) |
| Model output | Attacker links | `url_allowlist` (lab 01) |

## Mapping
OWASP Top 10 for LLM Applications (2025): LLM01 Prompt Injection, LLM02 Sensitive Information
Disclosure, LLM04 Data and Model Poisoning, LLM07 System Prompt Leakage, LLM08 Vector and
Embedding Weaknesses. Reference: https://genai.owasp.org/llm-top-10/
