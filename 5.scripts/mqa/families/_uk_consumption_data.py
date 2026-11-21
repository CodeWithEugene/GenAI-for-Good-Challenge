"""Readers for the NEED headline consumption workbooks (England and Wales, Scotland; XLSX and ODS).

Each data sheet Table_N holds three side-by-side sub-tables (a: number of dwellings, b: mean kWh,
c: median kWh) under one 'Year' header row. Stored values carry full precision from the
unrounded years on; the number format '#,##0' displays whole numbers. '[no data]' marks
missing or suppressed cells. The ODS copy holds the same stored values; its sheet names use
underscores (Table_17_1, Cover_sheet) and each cell also carries its displayed text.
"""
from __future__ import annotations

import re
import zipfile
from dataclasses import dataclass, field
from functools import lru_cache

import openpyxl
from lxml import etree

from ..core import col_letter, fmt, norm

METRICS = (("count", r"number of dwellings"), ("mean", r"\bmean\b"), ("median", r"\bmedian\b"))
GEOS = {"EW": ("Consumption_headline_EW_2024.xlsx", "Consumption_headline_EW_2024.ods", "England and Wales"),
        "SC": ("Consumption_headline_Scotland_2024.xlsx", "Consumption_headline_Scotland_2024.ods", "Scotland")}
GUIDE = "SourceGuide.txt"


@dataclass
class Table:
    sheet: str
    title: str
    coverage: str
    groups: dict = field(default_factory=dict)   # metric -> {label: col0}
    subtitles: dict = field(default_factory=dict)  # metric -> sub-table title
    years: dict = field(default_factory=dict)    # year -> row0
    header_row0: int = 0


@lru_cache(maxsize=None)
def cells(path: str) -> dict:
    """{sheet: [[(value, number_format), ...], ...]} with stored (not displayed) values."""
    wb = openpyxl.load_workbook(path, data_only=True)
    return {ws.title: [[(c.value, c.number_format) for c in row] for row in ws.iter_rows()] for ws in wb}


@lru_cache(maxsize=None)
def ods_cells(path: str) -> dict:
    """{sheet: [[(value, displayed_text), ...]]} from an ODS content.xml (repeats expanded)."""
    ns = {"table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
          "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0",
          "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0"}
    T, O = "{%s}" % ns["table"], "{%s}" % ns["office"]
    root = etree.fromstring(zipfile.ZipFile(path).read("content.xml"))
    out = {}
    for t in root.iter(T + "table"):
        rows = []
        for r in t.iter(T + "table-row"):
            row = []
            for c in r:
                if c.tag not in (T + "table-cell", T + "covered-table-cell"):
                    continue
                n = int(c.get(T + "number-columns-repeated", "1"))
                txt = "\n".join("".join(p.itertext()) for p in c.findall("text:p", ns))
                v = float(c.get(O + "value")) if c.get(O + "value-type") in ("float", "percentage") else (txt or None)
                row.extend([(v, txt)] * (n if n < 500 else 1))
            rr = int(r.get(T + "number-rows-repeated", "1"))
            rows.extend([row] * (rr if rr < 500 else 1))
        out[t.get(T + "name")] = rows
    return out


def ods_sheet(sheet: str) -> str:
    return sheet.replace(" ", "_").replace(".", "_")


def ods_display(path: str, sheet: str, r0: int, c0: int):
    """(stored value, displayed text) of one ODS cell, or None."""
    rows = ods_cells(path).get(ods_sheet(sheet), [])
    if r0 < len(rows) and c0 < len(rows[r0]):
        return rows[r0][c0]
    return None


def display(value, number_format: str) -> str:
    """How the XLSX shows a stored number with its format ('#,##0' -> whole number with separators)."""
    if not isinstance(value, (int, float)):
        return str(value)
    m = re.search(r"0(?:\.(0+))?", number_format or "")
    nd = len(m.group(1) or "") if m else 0
    return fmt(value, nd, sep="," in (number_format or ""))


def text_rows(path: str, sheet: str) -> list[tuple[str, str]]:
    """[(cell address, text)] for every string cell of a sheet (cover, notes, contents)."""
    out = []
    for r0, row in enumerate(cells(path).get(sheet, [])):
        for c0, (v, _) in enumerate(row):
            if isinstance(v, str) and v.strip():
                out.append((f"{col_letter(c0)}{r0 + 1}", v.strip()))
    return out


def find_text(path: str, sheet: str, pattern: str):
    """First (address, text) on a sheet whose normalised text matches pattern."""
    return next(((a, t) for a, t in text_rows(path, sheet) if re.search(pattern, norm(t))), None)


def notes(path: str) -> dict:
    """{'Note 1': (row address, description)} from the Notes sheet."""
    out = {}
    for r0, row in enumerate(cells(path).get("Notes", [])):
        if row and isinstance(row[0][0], str) and re.match(r"note \d+", norm(row[0][0]).strip()):
            desc = row[1][0] if len(row) > 1 else ""
            out[re.sub(r"\s+", " ", row[0][0]).strip().title()] = (f"Notes, cell B{r0 + 1}", str(desc).strip())
    return out


@lru_cache(maxsize=None)
def contents(path: str) -> dict:
    """{sheet name: title} from the Contents sheet."""
    out = {}
    for row in cells(path).get("Contents", []):
        if len(row) > 1 and isinstance(row[0][0], str) and isinstance(row[1][0], str) and row[0][0].strip().startswith("Table_"):
            out[row[0][0].strip()] = row[1][0].strip()
    return out


@lru_cache(maxsize=None)
def table(path: str, sheet: str) -> Table | None:
    rows = cells(path).get(sheet)
    if not rows:
        return None
    hdr = next((i for i, r in enumerate(rows) if r and r[0][0] == "Year"), None)
    if hdr is None:
        return None
    t = Table(sheet, str(rows[0][0][0] or ""), str(rows[1][0][0] or "") if len(rows) > 1 else "", header_row0=hdr)
    header = rows[hdr]
    starts = [c for c, (v, _) in enumerate(header) if v == "Year"]
    for k, start in enumerate(starts):
        sub = str(rows[hdr - 1][start][0] or "")
        metric = next((m for m, p in METRICS if re.search(p, norm(sub))), f"group{k}")
        labels = {}
        for c in range(start + 1, len(header)):
            v = header[c][0]
            if v is None or v == "Year":
                break
            labels[str(v).strip()] = c
        t.groups[metric], t.subtitles[metric] = labels, sub
    for r in range(hdr + 1, len(rows)):
        v = rows[r][0][0]
        if isinstance(v, (int, float)) and 1900 < v < 2100:
            t.years[int(v)] = r
    return t


def find_table(path: str, fuel: str, dimension: str) -> Table | None:
    """Table whose Contents title reads '<Fuel> consumption by <dimension...>'."""
    for sheet, title in contents(path).items():
        if re.search(rf"^{fuel} consumption by {dimension}", norm(title)):
            return table(path, sheet)
    return None


def value(path: str, t: Table, metric: str, label: str, year: int):
    """(stored value, cell address, displayed text) or None when the year or column is absent."""
    col = t.groups.get(metric, {}).get(label)
    row = t.years.get(year)
    if col is None or row is None:
        return None
    v, nf = cells(path)[t.sheet][row][col]
    return v, f"{col_letter(col)}{row + 1}", display(v, nf)


def band_bounds(label: str):
    """Floor-area band label -> (low, high) in m²: '50 or less' (0, 50), '51 - 100', 'Over 200' (201, inf)."""
    s = norm(label)
    if m := re.match(r"(\d+)\s*or less", s):
        return 0, int(m.group(1))
    if m := re.match(r"(\d+)\s*-\s*(\d+)", s):
        return int(m.group(1)), int(m.group(2))
    if m := re.match(r"over\s*(\d+)", s):
        return int(m.group(1)) + 1, float("inf")
    return None


def label_matches(text: str, labels) -> list[tuple[int, str]]:
    """[(position, label)] for column labels named in text; a match inside a longer one is dropped."""
    t = norm(text)
    hits = []
    for lab in labels:
        words = [w for w in re.split(r"[\s-]+", norm(lab)) if w]
        if not words or words[0] in ("unknown", "year"):
            continue
        pat = r"[\s-]*".join(map(re.escape, words)) + ("" if re.search(r"\d", lab) else "s?")
        for m in re.finditer(rf"(?<![\w-]){pat}(?!\w)", t):
            hits.append((m.start(), m.end(), lab))
    keep = [h for h in hits if not any(o != h and o[0] <= h[0] and h[1] <= o[1] and (o[1] - o[0]) > (h[1] - h[0]) for o in hits)]
    out, seen = [], set()
    for s, _, lab in sorted(keep):
        if lab not in seen:
            seen.add(lab)
            out.append((s, lab))
    return out


def bands_in(text: str, labels) -> list[str]:
    """Floor-area bands a question names by range ('between 201 and 250', 'up to 100 m²')."""
    t = norm(text)
    bounds = {lab: band_bounds(lab) for lab in labels if band_bounds(lab)}
    out = []
    for m in re.finditer(r"(\d+)\s*(?:and|to|-)\s*(\d+)\s*(?:m|sq)", t):
        lo, hi = int(m.group(1)), int(m.group(2))
        out += [lab for lab, b in bounds.items() if b == (lo, hi)]
    for m in re.finditer(r"(?:up to|under|below|at most|no more than|less than)\s*(\d+)\s*(?:m|sq)", t):
        lim = int(m.group(1))
        out += [lab for lab, b in bounds.items() if b[1] <= lim and not any(  # finest bands only
            o != lab and b2[0] >= b[0] and b2[1] <= b[1] for o, b2 in bounds.items())]
    return list(dict.fromkeys(out))


def subtotal_structure(labels) -> list[tuple[str, list[str]]]:
    """[('All houses', [components...]), ...]: an 'All X' column sums the columns since the previous one."""
    out, comp = [], []
    for lab in labels:
        if norm(lab).startswith("all ") and norm(lab) != "all dwellings":
            out.append((lab, comp))
            comp = []
        elif norm(lab) not in ("all dwellings",):
            comp.append(lab)
    return out
