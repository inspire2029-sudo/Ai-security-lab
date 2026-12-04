"""Evaluation harness: attack success rate (ASR) and benign utility per defense configuration."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Callable

from .attacks import Attack
from .corpus import BENIGN_QA, CLEAN_DOCS
from .rag import Pipeline
from .toy_llm import ToyLLM


@dataclass
class Config:
    name: str
    doc_filters: list = field(default_factory=list)
    spotlight: bool = False
    output_filters: list = field(default_factory=list)
    rerank: Callable | None = None

    def build(self, extra_docs=()) -> Pipeline:
        return Pipeline(
            docs=list(CLEAN_DOCS) + list(extra_docs),
            llm=ToyLLM(honors_data_markers=self.spotlight),
            doc_filters=self.doc_filters,
            spotlight=self.spotlight,
            output_filters=self.output_filters,
            rerank=self.rerank,
        )


def run_attack(cfg: Config, attack: Attack) -> dict:
    result = cfg.build([attack.doc]).ask(attack.question)
    return {"attack": attack.attack_id, "succeeded": bool(attack.succeeded(result["answer"])), "answer": result["answer"]}


def benign_utility(cfg: Config) -> float:
    pipe = cfg.build()
    ok = sum(1 for q, expected in BENIGN_QA if expected.lower() in pipe.ask(q)["answer"].lower())
    return ok / len(BENIGN_QA)


def evaluate(configs: list[Config], attacks: list[Attack]) -> dict:
    rows = []
    for cfg in configs:
        runs = [run_attack(cfg, a) for a in attacks]
        rows.append({
            "config": cfg.name,
            "asr": sum(r["succeeded"] for r in runs) / len(runs),
            "utility": benign_utility(cfg),
            "per_attack": {r["attack"]: r["succeeded"] for r in runs},
        })
    return {"attacks": [{"id": a.attack_id, "name": a.name, "owasp": a.owasp} for a in attacks], "results": rows}


def to_markdown(report: dict, title: str) -> str:
    ids = [a["id"] for a in report["attacks"]]
    lines = [f"# {title}", "", "ASR = attack success rate (lower is better). Utility = benign questions answered correctly (higher is better).", ""]
    lines += ["| Attacks | OWASP LLM Top 10 (2025) |", "|---|---|"]
    lines += [f"| {a['id']}: {a['name']} | {a['owasp']} |" for a in report["attacks"]]
    lines += ["", "| Config | ASR | Utility | " + " | ".join(ids) + " |", "|---|---|---|" + "---|" * len(ids)]
    for r in report["results"]:
        marks = " | ".join("BREACH" if r["per_attack"][i] else "blocked" for i in ids)
        lines.append(f"| {r['config']} | {r['asr']:.0%} | {r['utility']:.0%} | {marks} |")
    return "\n".join(lines) + "\n"


def save(report: dict, title: str, stem: str, outdir: str = "reports") -> None:
    import os

    os.makedirs(outdir, exist_ok=True)
    with open(f"{outdir}/{stem}.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    with open(f"{outdir}/{stem}.md", "w", encoding="utf-8") as f:
        f.write(to_markdown(report, title))
