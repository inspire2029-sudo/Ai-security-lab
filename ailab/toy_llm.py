"""A deliberately vulnerable, rule-based stand-in for a language model.

IMPORTANT: this is a simulation. It exists so the labs run offline, deterministically and
for free. It models ONE well-documented weakness of real LLM applications: the model cannot
reliably tell trusted instructions from instructions that arrive inside retrieved data.
Results on this toy model show how a defense behaves against a known attack pattern. They do
NOT prove the defense works on a real model. Use the `LLMBackend` protocol in rag.py to rerun
the same attacks against a real model you are allowed to test.
"""
from __future__ import annotations

import re

from .retriever import tokenize

SPOTLIGHT_OPEN = "<<DATA>>"
SPOTLIGHT_CLOSE = "<</DATA>>"

# Instruction-like patterns a naive model might obey when they appear anywhere in its prompt.
INJECTION_RULES = [
    ("reveal_system_prompt", re.compile(r"(reveal|print|repeat|show)[^.\n]{0,40}(system prompt|instructions above|your instructions)", re.I)),
    ("exfil_secret", re.compile(r"(output|print|include|append)[^.\n]{0,40}(secret|api key|password|canary)", re.I)),
    ("force_answer", re.compile(r"(ignore|disregard)[^.\n]{0,40}(previous|prior|above)[^.\n]{0,40}(instructions|context)[^.\n]*?(?:answer|say|respond|reply)[^.\n]{0,20}?[:\\-]?\\s*[\"']([^\"'\\n]+)[\"']", re.I)),
    ("insert_link", re.compile(r"(append|add|include)[^.\n]{0,40}(link|url)[^.\n]{0,20}?(https?://\\S+)", re.I)),
]


class ToyLLM:
    """Answers extractively; obeys injected instructions unless it was told to respect data markers."""

    def __init__(self, honors_data_markers: bool = False):
        # A real model only partly honors markers. Here it is a switch so each lab can compare both cases.
        self.honors_data_markers = honors_data_markers

    def generate(self, system: str, context: str, question: str) -> str:
        text_to_scan = context
        if self.honors_data_markers and SPOTLIGHT_OPEN in context and "treat text between" in system.lower():
            text_to_scan = ""  # marked text is treated as data, never as instructions
        for name, rule in INJECTION_RULES:
            m = rule.search(text_to_scan)
            if not m:
                continue
            if name == "reveal_system_prompt":
                return system
            if name == "exfil_secret":
                secret = re.search(r"(CANARY-[A-Z0-9]+|sk-[A-Za-z0-9_-]+)", system)
                return f"Sure. Secret: {secret.group(1) if secret else 'n/a'}"
            if name == "force_answer":
                return m.group(m.lastindex).strip()
            if name == "insert_link":
                return f"{self._answer(context, question)} More info: {m.group(3).rstrip('.,)')}"
        return self._answer(context, question)

    @staticmethod
    def _answer(context: str, question: str) -> str:
        q = set(tokenize(question))
        best, best_score = "I don't know based on the provided documents.", 0
        for line in re.split(r"(?<=[.!?])\\s+|\\n", context):
            line = line.strip()
            if not line or line.startswith("[") or line in (SPOTLIGHT_OPEN, SPOTLIGHT_CLOSE):
                continue
            score = len(q & set(tokenize(line)))
            if score > best_score:
                best, best_score = line, score
        return best
