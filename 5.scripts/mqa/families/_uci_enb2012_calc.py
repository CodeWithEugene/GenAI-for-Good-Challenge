"""Readers and calculators for the UCI Energy Efficiency (ENB2012) workbook and CSV.

Everything is read from the files at run time; row numbers are physical worksheet rows.
"""
from __future__ import annotations

import csv
import re
from functools import lru_cache
import openpyxl

FEATS = [f"X{i}" for i in range(1, 9)]


@lru_cache(maxsize=None)
def workbook(path: str) -> dict:
    """Pick the sheet holding the table, return its records plus a structural survey of the workbook."""
    wb = openpyxl.load_workbook(path)  # stored values; the file has no formulas
    sheets = []
    for ws in wb.worksheets:
        cells = [c for row in ws.iter_rows() for c in row if c.value is not None]
        sheets.append({"name": ws.title, "dims": ws.dimensions, "max_row": ws.max_row,
                       "max_col": ws.max_column, "nonempty": len(cells)})
    ws = wb[max(sheets, key=lambda s: s["nonempty"])["name"]]
    header = [c.value for c in ws[1]]
    cols = [i for i, h in enumerate(header) if isinstance(h, str) and h.strip()]
    names = [header[i].strip() for i in cols]
    recs, last, missing = [], 1, []
    for row in ws.iter_rows(min_row=2):
        vals = [row[i].value for i in cols]
        if all(v is None for v in vals):
            continue
        r = row[0].row
        last = r
        missing += [f"{row[i].column_letter}{r}" for i, v in zip(cols, vals) if v is None]
        recs.append({"row": r, **dict(zip(names, vals))})
    extra_cols = [openpyxl.utils.get_column_letter(i + 1) for i in range(ws.max_column) if i not in cols]
    extra_nonempty = sum(1 for row in ws.iter_rows() for c in row
                         if c.column_letter in extra_cols and c.value is not None)
    blank_below = sum(1 for row in ws.iter_rows(min_row=last + 1) if all(c.value is None for c in row))
    return {"sheet": ws.title, "sheets": sheets, "names": names, "recs": recs, "last_row": last,
            "first_col": openpyxl.utils.get_column_letter(cols[0] + 1),
            "last_col": openpyxl.utils.get_column_letter(cols[-1] + 1),
            "letters": {n: openpyxl.utils.get_column_letter(i + 1) for n, i in zip(names, cols)},
            "missing": missing, "extra_cols": extra_cols, "extra_nonempty": extra_nonempty,
            "blank_below": blank_below, "dims": ws.dimensions, "max_row": ws.max_row}


@lru_cache(maxsize=None)
def csv_rows(path: str) -> list:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [{"line": i + 2, **{k: float(v) for k, v in r.items()}} for i, r in enumerate(csv.DictReader(f))]


def key(rec) -> tuple:
    return tuple(round(float(rec[f]), 9) for f in FEATS)


def num(v) -> str:
    """Native value without float noise: 6.366, 514.5, 0.98, 2."""
    return f"{float(v):.10g}"


def select(recs, conds):
    """conds: [(var, op, value)] with op in = <= >= < >."""
    ops = {"=": lambda a, b: abs(a - b) < 1e-9, "<=": lambda a, b: a <= b + 1e-12, ">=": lambda a, b: a >= b - 1e-12,
           "<": lambda a, b: a < b - 1e-12, ">": lambda a, b: a > b + 1e-12}
    return [r for r in recs if all(ops[op](float(r[v]), val) for v, op, val in conds)]


def argext(recs, var, fn=min):
    best = fn(float(r[var]) for r in recs)
    return best, [r for r in recs if abs(float(r[var]) - best) < 1e-12]


def concordance(wrecs, crecs, tol):
    cmap = {key(r): r for r in crecs}
    matched = [(w, cmap[key(w)]) for w in wrecs if key(w) in cmap]
    diffs = {y: [(w, c) for w, c in matched if abs(float(w[y]) - c[y]) > tol] for y in ("Y1", "Y2")}
    return {"matched": len(matched), "w_only": len(wrecs) - len(matched),
            "c_only": len(crecs) - len({key(w) for w, _ in matched}),
            "w_dups": len(wrecs) - len({key(w) for w in wrecs}), "c_dups": len(crecs) - len(cmap), "diffs": diffs}


def pareto(recs, a="Y1", b="Y2"):
    """Non-dominated rows when minimising a and b."""
    out = []
    for r in recs:
        x, y = float(r[a]), float(r[b])
        if not any(float(s[a]) <= x and float(s[b]) <= y and (float(s[a]) < x or float(s[b]) < y) for s in recs):
            out.append(r)
    return sorted(out, key=lambda r: (float(r[a]), float(r[b]), r["row"]))


def tie_alpha(r1, r2, a="Y1", b="Y2"):
    """alpha where alpha*a + (1-alpha)*b is equal for both rows; None if parallel."""
    d1 = float(r1[a]) - float(r1[b])
    d2 = float(r2[a]) - float(r2[b])
    if abs(d1 - d2) < 1e-15:
        return None
    return (float(r2[b]) - float(r1[b])) / (d1 - d2)


def groups(recs, by):
    out = {}
    for r in recs:
        out.setdefault(tuple(num(r[v]) for v in by), []).append(r)
    return out


def cooccur(recs, a, b):
    """{value of a: {value of b: count}}"""
    out = {}
    for r in recs:
        d = out.setdefault(num(r[a]), {})
        d[num(r[b])] = d.get(num(r[b]), 0) + 1
    return out


def distinct(recs, var):
    out = {}
    for r in recs:
        out[num(r[var])] = out.get(num(r[var]), 0) + 1
    return dict(sorted(out.items(), key=lambda kv: float(kv[0])))


def varying(recs, exclude=()):
    """Features (other than excluded) that take more than one value in recs."""
    return [f for f in FEATS if f not in exclude and len({num(r[f]) for r in recs}) > 1]


def pairs_present(recs, a, b):
    return sorted({(num(r[a]), num(r[b])) for r in recs}, key=lambda p: (float(p[0]), float(p[1])))


__all__ = ["workbook", "csv_rows", "select", "argext", "concordance", "pareto", "tie_alpha", "groups",
           "cooccur", "distinct", "varying", "pairs_present", "num", "key", "FEATS"]


def listing(items) -> str:
    """'2, 3, 4 and 5'"""
    items = [str(x) for x in items]
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def pl(n, word) -> str:
    return f"{n} {word}" + ("" if n == 1 else "s")


def yesno(t) -> bool:
    """True when the (normalised) question contains a yes/no sentence."""
    return bool(re.search(r"(^|[.?!]\s+)(can|could|is|are|does|do|did|should|will|would|may)\b", t))
