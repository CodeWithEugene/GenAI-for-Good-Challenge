"""Montréal public trees family: file lookup, cached loaders, dictionary/catalogue readers, helpers.

Files (Ville de Montréal, dataset 'arbres'): current.csv (consolidated GDV inventory), history.csv
(DHP measurement history), outremont.csv and north.csv (borough-native exports), coverage.csv
(borough inventory status table), catalogue.json (CKAN package_show) and dictionary.pdf.
All CSV cells are read as strings so identifiers keep leading zeros and blanks stay distinguishable.
"""
from __future__ import annotations

import json
import os
import pickle
import re
import unicodedata
from functools import lru_cache

import pandas as pd

from ..core import DATA, REPO, manifest, norm

NAMES = ("current.csv", "history.csv", "outremont.csv", "north.csv", "coverage.csv", "catalogue.json",
         "dictionary.pdf")
DATA_CSVS = ("current.csv", "history.csv", "outremont.csv", "north.csv")
PUBLISHER = "Ville de Montréal"
CACHE = REPO / "outputs" / "cache" / "montreal_trees"


@lru_cache(maxsize=1)
def family_sids() -> dict:
    """{original filename: Source_ID} for this family's manifest rows (filename + publisher + dataset URL)."""
    out = {}
    for sid, r in manifest().items():
        if r["Original_File"] in NAMES and r["Publisher"] == PUBLISHER and "donnees.montreal.ca" in r["Source_URL"]:
            out.setdefault(r["Original_File"], sid)
    return out


def path_of(sid: str):
    return DATA / manifest()[sid]["File"]


# ---------- CSV loading ----------

def sniff_encoding(sid: str) -> tuple[str, int | None]:
    """('utf-8', None) when the bytes decode as UTF-8, else ('cp1252', offset of first invalid byte)."""
    raw = path_of(sid).read_bytes()
    try:
        raw.decode("utf-8")
        return "utf-8", None
    except UnicodeDecodeError as e:
        return "cp1252", e.start


@lru_cache(maxsize=None)
def encoding_info(sid: str) -> tuple[str, int | None]:
    return sniff_encoding(sid)


@lru_cache(maxsize=None)
def load_csv(sid: str) -> pd.DataFrame:
    """All columns as str, blanks as ''. Pickled under outputs/cache keyed by size and mtime."""
    p = path_of(sid)
    st = os.stat(p)
    pk = CACHE / f"{sid}_{st.st_size}_{int(st.st_mtime)}.pkl"
    if pk.exists():
        try:
            return pd.read_pickle(pk)
        except (OSError, pickle.UnpicklingError, EOFError):
            pass
    enc, _ = encoding_info(sid)
    df = pd.read_csv(p, dtype=str, keep_default_na=False, encoding=enc)
    try:
        CACHE.mkdir(parents=True, exist_ok=True)
        df.to_pickle(pk)
    except OSError:
        pass
    return df


def num(s: pd.Series) -> pd.Series:
    """Numeric parse that accepts a decimal comma ('11,00' -> 11.0); blanks -> NaN."""
    return pd.to_numeric(s.str.strip().str.replace(",", ".", regex=False), errors="coerce")


def blank(s: pd.Series) -> pd.Series:
    return s.str.strip() == ""


def col(df: pd.DataFrame, *patterns: str) -> str | None:
    """First column whose name fully matches one of the regexes (case-insensitive)."""
    for p in patterns:
        for c in df.columns:
            if re.fullmatch(p, c.strip(), re.I):
                return c
    return None


def dhp_col(df):
    return col(df, r"(RAD_)?DHP")


def type_col(df):
    return col(df, r"INV_TYPE", r"Invent", r"RAD_TYPE")


def borough_col(df):
    return col(df, r"ARROND", r"Arrond")


# ---------- dictionary.pdf ----------

@lru_cache(maxsize=None)
def pdf_text(sid: str) -> tuple[str, tuple]:
    """(whitespace-tidied full text, page start offsets). Page header lines 'x de y' are dropped."""
    from pypdf import PdfReader
    parts, starts, pos = [], [], 0
    for page in PdfReader(str(path_of(sid))).pages:
        lines = [ln for ln in (page.extract_text() or "").splitlines() if not re.search(r"\b\d+ de \d+\s*$", ln)]
        t = re.sub(r"[ \t\x00-\x08]+", " ", "\n".join(lines)) + "\n"
        starts.append(pos)
        parts.append(t)
        pos += len(t)
    return "".join(parts), tuple(starts)


def pdf_find(sid: str, pattern: str, span: int = 0) -> tuple[int, str] | None:
    """(1-based page, matched text plus `span` following chars, one line) for a regex in the dictionary."""
    text, starts = pdf_text(sid)
    m = re.search(pattern, text, re.I | re.S)
    if not m:
        return None
    page = sum(1 for s in starts if s <= m.start())
    return page, re.sub(r"\s+", " ", text[m.start():m.end() + span]).strip()


def pdf_field(sid: str, field: str) -> tuple[int, str] | None:
    """Definition of a dictionary field: from 'Field :' to the next 'Name :' line."""
    text, starts = pdf_text(sid)
    m = re.search(rf"(?m)^\s*{field}\s*:(.*?)(?=^\s*[A-Z][\w’é ]{{1,25}}\s*:\s|^\s*(?:Information|Adress)|\Z)", text, re.I | re.S)
    if not m:
        return None
    page = sum(1 for s in starts if s <= m.start())
    return page, re.sub(r"\s+", " ", m.group(1)).strip()


def pdf_boroughs(sid: str) -> list[tuple[str, str, int]]:
    """[(borough name, code, page)] from the dictionary's 'Unité géographique' list 'Name (code)'."""
    text, starts = pdf_text(sid)
    out = []
    for m in re.finditer(r"(?m)^\s*([^\n()]{3,60}?)\s*\((\d{1,2})\)\s*$", text):
        page = sum(1 for s in starts if s <= m.start())
        out.append((m.group(1).strip(), m.group(2), page))
    return out


# ---------- catalogue.json / coverage.csv ----------

@lru_cache(maxsize=None)
def catalogue(sid: str) -> dict:
    with open(path_of(sid), encoding="utf-8") as f:
        return json.load(f)["result"]


def cat_field(sid: str, field: str) -> str | None:
    """Field description from the catalogue 'methodologie' markdown list ('- `DHP` (numérique) : ...')."""
    m = re.search(rf"- `{field}\s*`\s*\(([^)]*)\)\s*:\s*([^\r\n]+)", catalogue(sid).get("methodologie", ""), re.I)
    return f"({m.group(1)}) {m.group(2).strip()}" if m else None


def cat_resource(sid: str, pattern: str) -> tuple[int, dict] | None:
    for i, r in enumerate(catalogue(sid).get("resources", [])):
        if re.search(pattern, r.get("name", "") + " " + r.get("url", ""), re.I):
            return i, r
    return None


@lru_cache(maxsize=None)
def coverage(sid: str) -> pd.DataFrame:
    enc, _ = encoding_info(sid)
    df = pd.read_csv(path_of(sid), dtype=str, keep_default_na=False, encoding=enc)
    df.columns = [c.strip() for c in df.columns]
    return df


def name_key(s: str) -> str:
    """Accent-, case- and punctuation-free borough key: "L'Île-Bizard / Sainte-Geneviève" -> 'lilebizardsaintegenevieve'."""
    s = unicodedata.normalize("NFKD", norm(s))
    return re.sub(r"[^a-z0-9]", "", "".join(ch for ch in s if not unicodedata.combining(ch)))


def boroughs_in(text: str, names) -> list[str]:
    """Borough names (from a source list) that the question text mentions, longest first."""
    t = name_key(text)
    hits = []
    for n in sorted(set(names), key=len, reverse=True):
        k = name_key(n)
        heads = [name_key(p) for p in re.split(r"\s+[-/]\s+", n)]
        if k in t or any(len(h) >= 6 and h in t for h in heads):
            if not any(k in name_key(h) for h in hits):
                hits.append(n)
    return hits


class Ctx:
    """One question's view of the family: listed files, Source_IDs (listed or family guide) and evidence."""

    def __init__(self, q, S, R):
        self.q, self.S, self.R = q, S, R
        self.text = norm(q.question)
        self.fam = family_sids()
        self.flags: set = set()

    def listed(self, name: str) -> bool:
        return self.S.has(name) and self.S.sid(name) in self.fam.values()

    def sid(self, name: str) -> str | None:
        return self.S.sid(name) if self.listed(name) else self.fam.get(name)

    def data_files(self) -> list[str]:
        return [n for n in DATA_CSVS if self.listed(n)]

    def df(self, name: str) -> pd.DataFrame:
        return load_csv(self.sid(name))

    def ev(self, name: str, locator: str, claim: str) -> str:
        return self.R.ev(self.sid(name), locator, claim)

    def has(self, *patterns: str) -> bool:
        return all(re.search(p, self.text) for p in patterns)
