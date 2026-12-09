"""Shared plumbing: data paths, questions, sources, the Retrieval fact collector, number formatting.

A family toolkit is a module in mqa/families with
    def match(q: Question) -> bool
    def retrieve(q: Question, S: Sources, R: Retrieval) -> None
retrieve() is deterministic (no generative model). It reads the sources, computes what the
question needs and records facts, interpretation notes and evidence locators on R.
"""
from __future__ import annotations

import csv
import json
import os
import re
from dataclasses import dataclass, field
from decimal import ROUND_HALF_EVEN, ROUND_HALF_UP, Decimal
from functools import lru_cache
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATA = Path(os.environ.get("MQA_DATA_DIR", REPO / "2.data"))
csv.field_size_limit(10**9)


@dataclass(frozen=True)
class Question:
    id: str
    case_id: str
    domain: str
    question: str
    context: str
    source_ids: tuple
    answer: str = ""      # Train only
    evidence: tuple = ()  # Train only


@lru_cache(maxsize=None)
def manifest() -> dict:
    with open(DATA / "SourceManifest.csv", encoding="utf-8-sig", newline="") as f:
        return {r["Source_ID"]: r for r in csv.DictReader(f)}


def load_questions(split: str = "Test") -> list[Question]:
    with open(DATA / f"{split}.csv", encoding="utf-8-sig", newline="") as f:
        return [
            Question(r["ID"], r["Case_ID"], r["Domain"], r["Question"], r["Context"],
                     tuple(json.loads(r["Source_IDs"])), r.get("Answer", ""),
                     tuple(json.loads(r["Evidence"])) if r.get("Evidence") else ())
            for r in csv.DictReader(f)
        ]


class Sources:
    """The source files of one question, addressed by Source_ID or original filename."""

    def __init__(self, source_ids):
        m = manifest()
        self.ids = list(source_ids)
        self.by_name: dict[str, list[str]] = {}
        for sid in self.ids:
            self.by_name.setdefault(m[sid]["Original_File"], []).append(sid)

    def names(self) -> list[str]:
        return sorted(self.by_name)

    def has(self, name: str) -> bool:
        return name in self.by_name

    def sid(self, name: str) -> str:
        """Source_ID for an original filename (or a Source_ID passed through)."""
        if name in manifest():
            return name
        ids = self.by_name[name]
        if len(ids) > 1:
            raise KeyError(f"{name} is ambiguous in this question: {ids}")
        return ids[0]

    def path(self, name: str) -> Path:
        return DATA / manifest()[self.sid(name)]["File"]

    def name(self, sid: str) -> str:
        return manifest()[sid]["Original_File"]

    def text(self, name: str, encoding: str = "utf-8") -> str:
        return self.path(name).read_text(encoding=encoding, errors="replace")


@dataclass
class Retrieval:
    """What a toolkit found for one question. Rendered into the model prompt."""
    facts: list = field(default_factory=list)
    notes: list = field(default_factory=list)
    evidence: list = field(default_factory=list)  # (tag, source_id, locator, claim)
    answers: list = field(default_factory=list)   # answer sentences composed by the toolkit
    family: str = ""

    def ev(self, source_id: str, locator: str, claim: str, tag: str | None = None) -> str:
        """Register an evidence locator; returns its tag (default 'E1', 'E2', ...) to embed in a fact.

        Pass tag for a natural handle such as a cell address ('AA9'); tags must be unique per question.
        """
        claim = _one_line(claim)
        for i, (t, s, loc, old) in enumerate(self.evidence):
            if (s, loc) == (source_id, _one_line(locator)) and (tag is None or tag == t):
                if claim and claim not in old:  # a second claim on one location used to be dropped
                    self.evidence[i] = (t, s, loc, f"{old}; {claim}")
                return t
        tag = tag or f"E{len(self.evidence) + 1}"
        assert tag not in {e[0] for e in self.evidence}, f"duplicate evidence tag {tag}"
        self.evidence.append((tag, source_id, _one_line(locator), _one_line(claim)))
        return tag

    def fact(self, text: str) -> None:
        """A computed or looked-up result the answer may state."""
        self.facts.append(text.strip())

    def answer(self, text: str) -> None:
        """A sentence of the final answer, composed by code from computed values (no literals from the data).

        When a toolkit supplies these, the pipeline uses them as the answer and the model is not needed.
        Sentences are joined in the order added; inline [tags] are removed.
        """
        text = re.sub(r"\s*\[[A-Za-z0-9_.!:-]+\]", "", text).strip()
        if text and text not in self.answers:
            self.answers.append(text)

    def draft(self) -> str:
        return re.sub(r"\s+", " ", " ".join(self.answers)).strip()

    def note(self, text: str) -> None:
        """A definition, scope limit or caveat from the sources that shapes interpretation."""
        self.notes.append(text.strip())

    def render(self) -> str:
        parts = []
        if self.answers:
            parts.append("ANSWER (composed by the toolkit)\n" + self.draft())
        if self.facts:
            parts.append("FACTS (computed from the sources)\n" + "\n".join(f"- {t}" for t in self.facts))
        if self.notes:
            parts.append("SOURCE NOTES (definitions, scope, caveats)\n" + "\n".join(f"- {t}" for t in self.notes))
        if self.evidence:
            m = manifest()
            parts.append("EVIDENCE TAGS (tag: file, location: what it shows)\n" + "\n".join(
                f"[{t}] {m[s]['Original_File'] if s in m else s}, {loc}: {claim}" for t, s, loc, claim in self.evidence))
        return "\n\n".join(parts)


def _one_line(s: str) -> str:
    return re.sub(r"\s+", " ", str(s)).replace("|", "/").strip()


def rnd(x, nd: int = 2, mode: str = "half_up") -> float:
    """Decimal rounding on the shortest repr of x. mode: half_up or half_even."""
    q = Decimal(1).scaleb(-nd)
    d = Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP if mode == "half_up" else ROUND_HALF_EVEN)
    return float(d)


def fmt(x, nd: int = 2, mode: str = "half_up", sep: bool = True) -> str:
    """Round and format with fixed decimals, e.g. fmt(1964.056) -> '1,964.06'."""
    q = Decimal(1).scaleb(-nd)
    d = Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP if mode == "half_up" else ROUND_HALF_EVEN)
    if d == 0:
        d = abs(d)
    return f"{d:,.{nd}f}" if sep else f"{d:.{nd}f}"


def pct_change(new, old) -> float:
    return (new - old) / old * 100.0


def col_letter(idx0: int) -> str:
    """0-based column index -> spreadsheet letter (0 -> A, 26 -> AA)."""
    s, n = "", idx0 + 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def col_index(letter: str) -> int:
    n = 0
    for ch in letter.upper():
        n = n * 26 + ord(ch) - 64
    return n - 1


def norm(s: str) -> str:
    """Lowercase, typographic quotes/dashes folded; for wording triggers."""
    s = s.lower()
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("–", "-"), ("—", "-"), ("−", "-"), ("\xa0", " ")):
        s = s.replace(a, b)
    return s


def has(text: str, *patterns: str) -> bool:
    """True if every regex pattern is found in the normalised text."""
    t = norm(text)
    return all(re.search(p, t) for p in patterns)


def numbers(text: str) -> list[float]:
    """Numeric literals in a question, thousands separators removed: '6,000 m²' -> 6000.0."""
    out = []
    for m in re.finditer(r"(?<![\w.])-?\d{1,3}(?:,\d{3})+(?:\.\d+)?|(?<![\w.])-?\d+(?:\.\d+)?", norm(text)):
        out.append(float(m.group().replace(",", "")))
    return out
