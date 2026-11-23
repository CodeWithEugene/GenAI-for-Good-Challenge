"""Readers for the eThekwini (Durban EDGE) electricity family: the utility workbook, the FBE claims
workbook, the PDF data dictionary and the CKAN catalogue record. Columns are found by header text."""
import json
import re
from dataclasses import dataclass
from functools import lru_cache

import openpyxl
import pypdf

from ..core import fmt

ELEC = "electricity-use-ethekwini.xlsx"
FBE = "annual-free-basic-electricity-claims.xlsx"
DICT = "data-dictionary-for-electricity-usage-file.pdf"
CAT = "CatalogueRecord.json"
GUIDE = "SourceGuide.txt"
FBE_WORDS = r"\bfbe\b|free.basic|claims"
CHANGE = r"chang|grow|increase|decrease|compare|direction|relative|from .* to "

# metric key -> (header regex, display name, unit, stored as a fraction (value x 100 = percent))
METRICS = {
    "kva": (r"maximum kva", "maximum kVA", "kVA", False),
    "sold": (r"\bsold\b", "energy sold", "kWh", False),
    "purch": (r"purchased", "energy purchased", "kWh", False),
    "loss": (r"loss", "percent loss", "%", True),
    "pf": (r"power factor", "power factor at system peak", "%", True),
    "lf": (r"load factor", "average monthly load factor", "%", True),
    "cust": (r"customers", "number of customers (customer accounts)", "accounts", False),
}
# question wording -> metric key
WORDS = {
    "kva": r"\bkva\b|peak (power|demand|record|value|growth)",
    "sold": r"\bsold\b|\bsales\b|energy sold",
    "purch": r"purchase",
    "loss": r"\bloss",
    "pf": r"power factor",
    "lf": r"load.factor",
    "cust": r"customer|accounts?\b",
}
# dictionary entry title regex per metric
DICT_TITLE = {"kva": r"^maximum kva", "kva_g": r"^percent growth$", "sold": r"sold", "purch": r"purchased",
              "loss": r"loss", "pf": r"power factor", "lf": r"load factor", "cust": r"customers"}


@dataclass(frozen=True)
class Row:
    label: str
    row: int
    vals: dict  # column letter -> stored value (None = blank cell)


@dataclass(frozen=True)
class Elec:
    sheet: str
    dims: str
    max_row: int
    header: dict      # column letter -> header text
    cols: dict        # metric key -> column letter; growth columns as '<key>_g'
    rows: tuple       # populated period rows, in sheet order
    formulas: dict    # cell -> formula text
    tail: tuple = ()  # cells holding a value below the last populated period row

    def cell(self, r: Row, key: str) -> str:
        return f"{self.cols[key]}{r.row}"

    def v(self, r: Row, key: str):
        return r.vals.get(self.cols.get(key))

    def by_label(self, label: str) -> Row:
        return next(r for r in self.rows if r.label == label)

    def prev(self, r: Row):
        i = self.rows.index(r)
        return self.rows[i - 1] if i else None


@lru_cache(maxsize=None)
def load_elec(path) -> Elec:
    ws = openpyxl.load_workbook(path, data_only=True).worksheets[0]
    wf = openpyxl.load_workbook(path).worksheets[0]
    header = {c.column_letter: str(c.value).strip() for c in ws[1] if c.value is not None}
    cols, letters = {}, list(header)
    for key, (pat, *_rest) in METRICS.items():
        for i, L in enumerate(letters):
            if key not in cols and re.search(pat, header[L].lower()):
                cols[key] = L
                if i + 1 < len(letters) and "growth" in header[letters[i + 1]].lower():
                    cols[key + "_g"] = letters[i + 1]
    rows = []
    for cells in ws.iter_rows(min_row=2, max_col=max(openpyxl.utils.column_index_from_string(L) for L in letters)):
        lab = cells[0].value
        vals = {c.column_letter: c.value for c in cells[1:] if c.column_letter in header}
        if lab is not None and str(lab).strip() and any(v is not None for v in vals.values()):
            rows.append(Row(str(lab).strip(), cells[0].row, vals))
    formulas = {c.coordinate: c.value for row in wf.iter_rows() for c in row
                if isinstance(c.value, str) and c.value.startswith("=")}
    tail = tuple(c.coordinate for row in ws.iter_rows(min_row=rows[-1].row + 1) for c in row if c.value is not None)
    return Elec(ws.title, ws.dimensions, ws.max_row, header, cols, tuple(rows), formulas, tail)


@lru_cache(maxsize=None)
def load_fbe(path):
    """(sheet, header {letter: text}, [(label, row, value, number_format)])"""
    ws = openpyxl.load_workbook(path, data_only=True).worksheets[0]
    header = {c.column_letter: str(c.value).strip() for c in ws[1] if c.value is not None}
    rows = [(str(a.value).strip(), a.row, b.value, b.number_format) for a, b, *_ in ws.iter_rows(min_row=2)
            if a.value is not None and isinstance(b.value, (int, float))]
    return ws.title, header, rows


@lru_cache(maxsize=None)
def load_dict(path) -> tuple:
    """Data dictionary entries [(title, description)] (page 1 table, split on the 'numeric' format column)."""
    text = re.sub(r"\s+", " ", " ".join(p.extract_text() for p in pypdf.PdfReader(path).pages))
    parts = re.split(r"\s+numeric\s+", text)
    out, title = [], re.sub(r"^Data title Data format\s*", "", parts[0]).strip()
    for p in parts[1:]:
        ends = list(re.finditer(r"(?:\.|percent\))\s+(?=[A-Z])", p))
        cut = ends[-1].end() if ends else len(p)
        out.append((title, p[:cut].strip()))
        title = p[cut:].strip()
    return tuple(out)


def dict_entry(path, key):
    """(title, text) of the dictionary entry for a metric key, or (None, '')."""
    for t, body in load_dict(path):
        if re.search(DICT_TITLE[key], t.lower()):
            return t, body
    return None, ""


@lru_cache(maxsize=None)
def load_cat(path) -> dict:
    return json.loads(open(path, encoding="utf-8").read())


def cat_resource(path, pattern):
    """(index, resource) of the first catalogue resource whose name matches pattern."""
    for i, r in enumerate(load_cat(path)["resources"]):
        if re.search(pattern, r["name"], re.I):
            return i, r
    return None, None


def res_file(res) -> str:
    return res.get("url", "").rsplit("/", 1)[-1]


def _key(label: str):
    a, b = label.split("/")
    return a[-2:], b[-2:]


def find_periods(text: str, labels) -> list:
    """Period labels named in the text, in order; '17/18' and '2017/2018' both resolve to a label of the series."""
    out = []
    for m in re.finditer(r"(?<![\d/])(\d{4}|\d{2})/(\d{4}|\d{2})(?![\d/])", text):
        a, b = m.groups()
        for lab in labels:
            la, lb = lab.split("/")
            if _key(lab) == (a[-2:], b[-2:]) and (len(a) < 4 or len(la) < 4 or la == a):
                if lab not in out:
                    out.append(lab)
                break
    return out


def pct(x) -> float:
    return x * 100.0


def num(v, nd=2):
    """Integers without decimals (exact counts), other values rounded to nd decimals."""
    return f"{int(v):,}" if float(v).is_integer() else fmt(v, nd)


def pval(D, r, key):
    v = D.E.v(r, key)
    return None if v is None else float(v)


def has_(t, p):
    return re.search(p, t) is not None
