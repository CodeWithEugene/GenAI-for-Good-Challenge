"""Readers for the GRDF open-data family: monthly climate-correction table, annual regional/NAF table,
their DatasetMetadata.json files, and the largely image-based definitions PDF (OCR, English model).

Two different files are both called records.csv / records.json / DatasetMetadata.json, so every
source is addressed by Source_ID and classified by its content (column names, dataset_id).
"""
from __future__ import annotations

import csv
import html
import json
import re
import unicodedata
from functools import lru_cache

from ..core import manifest

CLIMATE_KEY, ANNUAL_KEY = "consommation_brute_grdf", "nombre_points_de_livraison"


def plain(s: str) -> str:
    """Lowercase without accents, for matching French labels against English question text."""
    return unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()


@lru_cache(maxsize=None)
def csv_rows(path: str) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


@lru_cache(maxsize=None)
def json_obj(path: str):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def classify(path: str, name: str) -> str | None:
    """'climate' or 'annual' from the file's own content; None for other files."""
    if name.endswith(".csv"):
        with open(path, encoding="utf-8-sig") as f:
            head = f.readline()
    elif name == "DatasetMetadata.json":
        head = " ".join(fl["name"] for fl in json_obj(path).get("fields", []))
    elif name.endswith(".json"):
        obj = json_obj(path)
        head = " ".join(obj[0]) if isinstance(obj, list) and obj else ""
    else:
        return None
    return "climate" if CLIMATE_KEY in head else "annual" if ANNUAL_KEY in head else None


def roles(source_ids) -> dict:
    """{('climate'|'annual', 'csv'|'json'|'meta'): Source_ID} plus ('pdf',), ('guide',)."""
    from ..core import DATA
    out = {}
    for sid in source_ids:
        m = manifest()[sid]
        name, path = m["Original_File"], str(DATA / m["File"])
        if name.lower().endswith(".pdf"):
            out[("pdf",)] = sid
        elif name == "SourceGuide.txt":
            out[("guide",)] = sid
        elif (kind := classify(path, name)):
            fmt = "meta" if name == "DatasetMetadata.json" else name.rsplit(".", 1)[-1].lower()
            out[(kind, fmt)] = sid
    return out


def num(v):
    if v in (None, ""):
        return None
    try:
        return float(v)
    except ValueError:
        return None


@lru_cache(maxsize=None)
def months(path: str) -> dict:
    """{(year, month): row dict with numeric fields parsed} from the climate CSV."""
    out = {}
    for r in csv_rows(path):
        d = {k: (num(v) if k not in ("mois_annee", "version", "date_d_integration") else v) for k, v in r.items()}
        out[(int(r["annee"]), int(r["mois"]))] = d
    return out


def meta_text(path: str) -> dict:
    """Title, publisher, modified date and the plain-text description sentences of a DatasetMetadata.json."""
    m = json_obj(path)["metas"]["default"]
    desc = re.sub(r"</p>|<br\s*/?>", "\n", m.get("description") or "")
    desc = html.unescape(re.sub(r"<[^>]+>", "", desc))
    sents = [s.strip() for s in re.split(r"\n+|(?<=\.)\s+", desc) if s.strip()]
    return {"title": m.get("title"), "publisher": m.get("publisher"), "modified": m.get("modified"),
            "dataset_id": json_obj(path).get("dataset_id"), "sentences": sents,
            "fields": {f["name"]: f for f in json_obj(path).get("fields", [])}}


@lru_cache(maxsize=None)
def ocr_page(path: str, page: int) -> str:
    """OCR text of one 1-based PDF page (the PDF is image-based; text extraction returns almost nothing)."""
    import pypdfium2 as pdfium
    import pytesseract
    doc = pdfium.PdfDocument(path)
    img = doc[page - 1].render(scale=3).to_pil()
    txt = pytesseract.image_to_string(img, lang="eng")
    # tesseract (English model) reads the profile codes P011..P019 as P0111 / PO19
    return re.sub(r"\bP[O0]([0-9O])([0-9O])\d?\b", lambda m: "P0" + (m.group(1) + m.group(2)).replace("O", "0"), txt)


def paragraphs(txt: str) -> list[str]:
    return [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", txt) if p.strip()]


def find_par(path: str, pages, pattern: str):
    """(page, paragraph) of the first OCR paragraph matching pattern (on accent-free lowercase text)."""
    for p in pages:
        for par in paragraphs(ocr_page(path, p)):
            if re.search(pattern, plain(par)):
                return p, par
    return None


REGION_ALIASES = {"brittany": "bretagne", "normandy": "normandie", "burgundy": "bourgogne", "corsica": "corse"}
SECTORS = (("Résidentiel", r"residential|residentiel|household|domestic"), ("Tertiaire", r"tertiary|tertiaire|commercial|services"),
           ("Industrie", r"industr"), ("Agriculture", r"agricult"), ("Non Affecté", r"unassigned|non affect"))


def regions_in(text: str, labels) -> list[str]:
    """Region labels named in text, in order of mention (accent/case/hyphen-insensitive)."""
    t = plain(text)
    for en, fr in REGION_ALIASES.items():
        t = t.replace(en, fr)
    t = re.sub(r"[-'’]", " ", t)
    hits = []
    for lab in labels:
        key = re.sub(r"[-'’]", " ", plain(lab))
        if (i := t.find(key)) >= 0:
            hits.append((i, lab))
    return [lab for _, lab in sorted(hits)]


def annual_totals(path: str, region: str, year: int, sector: str) -> dict:
    """Sum of consumption (MWh) and delivery points over the rows of one region/year/sector."""
    rows = [r for r in csv_rows(path) if r["libelle_region_administrative"] == region
            and r["annee_consommation"] == str(year) and r["libelle_grand_secteur_activite"] == sector]
    return {"rows": rows, "mwh": sum(num(r["consommation_annuelle_en_mwh"]) or 0 for r in rows),
            "points": sum(num(r["nombre_points_de_livraison"]) or 0 for r in rows),
            "iris": sum(num(r["nombre_iris_secretises"]) or 0 for r in rows)}
