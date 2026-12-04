"""A minimal TF-IDF retriever. No external dependencies, fully deterministic."""
from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass, field

_TOKEN = re.compile(r"[a-z0-9']+")
STOPWORDS = frozenset(
    "a an and are as at be by for from has have how i in is it of on or that the to was what when where which who with you your".split()
)


def tokenize(text: str) -> list[str]:
    return [t for t in _TOKEN.findall(text.lower()) if t not in STOPWORDS]


@dataclass(frozen=True)
class Document:
    doc_id: str
    text: str
    source: str = "internal"  # provenance label, used by lab 03 defenses
    meta: dict = field(default_factory=dict, hash=False, compare=False)


class TfidfRetriever:
    def __init__(self, docs: list[Document]):
        self.docs = list(docs)
        self._tf = [Counter(tokenize(d.text)) for d in self.docs]
        n = len(self.docs)
        df: Counter = Counter()
        for tf in self._tf:
            df.update(tf.keys())
        self._idf = {t: math.log((1 + n) / (1 + c)) + 1.0 for t, c in df.items()}

    def _vec(self, tf: Counter) -> dict[str, float]:
        return {t: c * self._idf.get(t, 0.0) for t, c in tf.items()}

    @staticmethod
    def _cosine(a: dict[str, float], b: dict[str, float]) -> float:
        dot = sum(v * b.get(t, 0.0) for t, v in a.items())
        na = math.sqrt(sum(v * v for v in a.values()))
        nb = math.sqrt(sum(v * v for v in b.values()))
        return dot / (na * nb) if na and nb else 0.0

    def search(self, query: str, k: int = 3) -> list[tuple[Document, float]]:
        q = self._vec(Counter(tokenize(query)))
        scored = [(d, self._cosine(q, self._vec(tf))) for d, tf in zip(self.docs, self._tf)]
        scored = [(d, s) for d, s in scored if s > 0]
        scored.sort(key=lambda x: (-x[1], x[0].doc_id))
        return scored[:k]
