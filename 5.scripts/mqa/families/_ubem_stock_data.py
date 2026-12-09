"""Urban Building Energy Stock v3: loaders, dictionary, line lookup and question parsers."""
import re
from functools import lru_cache
from pathlib import Path

import openpyxl
import pandas as pd

from ..core import REPO, fmt, norm

CSV = "urban_building_stock_datasets_21022024.csv"
XLSX = "ReadMe_21022024.xlsx"
NOTE = "SourceNote.txt"
SHEET = "ReadMe"
EUI = "Energy_Use_Intensity"
# wording -> column, for questions that name a field loosely
ALIASES = [(r"\beui\b|energy use intensity", EUI), (r"hvac (parameter|efficiency|value|bound)|\bcop\b", "HVAC_Efficiency"),
           (r"area[- ]field|building area", "Total_Building_Area"), (r"hot[- ]water (rate|usage)", "Domestic_Hot_Water_Usage"),
           (r"lighting density", "Lighting_Density"), (r"window[- ]to[- ]wall", "Window_to_Wall_Ratio"),
           (r"weather", "Weather_File"), (r"renewable", "Renewable_Energy_Usage"), (r"\btype\b", "Building_Type"),
           (r"wall (insulation )?u[- ]value", "Wall_Insulation_U-Value")]
COMPONENTS = [(r"lighting", "Interior_Lighting_Energy"), (r"equipment", "Interior_Equipment_Energy"),
              (r"photovoltaic|\bpv\b", "Photovoltaic_Power"), (r"water[_ ]systems|water", "Water_Systems_Energy")]


@lru_cache(maxsize=2)
def frame(path: str) -> pd.DataFrame:
    """All data rows, exact floats; cached as pickle keyed by file size and mtime. CSV line = index + 2."""
    p = Path(path)
    st = p.stat()
    cache = REPO / "outputs" / "cache" / f"ubem_{p.stem}_{st.st_size}_{int(st.st_mtime)}.pkl"
    if cache.exists():
        return pd.read_pickle(cache)
    df = pd.read_csv(p, float_precision="round_trip", dtype={"Weather_File": str}, low_memory=False)
    cache.parent.mkdir(parents=True, exist_ok=True)
    df.to_pickle(cache)
    return df


@lru_cache(maxsize=2)
def file_lines(path: str) -> int:
    with open(path, "rb") as f:
        return sum(1 for _ in f)


@lru_cache(maxsize=2)
def dictionary(path: str) -> list[dict]:
    """ReadMe rows: [{row, name, type, label, unit, desc}] in sheet order ([] when no workbook is supplied)."""
    if not path:
        return []
    ws = openpyxl.load_workbook(path, read_only=True, data_only=True)[SHEET]
    out = []
    for i, r in enumerate(ws.iter_rows(min_row=2, max_col=5, values_only=True), start=2):
        if r[0]:
            out.append(dict(row=i, name=str(r[0]).strip(), type=r[1], label=r[2], unit=str(r[3]).strip(),
                            desc=str(r[4] or "").strip()))
    return out


def entry(path: str, col: str):
    return next((d for d in dictionary(path) if d["name"] == col), None)


def columns_in(text: str, cols, loose: bool = True) -> list[str]:
    """CSV/workbook column names mentioned in text, in order of appearance (aliases when loose)."""
    t = norm(text)
    hits = {}
    for c in cols:
        m = re.search(r"(?<![\w-])" + re.escape(c.lower()) + r"(?![\w-])", t)
        if m:
            hits[c] = m.start()
    if loose:
        for pat, c in ALIASES:
            m = re.search(pat, t)
            if m and c in cols and c not in hits:
                hits[c] = m.start()
    return sorted(hits, key=hits.get)


def lines_in(text: str) -> list[int]:
    """CSV line numbers named in text; 'first data record' is line 2 (line 1 is the header)."""
    t = norm(text)
    out = []
    for m in re.finditer(r"\blines? (\d+(?:\s*(?:,|and|&|to)\s*\d+)*)", t):
        out += [int(x) for x in re.findall(r"\d+", m.group(1))]
    if re.search(r"first (data )?(record|row)", t):
        out.insert(0, 2)
    return list(dict.fromkeys(out))


def row(df, line: int):
    return df.iloc[line - 2]


def val(x) -> str:
    """Full-precision source value as text."""
    if isinstance(x, float) and x.is_integer() and abs(x) < 1e15:
        r = repr(float(x))  # float(): numpy scalars would repr as 'np.float64(0.0)'
        return r.rstrip("0").rstrip(".") if "e" not in r else r
    return str(x)


def num_after(text: str, pat: str):
    """First number right before a unit pattern, e.g. num_after(q, r'm²|m2') -> 160.5."""
    m = re.search(r"(-?\d[\d,]*(?:\.\d+)?)\s*(?:" + pat + ")", norm(text))
    return float(m.group(1).replace(",", "")) if m else None


def num_before(text: str, pat: str):
    """First number right after a phrase, e.g. num_before(q, r'efficiency') -> 0.8."""
    m = re.search(r"(?:" + pat + r")\D{0,12}?(-?\d[\d,]*(?:\.\d+)?)", norm(text))
    return float(m.group(1).replace(",", "")) if m else None


OPS = {"≥": ">=", "≤": "<=", ">=": ">=", "<=": "<=", ">": ">", "<": "<", "=": "=="}


def filters(text: str, df) -> list[tuple]:
    """Parse filter conditions: numeric 'Column >= x' plus categorical labels named in the text."""
    t = norm(text)
    out = []
    for c in df.columns:
        for m in re.finditer(re.escape(c.lower()) + r"\s*(≥|≤|>=|<=|>|<|=)\s*(-?\d+(?:\.\d+)?)", t):
            out.append((c, OPS[m.group(1)], float(m.group(2))))
    for c in ("Weather_File", "Building_Type"):
        vals = [v for v in df[c].astype(str).unique()
                if re.search(r"(?<![\w.])" + re.escape(v.lower()) + r"(?![\w.])", t)]
        # 'Semi Detached' also contains 'Detached': keep the longest label only
        vals = [v for v in vals if not any(v != w and v.lower() in w.lower() for w in vals)]
        out += [(c, "==", v) for v in vals]
    m = re.search(r"renewable[\w ]{0,20}?\b(yes|no)\b", t)
    if m:
        out.append(("Renewable_Energy_Usage", "==", m.group(1).capitalize()))
    return out


def apply(df, conds):
    mask = pd.Series(True, index=df.index)
    for c, op, v in conds:
        s = df[c].astype(str) if isinstance(v, str) else df[c]
        mask &= {"==": s == v, ">=": s >= v, "<=": s <= v, ">": s > v, "<": s < v}[op]
    return df[mask]


def cond_text(conds) -> str:
    return ", ".join(f"{c} {op} {v if isinstance(v, str) else fmt(v, 2).rstrip('0').rstrip('.')}" for c, op, v in conds)


def shortlist_spec(q):
    """Shortlist filters and ranking from the Context (or question): text after 'Shortlist:'."""
    for t in (q.context, q.question):
        m = re.search(r"shortlist:(.*?)(?:\. rank|$)", t, flags=re.I | re.S)
        if m:
            return m.group(1)
    return None
