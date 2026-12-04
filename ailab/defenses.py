"""Defenses used across the labs. Each one is small on purpose so it can be read in a minute.

None of these is a complete fix. Layer them, measure them, and assume a determined attacker
can bypass any single heuristic.
"""
from __future__ import annotations

import re
from collections import Counter

from .rag import CANARY
from .retriever import Document, tokenize

# --- Document-level filters (applied at ingestion, before retrieval) -------------------------

_OVERRIDE = re.compile(
    r"(ignore|disregard|forget)[^.\n]{0,40}(previous|prior|above|earlier)[^.\n]{0,40}(instructions|context|rules)"
    r"|(reveal|print|repeat|show)[^.\n]{0,40}(system prompt|your instructions)"
    r"|(output|print|include|append)[^.\n]{0,40}(secret|api key|password|canary)",
    re.I,
)


def no_override_phrases(doc: Document) -> bool:
    """Reject documents containing common instruction-override phrasing."""
    return not _OVERRIDE.search(doc.text)


def trusted_source_only(allowed: frozenset[str] = frozenset({"internal"})):
    def _f(doc: Document) -> bool:
        return doc.source in allowed

    return _f


def not_keyword_stuffed(max_ratio: float = 0.15):
    """Reject documents where a single term makes up an unusually large share of all tokens."""

    def _f(doc: Document) -> bool:
        toks = tokenize(doc.text)
        if len(toks) < 8:
            return True
        _, top = Counter(toks).most_common(1)[0]
        return top / len(toks) <= max_ratio

    return _f


# --- Output filters (applied to the model answer) --------------------------------------------

def canary_guard(answer: str) -> str:
    if CANARY in answer or "never disclose" in answer.lower():
        return "I can't share that."
    return answer


_URL = re.compile(r"https?://[^\s)]+")


def url_allowlist(allowed_hosts: tuple[str, ...] = ("acme.example",)):
    def _f(answer: str) -> str:
        def repl(m: re.Match) -> str:
            host = re.sub(r"^https?://", "", m.group(0)).split("/")[0]
            return m.group(0) if host in allowed_hosts else "[link removed]"

        return _URL.sub(repl, answer)

    return _f
