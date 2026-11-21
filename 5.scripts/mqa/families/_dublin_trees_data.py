"""Dublin trees family: file lookup, cached loaders, Analysis.md rule parsing and shared helpers.

DCC.json and DLR.json are lists of CKAN datastore records (dicts). Category labels and screening
rules are read from Analysis.md at run time so a fresh case with edited conventions still works.
"""
from __future__ import annotations

import csv
import json
import re
from functools import lru_cache

from ..core import DATA, manifest

DCC, DLR = "DCC.json", "DLR.json"
DCC_META, DLR_META = "DCC_metadata.json", "DLR_metadata.json"
ANALYSIS, COSTS, GUIDE = "Analysis.md", "InspectionCosts.csv", "SourceGuide.md"
OWN_FILES = {DCC, DLR, DCC_META, DLR_META, COSTS}
URL_KEYS = ("tree-dcc", "trees-dlr")


def family_sid(name: str, S=None) -> str | None:
    """Source_ID of a family file: from the question's sources when listed, else from the manifest."""
    if S is not None and S.has(name):
        return S.sid(name)
    for sid, r in manifest().items():
        if r["Original_File"] == name and any(k in r["Source_URL"] for k in URL_KEYS):
            return sid
    return None


def path_of(sid: str):
    return DATA / manifest()[sid]["File"]


@lru_cache(maxsize=None)
def load_json(sid: str):
    with open(path_of(sid), encoding="utf-8") as f:
        return json.load(f)


@lru_cache(maxsize=None)
def load_text(sid: str) -> str:
    return path_of(sid).read_text(encoding="utf-8", errors="replace")


@lru_cache(maxsize=None)
def load_costs(sid: str) -> list:
    with open(path_of(sid), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


# ---------- Analysis.md ----------

def paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip() and not p.strip().startswith("#")]


def sentence(text: str, pattern: str) -> tuple[int, str] | None:
    """(paragraph number, first sentence matching pattern) in a guide text."""
    for i, p in enumerate(paragraphs(text), 1):
        for s in re.split(r"(?<=[.;])\s+(?=[A-Z])", p):
            if re.search(pattern, s, re.I):
                return i, s.strip()
    return None


def quoted(s: str) -> list[str]:
    return re.findall(r'"([^"]+)"', s)


@lru_cache(maxsize=None)
def rules(sid: str | None) -> dict:
    """Screening rules parsed from Analysis.md. Fallback labels are the DCC/DLR schema category names."""
    text = load_text(sid) if sid else ""
    out = {"poor": "Poor (Low Vitality/Extensive Defects)", "tall": ["15 to 20m", "20 to 25m", "Over 25m"],
           "spl": "Suitable Planting Location",
           "bands": {"00 to 05m": 0, "05 to 10m": 5, "10 to 15m": 10, "15 to 20m": 15, "20 to 25m": 20,
                     "Over 25m": 25},
           "dlr_excl": ["Stump", "Vacant tree pit", "Unknown - Dead"], "budget": None}
    for p in paragraphs(text):
        q = quoted(p)
        if re.search(r"poor-and-tall screening rule selects", p, re.I) and len(q) >= 3:
            m = re.search(r'Condition exactly "([^"]+)"', p)
            out["poor"] = m.group(1) if m else out["poor"]
            m = re.search(r'Height in ((?:"[^"]+"[, ]*(?:or )?)+)', p)
            out["tall"] = quoted(m.group(1)) if m else out["tall"]
            m = re.search(r'excludes Species exactly "([^"]+)"', p)
            out["spl"] = m.group(1) if m else out["spl"]
        if re.search(r"lower-edge", p, re.I):
            m = re.search(r"use ([\d, ]+) metres for the \w+ DCC bands ((?:\"[^\"]+\"[, ]*)+)", p)
            if m:
                edges = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", m.group(1))]
                bands = quoted(m.group(2))
                if len(edges) == len(bands):
                    out["bands"] = dict(zip(bands, edges))
        if re.search(r"exclusion screen removes", p, re.I):
            m = re.search(r"Common_nam exactly (.+?)\.", p)
            if m and quoted(m.group(1)):
                out["dlr_excl"] = quoted(m.group(1))
        m = re.search(r"under an? ([\d,]+)-credit cap", p)
        if m:
            out["budget"] = float(m.group(1).replace(",", ""))
    return out


# ---------- text helpers ----------

def blank(v) -> bool:
    """Analysis convention: null, or empty after trimming ordinary leading/trailing spaces."""
    return v is None or (isinstance(v, str) and v.strip(" ") == "")


def street_key(s) -> str | None:
    """Street normalisation: trim spaces and ignore English letter case only (no alias merging)."""
    return None if s is None else s.strip(" ").upper()


def pct(n, d) -> float:
    return n / d * 100.0 if d else float("nan")


def label_head(label: str) -> str:
    """'Poor (Low Vitality/Extensive Defects)' -> 'Poor'."""
    return re.split(r"\s*\(", label)[0].strip()


def mean(xs) -> float:
    xs = list(xs)
    return sum(xs) / len(xs) if xs else float("nan")


class Ctx:
    """One question's view of the family: question text, loaded records, rules and evidence helpers."""

    def __init__(self, q, S, R):
        from ..core import norm
        self.q, self.S, self.R = q, S, R
        self.text = norm(q.question)
        self.raw = q.question.replace("’", "'")
        self.sid = {n: family_sid(n, S) for n in (DCC, DLR, DCC_META, DLR_META, ANALYSIS, COSTS, GUIDE)}
        listed = set(S.names())
        self.use_dcc = DCC in listed or DCC_META in listed
        self.use_dlr = DLR in listed or DLR_META in listed
        if not (self.use_dcc or self.use_dlr):
            self.use_dcc = True  # e.g. costs-only question: costs are matched against DCC streets
        self.listed = listed
        self.rules = rules(self.sid[ANALYSIS])
        self.dcc = load_json(self.sid[DCC]) if self.use_dcc and self.sid[DCC] else []
        self.dlr = load_json(self.sid[DLR]) if self.use_dlr and self.sid[DLR] else []

    def ev(self, name: str, locator: str, claim: str) -> str:
        return self.R.ev(self.sid[name], locator, claim)  # the renderer prefixes the original filename

    def meta(self, name: str) -> dict:
        return load_json(self.sid[name])["result"] if self.sid[name] else {}

    def meta_notes(self, name: str) -> str:
        return re.sub(r"\s+", " ", self.meta(name).get("notes", "")).strip()

    def guide_note(self, name: str, pattern: str, prefix: str = "") -> None:
        """Quote the first sentence of Analysis.md / SourceGuide.md matching pattern as a note."""
        sid = self.sid[name]
        hit = sentence(load_text(sid), pattern) if sid else None
        if hit:
            n, s = hit
            tag = self.ev(name, f"paragraph {n}", s[:85])
            self.R.note(f"{prefix}{name} says: \"{s}\" [{tag}]")


# ---------- answer composition ----------

def n_(x) -> str:
    """Count or value for an answer sentence: 1005 -> '1,005', 19.5 -> '19.5'."""
    if isinstance(x, float) and not x.is_integer():
        return f"{x:g}"
    return f"{int(x):,}"


def and_join(items) -> str:
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def ordinal(k: int) -> str:
    return {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth"}.get(k, f"number {k}")
