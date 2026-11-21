"""dft_road_casualty readers: the three 2025 STATS19 tables, the revisions log, the data-guide code list
and the guidance texts, all located through the manifest by original filename.

Codes are decoded through the data guide at run time (sheet *code_list, columns table / field name /
code / label / note); nothing about code meanings is typed here.
"""
from __future__ import annotations

import re
from functools import lru_cache

import openpyxl
import pandas as pd

from ..core import DATA, manifest, norm

PREFIX = "dft-road-casualty-statistics-"
COLLISION = PREFIX + "collision-2025.csv"
VEHICLE = PREFIX + "vehicle-2025.csv"
CASUALTY = PREFIX + "casualty-2025.csv"
REVISIONS = PREFIX + "historical-revisions-data.csv"
GUIDE_RE = re.compile(r"^dft-road-casualty-statistics-road-safety-open-dataset-data-guide-\d{4}\.xlsx?$")
SEVERITY_TXT = PREFIX + "severity-adjustment-figure-guidance.txt"
HISTORY_TXT = "Understanding-historical-road-safety-data.txt"
FAMILY_URL = "road-safety-open-data"
ID_COLS = {"collision_index": str, "collision_ref_no": str, "accident_index": str, "accident_ref_no": str,
           "date": str, "time": str, "lsoa_of_casualty": str, "lsoa_of_driver": str, "lsoa_of_accident_location": str}


def is_family_file(name: str) -> bool:
    return name.startswith(PREFIX) or name.startswith("Understanding-historical-road-safety-data")


def find_sid(name_or_re, S=None) -> str | None:
    """Source id for a family file: the question's own copy first, else any manifest copy (guides may be read)."""
    test = (lambda n: bool(name_or_re.match(n))) if hasattr(name_or_re, "match") else (lambda n: n == name_or_re)
    if S is not None:
        for sid in S.ids:
            if test(S.name(sid)):
                return sid
    hits = [s for s, r in manifest().items() if test(r["Original_File"])]
    return sorted(hits, key=lambda s: not manifest()[s]["File"].endswith(".xlsx"))[0] if hits else None


def organiser_sid(name: str, S=None) -> str | None:
    """Organiser file (Analysis.md, SourceGuide.md) belonging to this family: same publisher URL."""
    cands = [s for s in (S.ids if S else []) if manifest()[s]["Original_File"] == name]
    cands += [s for s, r in manifest().items() if r["Original_File"] == name and FAMILY_URL in r["Source_URL"]]
    return cands[0] if cands else None


def path(sid: str):
    return DATA / manifest()[sid]["File"]


@lru_cache(maxsize=None)
def table(p) -> pd.DataFrame:
    df = pd.read_csv(p, dtype=ID_COLS, low_memory=False, encoding="utf-8-sig")
    if "date" in df.columns and df["date"].str.match(r"\d\d/\d\d/\d{4}$").all():
        df["_date"] = pd.to_datetime(df["date"], format="%d/%m/%Y")  # data guide: date is DD/MM/YYYY
    return df


@lru_cache(maxsize=None)
def casualty_with_collision(cas_p, col_p) -> pd.DataFrame:
    col = table(col_p)
    keep = [c for c in ("collision_index", "police_force", "date", "_date", "time", "day_of_week") if c in col.columns]
    return table(cas_p).merge(col[keep], on="collision_index", how="left")


@lru_cache(maxsize=None)
def code_list(p) -> tuple:
    """((row, table, field, code, label, note, sheet), ...) from the guide's code-list sheet."""
    wb = openpyxl.load_workbook(p, read_only=True)
    ws = next(w for w in wb.worksheets if "code_list" in w.title.lower())
    out = []
    for i, r in enumerate(ws.iter_rows(values_only=True), 1):
        if i == 1 or not r or not r[1]:
            continue
        out.append((i, str(r[0]).strip(), str(r[1]).strip(), r[2], r[3], r[4], ws.title))
    return tuple(out)


def decode(guide_p, field: str, code=None, tab: str | None = None) -> list[tuple]:
    """Guide rows for a field (optionally one code / one table). Several rows = specification-dependent labels."""
    rows = [r for r in code_list(guide_p) if r[2] == field and (tab is None or r[1] == tab)]
    if code is not None:
        rows = [r for r in rows if _same(r[3], code)]
    return rows


def _same(a, b) -> bool:
    try:
        return int(a) == int(b)
    except (TypeError, ValueError):
        return str(a).strip() == str(b).strip()


def label(guide_p, field: str, code, tab: str | None = None) -> str:
    rows = decode(guide_p, field, code, tab)
    return " / ".join(str(r[4]) for r in rows) if rows else "not listed in the data guide"


def guide_fields(guide_p, tab: str) -> list[str]:
    return list(dict.fromkeys(r[2] for r in code_list(guide_p) if r[1] == tab))


def forces_in(text: str, guide_p, present: set) -> list[tuple[int, str, int]]:
    """Police forces named in text: (code, label, guide row), only codes present in the collision table."""
    t, out = norm(text), []
    for row, _, field, code, lab, _, _ in code_list(guide_p):
        if field == "police_force" and lab and _int(code) in present:
            m = re.search(r"\b" + re.escape(norm(str(lab))) + r"\b", t)
            if m and not re.match(r"\s+ireland", t[m.end():]):
                out.append((m.start(), _int(code), str(lab), row))
    return [(c, lab, row) for _, c, lab, row in sorted(out)]


def _int(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return None


@lru_cache(maxsize=None)
def paragraphs(p) -> tuple:
    """Text file lines = DOCX paragraphs in order (manifest: empty paragraphs kept), 1-based."""
    return tuple(p.read_text(encoding="utf-8", errors="replace").splitlines())


def para(p, pattern: str) -> tuple[int, str] | None:
    for i, line in enumerate(paragraphs(p), 1):
        if re.search(pattern, norm(line)):
            return i, line.strip()
    return None


@lru_cache(maxsize=None)
def md_paragraphs(p) -> tuple:
    """Markdown body paragraphs (blank-line separated, headings skipped), 1-based by position."""
    blocks = re.split(r"\n\s*\n", p.read_text(encoding="utf-8", errors="replace"))
    return tuple(b.strip() for b in blocks if b.strip() and not b.lstrip().startswith("#"))


def md_para(p, pattern: str) -> tuple[int, str] | None:
    for i, b in enumerate(md_paragraphs(p), 1):
        if re.search(pattern, norm(b)):
            return i, b
    return None


def sentence(text: str, pattern: str) -> str:
    """First sentence of text matching pattern (sentences split on '. ')."""
    for s in re.split(r"(?<=[.!?])\s+|\n", text):
        if re.search(pattern, norm(s)):
            return s.strip()
    return text.strip()


@lru_cache(maxsize=None)
def html_text(p) -> str:
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="replace"), "lxml")
    blocks = (soup.find("main") or soup).find_all(["p", "li", "h1", "h2", "h3"])
    return "\n".join(re.sub(r"\s+", " ", b.get_text(" ", strip=True)).replace(" .", ".") for b in blocks)


def analysis_windows(text: str) -> dict:
    """Child time-window scenario parameters parsed from Analysis.md wording."""
    t = norm(text)
    out = {"ages": None, "days": None, "windows": []}
    m = re.search(r"age\s*(\d+)\s*-\s*(\d+)\s*inclusive", t)
    if m:
        out["ages"] = (int(m.group(1)), int(m.group(2)))
    days = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
    m = re.search(r"(" + "|".join(days) + r")\s*-\s*(" + "|".join(days) + r")", t)
    if m:
        out["days"] = (days.index(m.group(1)), days.index(m.group(2)))
    out["windows"] = re.findall(r"(\d{2}:\d{2})\s*inclusive\s*to\s*(\d{2}:\d{2})\s*exclusive", t)
    return out
