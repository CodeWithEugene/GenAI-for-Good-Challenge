"""Document index for the transit_reports family: PDF pages (pypdf), HTML sections (bs4), sentences, tables.

Each paper exists as PDF and HTML of the same article. Prose is read from the HTML (clean text, section
titles and anchors); the physical PDF page of a sentence is found by matching its squashed text. Tables are
images in the HTML, so table rows are parsed from the PDF text layer.
"""
from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter
from functools import lru_cache

import pypdf
from bs4 import BeautifulSoup

PAPERS = {  # key -> (pdf, html, wording that identifies the paper in a question context)
    "kenya": ("kenya.pdf", "kenya.html", r"macharia|kenya|urban centres|travel time|county|counties"),
    "accra": ("accra.pdf", "accra.html", r"amegah|accra|green space|ndvi|household head"),
    "burgos": ("burgos.pdf", "burgos.html", r"elorduy|burgos|bus stop|shelter|checklist|cocemfe"),
}
ABBREV = ("e.g.", "i.e.", "et al.", "vs.", "Fig.", "No.", "approx.")
STOP = set("a an the of in on to for and or is are was were be by with as at from that this these those it its "
           "what which who how many much does did do can could should would we our i my me you your there their "
           "than then into same paper supplied please give each both not no yes".split())


def squash(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKC", s).lower())


def words(s: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+(?:[.-][a-z0-9]+)*", s.lower()) if w not in STOP]


@lru_cache(maxsize=None)
def _vocab(html_paths: tuple) -> frozenset:
    out = set()
    for p in html_paths:
        out |= set(re.findall(r"[a-z]+", BeautifulSoup(open(p, encoding="utf-8").read(), "lxml").get_text(" ").lower()))
    return frozenset(out)


def fix_spaces(line: str, vocab) -> str:
    """Rejoin words the PDF text layer split by kerning ('Mander a' -> 'Mandera') using the HTML vocabulary."""
    toks = line.split(" ")
    out = [toks[0]] if toks else []
    for t in toks[1:]:
        prev = out[-1]
        a = re.search(r"[A-Za-z]+$", prev)
        b = re.match(r"[A-Za-z]+", t)
        if a and b:
            x, y = a.group().lower(), b.group().lower()
            lone = t == b.group() and len(t) == 1 and t.islower() and t != "a" and len(x) >= 3  # 'Wee k'
            if lone or (x + y) in vocab and (x not in vocab or y not in vocab or len(x) == 1 or len(y) == 1):
                out[-1] = prev + t
                continue
        out.append(t)
    return " ".join(out)


@lru_cache(maxsize=None)
def pdf_pages(path: str, html_paths: tuple) -> tuple:
    vocab = _vocab(html_paths)
    pages = []
    for pg in pypdf.PdfReader(path).pages:
        txt = unicodedata.normalize("NFKC", pg.extract_text() or "")
        pages.append("\n".join(fix_spaces(ln.strip(), vocab) for ln in txt.splitlines()))
    return tuple(pages)


def _sentences(text: str) -> list[str]:
    for a in ABBREV:
        text = text.replace(a, a.replace(".", "\0"))
    parts = re.split(r"(?<=[.?!])\s+(?=[A-Z0-9“\"(‘])", text)
    return [p.replace("\0", ".").strip() for p in parts if p.strip()]


@lru_cache(maxsize=None)
def html_sentences(path: str) -> tuple:
    """((sentence, section title, anchor id), ...) for the article body, abstract and figure/table captions."""
    soup = BeautifulSoup(open(path, encoding="utf-8").read(), "lxml")
    body = soup.find(id="artText") or soup
    out = []
    for p in body.find_all(["p", "li", "div"]):
        if p.name == "div" and "figcaption" not in (p.get("class") or []) and not (
                p.get("class") and "figure" in p.get("class")):
            continue
        if p.name in ("p", "li") and (p.find_parent("div", class_="figure") or p.find("p")):
            continue
        txt = re.sub(r"\s+", " ", p.get_text(" ", strip=True)).replace(" .", ".").replace(" ,", ",")
        txt = re.sub(r"([\[(]) ", r"\1", re.sub(r" ([\])])", r"\1", txt))
        txt = re.sub(r"^Download: PNG larger image TIFF original image ", "", txt)
        txt = re.sub(r"\s*https://doi\.org/\S+$", "", txt)
        if len(txt) < 25 or txt.startswith("https://doi.org"):
            continue
        a = p.find_previous("a", id=re.compile(r"^sec\d+"))
        sec, anc = (a.get("title"), a.get("id")) if a else ("Abstract", "abstract")
        if p.find_parent(class_="abstract") or (anc == "abstract"):
            sec, anc = "Abstract", "abstract"
        if p.name == "div":
            m = re.match(r"((?:Fig|Table) \d+)\.", txt)
            sec, anc = (m.group(1) if m else "Figure", p.get("data-doi", anc))
        for s in _sentences(txt):
            if (s, sec, anc) not in out:
                out.append((s, sec, anc))
    return tuple(out)


class Doc:
    """One paper: PDF pages + HTML sentences. Built from the question's Sources."""

    def __init__(self, key: str, S):
        self.key = key
        self.pdf, self.html = PAPERS[key][:2]
        htmls = tuple(str(S.path(PAPERS[k][1])) for k in PAPERS if S.has(PAPERS[k][1]))
        self.pages = pdf_pages(str(S.path(self.pdf)), htmls) if S.has(self.pdf) else ()
        self.sents = html_sentences(str(S.path(self.html))) if S.has(self.html) else ()
        self.sid_pdf = S.sid(self.pdf) if S.has(self.pdf) else None
        self.sid_html = S.sid(self.html) if S.has(self.html) else None
        self._sq = [squash(p) for p in self.pages]

    # ---- locating text -------------------------------------------------------------------------
    def page_of(self, text: str):
        q = squash(text)
        if not q:
            return None
        L = min(40, len(q))
        wins = [q[st:st + L] for st in (0, max(0, len(q) // 2 - L // 2), max(0, len(q) - L))]
        best = max(range(len(self._sq)), key=lambda i: (sum(w in self._sq[i] for w in wins), -i), default=None)
        if best is None or not any(w in self._sq[best] for w in wins):
            return None
        return best + 1

    def find(self, pattern: str, section: str | None = None):
        """First HTML sentence matching the regex (case-insensitive): (sentence, section, anchor, page) or None."""
        for s, sec, anc in self.sents:
            if section and not re.search(section, sec, re.I):
                continue
            if re.search(pattern, s, re.I):
                return s, sec, anc, self.page_of(s)
        return None

    def findall(self, pattern: str):
        return [(s, sec, anc, self.page_of(s)) for s, sec, anc in self.sents if re.search(pattern, s, re.I)]

    def search(self, question: str, k: int = 4, exclude=()):
        """Rank sentences by BM25-like overlap with the question terms."""
        qw = set(words(question))
        if not qw:
            return []
        docs = [(s, set(words(s))) for s, _, _ in self.sents]
        df = Counter(w for _, ws in docs for w in ws)
        n = len(docs)
        scored = []
        for i, (s, ws) in enumerate(docs):
            sc = sum(math.log(1 + n / df[w]) for w in qw & ws)
            if sc > 0 and s not in exclude:
                scored.append((sc / (1 + 0.15 * math.log(1 + len(ws))), i))
        scored.sort(reverse=True)
        return [(self.sents[i][0], self.sents[i][1], self.sents[i][2], self.page_of(self.sents[i][0]))
                for _, i in scored[:k]]

    # ---- citing --------------------------------------------------------------------------------
    def cite(self, R, hit, claim: str, merge: bool = False) -> str:
        """Evidence tag for a sentence; R.ev keeps the first claim per locator, merge=True appends this claim to it."""
        s, sec, anc, page = hit
        if self.sid_pdf and page:
            tag = R.ev(self.sid_pdf, f"page {page}, section '{sec}'", claim)
        else:
            tag = R.ev(self.sid_html, f"section '{sec}' (#{anc})", claim)
        if merge:
            for i, (t, sid, loc, old) in enumerate(R.evidence):
                if t == tag and claim not in old:
                    R.evidence[i] = (t, sid, loc, f"{old}; {claim}")
        return tag

    def quote(self, R, pattern: str, claim: str, prefix: str = "", section: str | None = None) -> bool:
        """Add the first sentence matching pattern as a quoted fact with its page/section evidence."""
        hit = self.find(pattern, section)
        if not hit:
            return False
        R.fact(f"{prefix}\"{hit[0]}\" (p. {hit[3]}, {hit[1]}) [{self.cite(R, hit, claim)}]")
        return True

    def published(self):
        for p in self.pages[:1]:
            m = re.search(r"Published:\s*([A-Z][a-z]+ \d{1,2}, \d{4})", p)
            if m:
                return m.group(1)
        return None

    # ---- tables --------------------------------------------------------------------------------
    def table_lines(self, k: int) -> list:
        """[(page, line)] of Table k from its title line to its DOI line, following '(Continued)' pages."""
        out, on = [], False
        for i, page in enumerate(self.pages):
            for ln in page.splitlines():
                if re.match(rf"Table\s*{k}\.", ln):
                    if not re.search(r"continu", ln, re.I):
                        out = []  # a body line that merely starts with 'Table k.' is replaced by the real title
                    on = True
                if on:
                    out.append((i + 1, ln))
                    flat = ln.replace(" ", "")
                    if "doi.org" in flat and re.search(rf"\.t0*{k}$", flat):
                        return out
            on = False  # a continued table restarts at its own 'Table k. (Continued)' title line
        return out

    def table_page(self, k: int):
        lines = self.table_lines(k)
        return lines[0][0] if lines else None
