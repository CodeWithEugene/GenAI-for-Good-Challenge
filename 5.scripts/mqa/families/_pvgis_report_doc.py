"""Page-level index of a report PDF: sentences tagged with physical page, printed page label and section
heading (from the table of contents), plus the tables found by pdfplumber.

pymupdf is not installed in this venv (pip had no network), so pdfplumber, which is, does the parsing.
"""
import re
from dataclasses import dataclass
from functools import lru_cache

import pdfplumber

from ..core import norm

TOC_LINE = re.compile(r"^((?:\d+(?:\.\d+)*|Annex \d+)\s+)?(\S.*?)\s*\.{4,}\s*\d+$")
NEW_UNIT = re.compile(r"^(—|- |o |\d{1,2} [A-Z])")
STANDALONE = re.compile(r"^((Figure|Table) \d+\.? [A-Z]|Source:|Note:)")
SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(“\"—])|(?<=\d%\.)(?=[A-Z])")


@dataclass(frozen=True)
class Sent:
    page: int      # physical PDF page, 1-based
    printed: str   # printed page label ('' when the page has none)
    section: str   # heading in force, e.g. '3.1 Internet Access'
    text: str


@dataclass(frozen=True)
class Table:
    page: int
    printed: str
    caption: str   # 'Table 1 Counts of emails ...'
    rows: tuple    # tuple of tuples of cell strings, header first


@dataclass(frozen=True)
class Doc:
    sents: tuple
    tables: tuple
    pages: tuple   # (physical, printed, full text)


def _ocr(page):
    # shortcut: OCR only when a page has no text layer and pytesseract is importable; none such in this report
    try:
        import pytesseract
        return pytesseract.image_to_string(page.to_image(resolution=200).original)
    except ImportError:
        return ""


@lru_cache(maxsize=None)
def load(path) -> Doc:
    with pdfplumber.open(str(path)) as pdf:
        raw = [(p, p.extract_text() or "") for p in pdf.pages]
        headings = {}
        for _, txt in raw:
            for line in txt.splitlines():
                m = TOC_LINE.match(line.strip())
                if m and not re.match(r"(Figure|Table) \d", m.group(2)):
                    head = f"{(m.group(1) or '').strip()} {m.group(2)}".strip()
                    headings[re.sub(r"\s+", " ", head).lower()] = head
        sents, tables, pages, section = [], [], [], "front matter"
        for i, (page, txt) in enumerate(raw, start=1):
            if not txt.strip():
                txt = _ocr(page)
            lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
            printed = lines.pop() if lines and re.fullmatch(r"\d{1,3}", lines[-1]) else ""
            pages.append((i, printed, "\n".join(lines)))
            found = page.find_tables()
            body = lines
            if found:
                boxes = [t.bbox for t in found]
                outside = page.filter(lambda o: not any(
                    b[0] <= (o.get("x0", 0) + o.get("x1", 0)) / 2 <= b[2] and b[1] <= (o.get("top", 0) + o.get("bottom", 0)) / 2 <= b[3]
                    for b in boxes))
                body = [ln.strip() for ln in (outside.extract_text() or "").splitlines() if ln.strip()]
                if body and body[-1] == printed:
                    body.pop()
                for t in found:
                    rows = tuple(tuple((c or "").strip() for c in r) for r in t.extract())
                    cap = next((ln for ln in lines if re.match(r"Table \d+ ", ln)), "")
                    tables.append(Table(i, printed, cap, rows))
            units, cur = [], []
            for ln in body:
                key = re.sub(r"\s+", " ", ln).lower()
                if key in headings and not TOC_LINE.match(ln):
                    if cur:
                        units.append((section, " ".join(cur)))
                    cur, section = [], headings[key]
                    continue
                if TOC_LINE.match(ln):
                    continue
                if (NEW_UNIT.match(ln) or STANDALONE.match(ln)) and cur:
                    units.append((section, " ".join(cur)))
                    cur = []
                cur.append(ln)
                if STANDALONE.match(ln):
                    units.append((section, ln))
                    cur = []
            if cur:
                units.append((section, " ".join(cur)))
            for sec, unit in units:
                for s in SPLIT.split(unit):
                    s = re.sub(r"\s+", " ", s).strip()
                    if sents and s[:1].islower() and not re.search(r"[.:!?]$", sents[-1].text):
                        prev = sents.pop()  # sentence broken across a page or column break
                        s, sec_, pg, pr = f"{prev.text} {s}", prev.section, prev.page, prev.printed
                        sents.append(Sent(pg, pr, sec_, s))
                    elif len(s) > 3:
                        sents.append(Sent(i, printed, sec, s))
    return Doc(tuple(sents), tuple(tables), tuple(pages))


def find_all(doc: Doc, *patterns, section: str = "") -> list:
    """Sentences matching every regex (on normalised text), optionally inside sections matching `section`."""
    return [s for s in doc.sents if all(re.search(p, norm(s.text)) for p in patterns)
            and (not section or re.search(section, norm(s.section)))]


def find(doc: Doc, *patterns, section: str = ""):
    hits = find_all(doc, *patterns, section=section)
    return hits[0] if hits else None


def table(doc: Doc, header_pattern: str):
    """First table whose header row or caption matches the regex."""
    for t in doc.tables:
        if re.search(header_pattern, norm(" ".join(t.rows[0]) + " " + t.caption)):
            return t
    return None


STOP = set("""a an and are as at be by can could did do does for from had has have how i if in is it its
of on or our report say says so than that the their them then there these this to us was we were what when
which while who will with would you your me my any not only does there here please about into""".split())


def terms(text: str) -> set:
    return {w for w in re.findall(r"[a-z0-9][a-z0-9.\-]*[a-z0-9]|[a-z0-9]", norm(text)) if w not in STOP and len(w) > 1}


def rank(doc: Doc, query: str, k: int = 6) -> list:
    """Sentences ranked by shared question terms, rarer terms weighted higher (a tiny idf retriever)."""
    q = terms(query)
    df = {}
    for s in doc.sents:
        for w in terms(s.text) & q:
            df[w] = df.get(w, 0) + 1
    scored = []
    for s in doc.sents:
        hit = terms(s.text) & q
        if hit and s.section not in ("Contents", "front matter") and not s.section.startswith("Annex"):
            scored.append((sum(1 / df[w] for w in hit), s))
    scored.sort(key=lambda x: -x[0])
    return [s for _, s in scored[:k]]


def loc(s) -> str:
    """Evidence locator for a sentence or table: physical page, printed label, section."""
    pr = f" (printed p. {s.printed})" if s.printed else ""
    if isinstance(s, Table):
        return f"PDF page {s.page}{pr}, " + " ".join(s.caption.split(" ")[:2])
    words = s.text.split()
    start = " ".join(words[:7]) + (" ..." if len(words) > 7 else "")
    return f"PDF page {s.page}{pr}, section {s.section}, sentence '{start}'"
