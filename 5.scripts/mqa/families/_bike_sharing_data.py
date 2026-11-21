"""Readers and calculators for the UCI Bike Sharing day.csv / hour.csv, Readme.txt and publisher metadata.

Everything is read from the files at run time. Dates are the literal dteday labels, hours the literal hr labels.
"""
from __future__ import annotations

import calendar
import json
import re
from datetime import date
from functools import lru_cache

import pandas as pd

from ..core import norm

VARS = ("temp", "atemp", "hum", "windspeed")
MONTHS = {m.lower(): i for i, m in enumerate(calendar.month_name) if m}
MONTHS.update({m.lower(): i for i, m in enumerate(calendar.month_abbr) if m})
HOLIDAYS = {r"christmas(?: day)?": (12, 25), r"new year'?s(?: day)?": (1, 1),
            r"independence day|fourth of july|july 4th": (7, 4), r"leap day": (2, 29)}


@lru_cache(maxsize=None)
def table(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


@lru_cache(maxsize=None)
def blank_cells(path: str) -> int:
    raw = pd.read_csv(path, dtype=str, keep_default_na=False)
    return int(raw.apply(lambda c: c.str.strip().eq("")).to_numpy().sum())


@lru_cache(maxsize=None)
def metadata(path: str) -> dict:
    return json.loads(open(path, encoding="utf-8").read()).get("data", {})


def meta_var(meta: dict, name: str) -> dict:
    return next((v for v in meta.get("variables", []) if v.get("name") == name), {})


@lru_cache(maxsize=None)
def readme_fields(path: str) -> dict:
    """field name -> description, from the '- name : description' lines of the Readme."""
    out = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        m = re.match(r"\s*[-+]\s*(\w+)\s*:\s*(.*)", line)
        if m and m.group(1) not in out:
            out[m.group(1)] = m.group(2).strip()
    return out


@lru_cache(maxsize=None)
def readme_text(path: str) -> str:
    return open(path, encoding="utf-8", errors="replace").read()


def sentence(text: str, needle: str):
    """The whole sentence of a (line-wrapped) text containing needle, or None."""
    flat = re.sub(r"\s+", " ", text)
    return next((s.strip() for s in re.split(r"(?<=\.)\s+(?=[A-Z])", flat) if needle in s), None)


def readme_record_counts(text: str) -> dict:
    """{'hour.csv': 17379, ...} from 'hour.csv : ... Records: N'."""
    return {m.group(1): int(m.group(2)) for m in re.finditer(r"(\w+\.csv)\b[^\n]*?Records:\s*(\d+)", text)}


def readme_weather(text: str) -> dict:
    out, on = {}, False
    for line in text.splitlines():
        if "weathersit" in line:
            on = True
            continue
        m = re.match(r"\s*-\s*(\d)\s*:\s*(.*)", line)
        if on and m:
            out[int(m.group(1))] = m.group(2).strip()
        elif on and out:
            break
    return out


def code_map(desc: str) -> dict:
    """'1:springer, 2:summer' -> {1: 'springer', 2: 'summer'}."""
    return {int(k): v.strip() for k, v in re.findall(r"(\d)\s*:\s*([A-Za-z]+)", desc or "")}


def conversion(desc: str):
    """Parse a documented normalisation. Returns (kind, params): ('div', N) or ('minmax', (tmin, tmax))."""
    m = re.search(r"t_min\s*=\s*([+-]?\d+(?:\.\d+)?)\s*,\s*t_max\s*=\s*([+-]?\d+(?:\.\d+)?)", desc or "")
    if m:
        return "minmax", (float(m.group(1)), float(m.group(2)))
    m = re.search(r"divided (?:to|by)\s*(\d+(?:\.\d+)?)", desc or "")
    if m:
        return "div", float(m.group(1))
    return None, None


def denorm(v: float, kind: str, p) -> float:
    return v * p if kind == "div" else p[0] + v * (p[1] - p[0])


def parse_dates(text: str) -> list[str]:
    """ISO date labels named in the question, in order of appearance; day ranges are expanded."""
    t, found = norm(text), []
    mon = "|".join(sorted(MONTHS, key=len, reverse=True))
    for m in re.finditer(r"\b(\d{4})-(\d{2})-(\d{2})\b", t):
        found.append((m.start(), [(int(m.group(1)), int(m.group(2)), int(m.group(3)))]))
    for m in re.finditer(rf"\b(\d{{1,2}})(?:st|nd|rd|th)?(?:\s*(?:-|to|and)\s*(\d{{1,2}})(?:st|nd|rd|th)?)?\s+({mon})\.?,?\s+(\d{{4}})", t):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        found.append((m.start(), [(int(m.group(4)), MONTHS[m.group(3)], d) for d in range(a, b + 1)]))
    for m in re.finditer(rf"\b({mon})\.?\s+(\d{{1,2}})(?:st|nd|rd|th)?(?:\s*(?:-|to)\s*(\d{{1,2}}))?,?\s+(\d{{4}})", t):
        a, b = int(m.group(2)), int(m.group(3) or m.group(2))
        found.append((m.start(), [(int(m.group(4)), MONTHS[m.group(1)], d) for d in range(a, b + 1)]))
    years = [int(y) for y in re.findall(r"\b(20\d\d)\b", t)]
    for pat, (mo, dd) in HOLIDAYS.items():
        for m in re.finditer(pat, t):
            y = re.search(r"\b(20\d\d)\b", t[m.end():m.end() + 20])
            y = int(y.group(1)) if y else (years[0] if years else None)
            if y:
                found.append((m.start(), [(y, mo, dd)]))
    out = []
    for _, ds in sorted(found, key=lambda x: x[0]):
        for y, mo, dd in ds:
            try:
                iso = date(y, mo, dd).isoformat()
            except ValueError:
                continue
            if iso not in out:
                out.append(iso)
    return out


def parse_hour(text: str):
    t = norm(text)
    m = re.search(r"\b(?:hour(?: label)?|hr)\s*=?\s*(\d{1,2})\b", t) or re.search(r"\b(\d{1,2}):00\b", t)
    return int(m.group(1)) if m and int(m.group(1)) < 24 else None


def parse_decimals(text: str, default: int = 2) -> int:
    words = {"zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}
    m = re.search(r"\b(zero|one|two|three|four|five|six|\d)\s+decimal", norm(text))
    return (words.get(m.group(1)) if m.group(1) in words else int(m.group(1))) if m else default


def mentioned_var(text: str):
    t = norm(text)
    if re.search(r"\batemp\b|feel(ing|s)?[- ]like|feeling temp|apparent temp", t):
        return "atemp"
    for v, pat in (("hum", r"\bhum\b|humidity"), ("windspeed", r"windspeed|wind speed|\bwind\b"),
                   ("temp", r"\btemp\b|temperature|celsius")):
        if re.search(pat, t):
            return v
    return None


def day_coverage(h: pd.DataFrame, iso: str) -> dict:
    s = h[h.dteday == iso]
    hrs = sorted(s.hr.astype(int))
    return {"rows": len(s), "hours": hrs, "absent": [x for x in range(24) if x not in hrs],
            "inst": (int(s.instant.min()), int(s.instant.max())) if len(s) else None,
            "cnt": int(s.cnt.sum()), "casual": int(s.casual.sum()), "registered": int(s.registered.sum())}


def ranges(xs: list[int]) -> str:
    """[0,1,2,5] -> '0-2, 5'."""
    out, i = [], 0
    while i < len(xs):
        j = i
        while j + 1 < len(xs) and xs[j + 1] == xs[j] + 1:
            j += 1
        out.append(f"{xs[i]}" if i == j else f"{xs[i]}-{xs[j]}")
        i = j + 1
    return ", ".join(out)


def weekday_name(iso: str) -> str:
    return calendar.day_name[date.fromisoformat(iso).weekday()]


def long_date(iso: str) -> str:
    """'2012-02-29' -> '29 February 2012'."""
    d = date.fromisoformat(iso)
    return f"{d.day} {calendar.month_name[d.month]} {d.year}"


def labels_text(xs: list[int]) -> str:
    """Absent hour labels as a clause: 'hour label 4 is absent' / 'hour labels 0-12 (13 labels) are absent'."""
    if not xs:
        return "no hour label is absent"
    if len(xs) == 1:
        return f"hour label {xs[0]} is absent"
    return f"hour labels {ranges(xs)} ({len(xs)} labels) are absent"


def missing_summary(d: pd.DataFrame, h: pd.DataFrame) -> dict:
    per = h.groupby("dteday").size().reindex(d.dteday, fill_value=0)
    short = per[per < 24]
    return {"dates": len(d), "expected": 24 * len(d), "rows": len(h), "absent": int((24 - per).sum()),
            "affected": int(len(short)), "worst": short.sort_values(kind="stable").head(5),
            "zero_row_dates": int((per == 0).sum())}
