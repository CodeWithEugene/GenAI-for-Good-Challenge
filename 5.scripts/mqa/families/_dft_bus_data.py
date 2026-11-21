"""dft_bus readers: ODS cells (displayed text + stored value), per-sheet table index, Notes, shorthand, quality report.

Every DfT data sheet has: row 1 title, a shorthand line ("[z] = not applicable, ..."), optional unit/caution
lines, one header row (first row with 3+ filled cells), then data rows until a blank row.
"""
from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass, field
from functools import lru_cache

from bs4 import BeautifulSoup
from odf import teletype
from odf.namespaces import OFFICENS, TABLENS
from odf.opendocument import load
from odf.table import Table, TableRow

from ..core import col_letter, norm

MARKER = re.compile(r"^\[([a-z])\]$")
NOTE_REF = re.compile(r"\[notes? ?([\d ,and]+)\]", re.I)
SKIP_SHEETS = {"cover_sheet", "notes", "table_of_contents", "contents"}
STOP = set("the a an of on in and or by for to from at as is are be was were it its this that with which what "
           "how do does did can we our us you your please could would should use using than into per vs year "
           "years ending march annual local bus services service great britain table figure figures only operator operators "
           "used use number including".split())


def num(text: str):
    """Displayed text -> float ('1,821' -> 1821.0, '-3.5%' -> -3.5); None for markers or words."""
    t = text.strip().replace(",", "").replace("£", "").rstrip("%").strip()
    try:
        return float(t)
    except ValueError:
        return None


def strip_notes(label: str) -> str:
    return re.sub(r"\s*\[(notes?|[a-z])[^\]]*\]", "", label, flags=re.I).strip()


def note_refs(text: str) -> list[int]:
    out = []
    for m in NOTE_REF.finditer(text):
        out += [int(n) for n in re.findall(r"\d+", m.group(1))]
    return out


def tokens(text: str) -> list[str]:
    t = re.sub(r"\bbuses\b|\bfleet\b", " vehicles ", norm(text)).replace("km", " kilometre ")
    out = []
    for w in re.findall(r"[a-z]+", t):
        if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
            w = w[:-1]
        if w not in STOP and len(w) > 1:
            out.append(w)
    return out


@lru_cache(maxsize=None)
def sheets(path: str) -> dict:
    """{sheet: {(row1, col0): (displayed_text, stored_value_or_None)}}; empty cells omitted."""
    out = {}
    for tb in load(path).spreadsheet.getElementsByType(Table):
        cells, r = {}, 0
        for row in tb.getElementsByType(TableRow):
            r += 1
            c = 0
            for cell in row.childNodes:
                if cell.qname[1] not in ("table-cell", "covered-table-cell"):
                    continue
                rep = int(cell.attributes.get((TABLENS, "number-columns-repeated"), 1))
                txt = teletype.extractText(cell).strip()
                if txt:
                    v = cell.attributes.get((OFFICENS, "value"))
                    for k in range(min(rep, 200)):
                        cells[(r, c + k)] = (txt, float(v) if v is not None else None)
                c += rep
            r += int(row.attributes.get((TABLENS, "number-rows-repeated"), 1)) - 1
        out[tb.getAttribute("name")] = cells
    return out


@dataclass
class Tbl:
    file: str          # original filename
    sheet: str
    title: str
    pre: list          # [(row, text)] lines between title and header (shorthand, units, cautions)
    hrow: int
    cols: dict         # col -> header label
    key_cols: list     # leading label columns
    year_col: int | None
    note_col: int | None
    rows: list         # data row numbers
    cells: dict = field(repr=False, default_factory=dict)

    def text(self, r, c):
        return self.cells.get((r, c), ("", None))[0]

    @property
    def unit(self) -> str:
        """Unit / scope lines above the header (boilerplate and cautions dropped)."""
        return "; ".join(t for _, t in self.pre if not re.search(
            r"shorthand|worksheet contains|^table |department for transport|official statistics|caution", t, re.I))

    @property
    def cautions(self) -> list:
        return [(r, t) for r, t in self.pre if re.search(r"caution", t, re.I)]

    @property
    def shorthand(self) -> dict:
        for row, t in self.pre:
            if "shorthand" in t.lower():
                return {m.group(1): (m.group(2).strip(" ."), row)
                        for m in re.finditer(r"(\[[a-z]\])\s*=\s*([^,\[]+)", t)}
        return {}

    def label(self, c) -> str:
        return strip_notes(self.cols.get(c, ""))

    def value_cols(self):
        return [c for c in sorted(self.cols) if c not in self.key_cols and c != self.note_col]

    def period(self) -> str:
        return "year ending March" if self.year_col is not None and "march" in self.cols[self.year_col].lower() else "year"


@lru_cache(maxsize=None)
def tables(path: str, fname: str) -> tuple:
    out = []
    for name, cells in sheets(path).items():
        if name.lower() in SKIP_SHEETS or not cells:
            continue
        nrows = max(r for r, _ in cells)
        filled = Counter(r for r, _ in cells)
        hrow = next((r for r in range(1, nrows + 1) if filled[r] >= 3), None)
        if hrow is None:
            continue
        cols = {c: t for (r, c), (t, _) in cells.items() if r == hrow}
        rows = []
        for r in range(hrow + 1, nrows + 1):
            if not filled[r]:
                break
            rows.append(r)
        note_col = next((c for c, t in cols.items() if strip_notes(t).lower() in ("notes", "revised")), None)
        key_cols = []
        for c in sorted(cols):
            if c == note_col or re.match(r"(19|20)\d\d\b", cols[c]):
                break
            vals = [cells[(r, c)][0] for r in rows if (r, c) in cells]
            numeric = sum(1 for v in vals if num(v) is not None or MARKER.match(v))
            year_like = sum(1 for v in vals if re.match(r"(19|20)\d\d$", v))
            if c == 0 or year_like > len(vals) / 2 or numeric < len(vals) / 2:
                key_cols.append(c)
            else:
                break
        year_col = 0 if re.match(r"year(?! of)", cols.get(0, ""), re.I) else None
        pre = [(r, cells[(r, 0)][0]) for r in range(2, hrow) if (r, 0) in cells]
        out.append(Tbl(fname, name, cells.get((1, 0), ("", None))[0], pre, hrow, cols, key_cols, year_col,
                       note_col, rows, cells))
    return tuple(out)


@lru_cache(maxsize=None)
def notes(path: str) -> dict:
    """{note number: (row, text)} from the Notes sheet."""
    cells = sheets(path).get("Notes", {})
    out = {}
    for (r, c), (t, _) in cells.items():
        if c == 0 and re.fullmatch(r"\d+", t) and (r, 1) in cells:
            out[int(t)] = (r, cells[(r, 1)][0])
    return out


def addr(r: int, c: int) -> str:
    return f"{col_letter(c)}{r}"


@lru_cache(maxsize=None)
def quality_paras(path: str) -> tuple:
    """[(section heading, paragraph index within section, text)] from the quality-report HTML."""
    soup = BeautifulSoup(open(path, encoding="utf-8", errors="replace").read(), "lxml")
    root = soup.find("main") or soup
    out, head, k = [], "", 0
    for el in root.find_all(["h2", "h3", "p", "li"]):
        txt = el.get_text(" ", strip=True)
        if el.name in ("h2", "h3"):
            head, k = txt, 0
        elif len(txt) > 40:
            k += 1
            out.append((head, k, txt))
    return tuple(out)


def idf(docs: list[set]) -> dict:
    n = len(docs)
    df = Counter(t for d in docs for t in d)
    return {t: math.log((n + 1) / (v + 0.5)) for t, v in df.items()}
