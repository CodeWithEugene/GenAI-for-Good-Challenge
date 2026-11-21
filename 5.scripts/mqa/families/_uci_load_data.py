"""Readers and calculators for the UCI ElectricityLoadDiagrams eight-client projection.

The CSV is semicolon-delimited with decimal commas. Each value is the client's average power in kW over a
15-minute interval; energy in kWh = value / 4 (publisher metadata). Timestamps are used as literal labels:
"rows labelled D" means every row whose timestamp string starts with D (00:00:00 .. 23:45:00).
"""
import calendar
import json
import re
from datetime import date
from functools import lru_cache
from itertools import combinations

import pandas as pd

MONTHS = {m.lower(): i for i, m in enumerate(calendar.month_name) if m}
MONTHS.update({m.lower(): i for i, m in enumerate(calendar.month_abbr) if m})
_MON = "|".join(sorted(MONTHS, key=len, reverse=True))


@lru_cache(maxsize=2)
def load(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, sep=";", decimal=",", dtype={"timestamp": str})
    df["date"] = df["timestamp"].str[:10]
    df["hm"] = df["timestamp"].str[11:16]
    df["line"] = df.index + 2  # physical file line (header is line 1)
    return df


@lru_cache(maxsize=2)
def meta(path: str) -> dict:
    return json.loads(open(path, encoding="utf-8").read())["data"]


def clients(df) -> list:
    return [c for c in df.columns if re.fullmatch(r"MT_\d+", c)]


# ---------- parsing question text ----------

def parse_clients(text: str) -> list:
    out = []
    for m in re.finditer(r"\bmt[_ ]?(\d+)\b", text, re.I):
        c = f"MT_{int(m.group(1)):03d}"
        if c not in out:
            out.append(c)
    return out


def parse_dates(text: str) -> list:
    """ISO dates and '16 January 2012' / 'January 16, 2012'; a missing year takes the next year in the text."""
    t = text.lower()
    hits = []
    for m in re.finditer(r"\b(\d{4})-(\d{2})-(\d{2})\b", t):
        hits.append((m.start(), int(m.group(1)), int(m.group(2)), int(m.group(3))))
    for m in re.finditer(rf"\b(\d{{1,2}})(?:st|nd|rd|th)?\s+({_MON})\b\.?(?:,?\s+(\d{{4}}))?", t):
        hits.append((m.start(), int(m.group(3)) if m.group(3) else None, MONTHS[m.group(2)], int(m.group(1))))
    for m in re.finditer(rf"\b({_MON})\.?\s+(\d{{1,2}})(?:st|nd|rd|th)?\b(?:,?\s+(\d{{4}}))?", t):
        hits.append((m.start(), int(m.group(3)) if m.group(3) else None, MONTHS[m.group(1)], int(m.group(2))))
    years = [(m.start(), int(m.group())) for m in re.finditer(r"\b(?:19|20)\d\d\b", t)]
    out = []
    for pos, y, mo, d in sorted(hits):
        if y is None:
            y = next((yy for p, yy in years if p > pos), None)
        if y is None:
            continue
        try:
            s = date(y, mo, d).isoformat()
        except ValueError:
            continue
        if s not in out:
            out.append(s)
    return out


def parse_labels(text: str) -> list:
    """Full timestamp labels 'YYYY-MM-DD HH:MM' in the text, as 'YYYY-MM-DD HH:MM:00'."""
    return [f"{m.group(1)} {m.group(2)}:00" for m in re.finditer(r"\b(\d{4}-\d{2}-\d{2})[ t](\d{2}:\d{2})", text)]


def money(s: str) -> float:
    return float(s.replace(",", ""))


def parse_cap(text: str):
    t = text.lower()
    m = re.search(r"(\d[\d,]*(?:\.\d+)?)\s*kw\s+(?:cap|limit|ceiling)", t) or \
        re.search(r"\b(?:cap|limit|ceiling)\w*\b[^.?]*?\bat\s+(\d[\d,]*(?:\.\d+)?)\s*kw\b", t)
    return money(m.group(1)) if m else None


def parse_savings(text: str) -> list:
    """[(client, pct, cost)] from 'MT_125 can save 8% at a cost of €4000'."""
    out = []
    for m in re.finditer(r"\bmt[_ ]?(\d+)\b[^.;]*?\bsav\w*\s+(\d+(?:\.\d+)?)\s*%[^.;]*?€\s*(\d[\d,]*(?:\.\d+)?)",
                         text, re.I):
        out.append((f"MT_{int(m.group(1)):03d}", float(m.group(2)), money(m.group(3))))
    return out


def parse_budget(text: str):
    m = re.search(r"budget[^€\d]{0,20}€\s*(\d[\d,]*(?:\.\d+)?)|€\s*(\d[\d,]*(?:\.\d+)?)\s*budget", text, re.I)
    return money(m.group(1) or m.group(2)) if m else None


def _hm(s: str) -> str:
    h, mm = s.split(":")
    return f"{int(h):02d}:{mm}"


def parse_tariff(text: str) -> list:
    """[(price_per_kWh, lo, hi)] bands over HH:MM labels, hi exclusive; 'remaining' bands are filled last."""
    t = text.replace("’", "'")
    prices = list(re.finditer(r"€\s*(\d+(?:\.\d+)?)\s*/\s*kwh", t, re.I))
    bands, rest = [], []
    for i, m in enumerate(prices):
        end = prices[i + 1].start() if i + 1 < len(prices) else len(t)
        clause = t[m.end():end].lower()
        p = float(m.group(1))
        if b := re.search(r"(?:from|between)\s+(\d{1,2}:\d{2})\s*(?:to|until|and|-)\s*(\d{1,2}:\d{2})", clause):
            bands.append((p, _hm(b.group(1)), _hm(b.group(2))))
        elif b := re.search(r"before\s+(\d{1,2}:\d{2})", clause):
            bands.append((p, "00:00", _hm(b.group(1))))
        elif b := re.search(r"(?:after|from)\s+(\d{1,2}:\d{2})", clause):
            bands.append((p, _hm(b.group(1)), "24:00"))
        else:
            rest.append(p)
    return bands + [(p, None, None) for p in rest]


def parse_window(text: str):
    """('01:00', '02:00') from 'from 01:00 up to but not including 02:00' (hi exclusive), else None."""
    m = re.search(r"from\s+(\d{1,2}:\d{2})\b.{0,40}?(?:to|until|before|including)\s+(\d{1,2}:\d{2})", text, re.I)
    return (_hm(m.group(1)), _hm(m.group(2))) if m else None


# ---------- calculators ----------

def day(df, d: str):
    return df[df["date"] == d]


def kwh(series) -> float:
    return float(series.sum()) / 4.0


def tariff_cost(dd, client, bands):
    """[(price, lo, hi, n_rows, kWh, cost)] for one day; a band with lo None takes all unassigned labels."""
    used = pd.Series(False, index=dd.index)
    out = []
    for p, lo, hi in bands:
        if lo is None:
            sel = ~used
        else:
            sel = (dd["hm"] >= lo) & (dd["hm"] < hi) & ~used
        used |= sel
        e = kwh(dd.loc[sel, client])
        first, last = (dd.loc[sel, "hm"].iloc[0], dd.loc[sel, "hm"].iloc[-1]) if sel.any() else ("", "")
        out.append((p, first, last, int(sel.sum()), e, e * p))
    return out, int((~used).sum())


def combined(dd, cs):
    return dd[cs].sum(axis=1)


def cap_stats(dd, cs, cap):
    tot = combined(dd, cs)
    exc = (tot - cap).clip(lower=0)
    over = dd.loc[exc > 0]
    i = exc.idxmax()
    return {"n_over": len(over), "max_excess": float(exc.max()), "max_label": dd.at[i, "timestamp"],
            "max_total": float(tot.max()), "removed_kwh": float(exc.sum()) / 4.0,
            "first_over": over["timestamp"].iloc[0] if len(over) else None,
            "last_over": over["timestamp"].iloc[-1] if len(over) else None}


def knapsack(items, budget):
    """items: [(name, saving, cost)]. All subsets with cost and saving, best feasible first."""
    rows = []
    for k in range(len(items) + 1):
        for sub in combinations(items, k):
            cost = sum(c for _, _, c in sub)
            rows.append(([n for n, _, _ in sub], sum(s for _, s, _ in sub), cost, cost <= budget + 1e-9))
    return sorted(rows, key=lambda r: (not r[3], -r[1], r[2]))


def runs(mask: pd.Series):
    """Runs of True in a boolean series: [(start_idx, end_idx, length)]."""
    g = (mask != mask.shift()).cumsum()
    m = mask[mask]
    if m.empty:
        return []
    agg = m.groupby(g[mask]).apply(lambda s: (s.index[0], s.index[-1], len(s)))
    return list(agg)


def positive_profile(df, c):
    pos = df[c] > 0
    if not pos.any():
        return None
    f, l = pos.idxmax(), pos[::-1].idxmax()
    inner = [r for r in runs(df.loc[f:l, c] == 0)]
    longest = max(inner, key=lambda r: r[2]) if inner else None
    return {"first": df.at[f, "timestamp"], "first_line": int(df.at[f, "line"]),
            "last": df.at[l, "timestamp"], "last_line": int(df.at[l, "line"]),
            "leading_zeros": int(f - df.index[0]), "trailing_zeros": int(df.index[-1] - l),
            "interior_zero_rows": int(sum(r[2] for r in inner)), "longest_inner": longest}


def dst_days(df) -> dict:
    """Last Sundays of March and October present in the file: {date: ('spring'|'autumn', n_rows)}."""
    out = {}
    counts = df["date"].value_counts()
    for y in sorted({int(d[:4]) for d in counts.index}):
        for mo, kind in ((3, "spring"), (10, "autumn")):
            last = max(dd for dd in range(25, 32) if date(y, mo, dd).weekday() == 6)
            s = date(y, mo, last).isoformat()
            if s in counts.index:
                out[s] = (kind, int(counts[s]))
    return out


def weekday(d: str) -> str:
    return calendar.day_name[date.fromisoformat(d).weekday()]
