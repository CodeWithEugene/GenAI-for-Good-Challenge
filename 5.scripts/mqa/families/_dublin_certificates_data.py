"""Readers and calculators for the Dublin City Council display energy certificate snapshots.

Certificate CSVs: one row per building, header on file line 1, so data row i (0-based) is file line i + 2.
historic-monthly.csv: month rows (January..December, 'Febuary' spelled as in the file) plus a Totals row,
one column per year; blank cells are unpopulated months.
"""
import csv
import json
import math
import re
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path

AREA, HEAT, ELEC = "Total m²", "Heating kWh/m²/yr", "Electricity kWh/m²/yr"
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august",
          "september", "october", "november", "december"]
EXCEL_EPOCH = date(1899, 12, 30)  # Analysis.md: Excel 1900-system serial convention


def num(v):
    try:
        return float(str(v).strip())
    except (TypeError, ValueError):
        return None


@lru_cache(maxsize=None)
def load_certs(path: str) -> tuple:
    """Rows as dicts (stripped keys, raw string values) with '_line' = 1-based file line."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = []
        for i, r in enumerate(csv.DictReader(f)):
            d = {k.strip(): (v if v is not None else "") for k, v in r.items()}
            d["_line"] = i + 2
            rows.append(d)
    return tuple(rows)


def proxy(row, kind: str) -> float:
    """Annualised proxy (kWh/yr) = floor area x intensity; kind in heat, elec, both."""
    a = num(row[AREA])
    h, e = num(row[HEAT]), num(row[ELEC])
    return {"heat": a * h, "elec": a * e, "both": a * h + a * e}[kind]


def total_proxy(rows, kind: str) -> float:
    return math.fsum(proxy(r, kind) for r in rows)


def simple_mean(rows, col=ELEC) -> float:
    return math.fsum(num(r[col]) for r in rows) / len(rows)


def weighted_mean(rows, col=ELEC) -> float:
    return math.fsum(num(r[AREA]) * num(r[col]) for r in rows) / math.fsum(num(r[AREA]) for r in rows)


def by_name(rows) -> dict:
    return {r["Building"]: r for r in rows}


def common_names(snapshots: dict) -> list:
    """Names present in every snapshot, in the order of the earliest snapshot."""
    years = sorted(snapshots)
    sets = [set(by_name(snapshots[y])) for y in years]
    return [r["Building"] for r in snapshots[years[0]] if all(r["Building"] in s for s in sets)]


def excel_date(serial: float) -> date:
    return EXCEL_EPOCH + timedelta(days=serial)


@lru_cache(maxsize=None)
def load_geojson(path: str) -> dict:
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    feats = d.get("features", [])
    return {"name": d.get("name"), "crs": d.get("crs"), "n": len(feats),
            "geoms": sum(1 for f in feats if f.get("geometry")),
            "null": sum(1 for f in feats if not f.get("geometry"))}


@lru_cache(maxsize=None)
def load_monthly(path: str) -> dict:
    """{'years': [..], 'months': [(label, line, {year: value|None})], 'totals': (line, {year: value|None})}."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    years = [int(y) for y in rows[0][1:] if y.strip()]
    months, totals = [], None
    for i, r in enumerate(rows[1:], start=2):
        if not r or not r[0].strip():
            continue
        vals = {y: num(r[j + 1]) if j + 1 < len(r) else None for j, y in enumerate(years)}
        if re.match(r"total", r[0].strip(), re.I):
            totals = (i, vals)
        else:
            months.append((r[0].strip(), i, vals))
    return {"years": years, "months": months, "totals": totals}


def month_index(label: str) -> int:
    """0-based month number for a row label, tolerating misspellings such as 'Febuary'."""
    lab = label.lower()
    for i, m in enumerate(MONTHS):
        if lab == m or lab[:3] == m[:3]:
            return i
    return -1


def year_summary(mon: dict, year: int) -> dict:
    vals = [(lab, line, v[year]) for lab, line, v in mon["months"]]
    pop = [(lab, line, x) for lab, line, x in vals if x is not None]
    total_line, tv = mon["totals"] if mon["totals"] else (None, {})
    peak = max(pop, key=lambda t: t[2]) if pop else None
    return {"populated": pop, "blank": [lab for lab, _, x in vals if x is None],
            "sum": math.fsum(x for _, _, x in pop), "totals_row": tv.get(year), "totals_line": total_line,
            "peak": peak, "first_line": vals[0][1] if vals else None, "last_line": vals[-1][1] if vals else None}
