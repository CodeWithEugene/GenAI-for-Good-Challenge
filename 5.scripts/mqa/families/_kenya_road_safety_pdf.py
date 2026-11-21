"""Page index for the Kenya road-safety report excerpt: text layer, printed labels, PageMap, cached OCR.

The text layer is read with pypdfium2 (installed; pymupdf was not available in the venv). Figure labels
that exist only as raster pixels are OCR'd with tesseract once per file and cached under
outputs/cache/ keyed by the PDF's SHA256.
"""
import hashlib
import json
import re
import shutil
from functools import lru_cache

import pypdfium2 as pdfium

from ..core import REPO

CACHE = REPO / "outputs" / "cache"
OCR_DPI = 400
TESSERACT = shutil.which("tesseract") or "/opt/homebrew/bin/tesseract"  # notebook: on PATH; Mac: Homebrew
LABEL = re.compile(r"^(\d{1,3}|[IVXLC]{1,6})$")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _clean(s):
    return s.replace("\r", "").replace("￾", "-").replace("­", "-")


@lru_cache(maxsize=2)
def pages(path, pagemap_path=None):
    """[{n, original, label, text, lines, images}] with n = 1-based excerpt page."""
    pm = {}
    if pagemap_path:
        for p in json.loads(open(pagemap_path, encoding="utf-8").read())["pages"]:
            pm[p["excerpt_physical_page"]] = p["original_physical_page"]
    doc = pdfium.PdfDocument(str(path))
    out = []
    for i in range(len(doc)):
        pg = doc[i]
        h = pg.get_size()[1]
        lines = [ln.strip() for ln in _clean(pg.get_textpage().get_text_range()).split("\n")]
        labels = [ln for ln in lines if LABEL.match(ln)]
        body = [ln for ln in lines if ln and not LABEL.match(ln)]
        imgs = []
        for o in pg.get_objects():
            if o.type == pdfium.raw.FPDF_PAGEOBJ_IMAGE:
                x0, y0, x1, y1 = o.get_bounds()
                imgs.append((x0, h - y1, x1, h - y0))  # top-down PDF points
        out.append({"n": i + 1, "original": pm.get(i + 1), "label": labels[0] if len(labels) == 1 else None,
                    "lines": body, "text": _join(body), "images": imgs, "height": h})
    return tuple(out)


def _join(lines):
    """Join wrapped lines; a trailing hyphen inside a word is kept (report uses real hyphens)."""
    return re.sub(r"\s+", " ", " ".join(lines)).strip()


@lru_cache(maxsize=2)
def flow(path, pagemap_path=None):
    """(full text, [(start offset, page n)]): pages concatenated with printed labels removed."""
    parts, offs, pos = [], [], 0
    for p in pages(path, pagemap_path):
        offs.append((pos, p["n"]))
        parts.append(p["text"])
        pos += len(p["text"]) + 1
    return " ".join(parts), offs


def page_at(offs, i):
    n = offs[0][1]
    for start, pn in offs:
        if start <= i:
            n = pn
    return n


def search(path, pagemap_path, pattern, flags=re.I | re.S):
    """First regex match over the page flow -> (match, [pages it spans]) or (None, [])."""
    text, offs = flow(path, pagemap_path)
    m = re.search(pattern, text, flags)
    if not m:
        return None, []
    a, b = page_at(offs, m.start()), page_at(offs, m.end() - 1)
    return m, list(range(a, b + 1))


def sentences(path, pagemap_path=None):
    """[(page n, sentence)] for keyword retrieval."""
    out = []
    for p in pages(path, pagemap_path):
        for s in re.split(r"(?<=[.!?”])\s+(?=[A-Z0-9“(])", p["text"]):
            if len(s) > 25:
                out.append((p["n"], s))
    return out


def ocr(path):
    """{page n: [(word, conf, x0, y0, x1, y1 in PDF points, top-down)]}, cached on disk by SHA256."""
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / f"ocr_{sha256(path)}_{OCR_DPI}dpi.json"
    if f.exists():
        return {int(k): [tuple(w) for w in v] for k, v in json.loads(f.read_text()).items()}
    import pytesseract
    pytesseract.pytesseract.tesseract_cmd = TESSERACT
    doc, res, k = pdfium.PdfDocument(str(path)), {}, OCR_DPI / 72
    for i in range(len(doc)):
        img = doc[i].render(scale=k).to_pil()
        d = pytesseract.image_to_data(img, config="--psm 11", output_type=pytesseract.Output.DICT)
        res[i + 1] = [(w, float(c), d["left"][j] / k, d["top"][j] / k, (d["left"][j] + d["width"][j]) / k,
                       (d["top"][j] + d["height"][j]) / k)
                      for j, (w, c) in enumerate(zip(d["text"], d["conf"])) if w.strip()]
    f.write_text(json.dumps(res))
    return res


def figure_words(path, pagemap_path, n):
    """OCR words on page n that lie inside an image object and are absent from the text layer."""
    p = pages(path, pagemap_path)[n - 1]
    layer = set(re.findall(r"\w+", p["text"].lower()))
    out = []
    for w, c, x0, y0, x1, y1 in ocr(path).get(n, []):
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        inside = any(a <= cx <= b and t <= cy <= u for a, t, b, u in p["images"])
        toks = re.findall(r"\w+", w.lower())
        if inside and c >= 0 and not (toks and all(t in layer for t in toks)):
            out.append((w, c, x0, y0, x1, y1))
    return out


@lru_cache(maxsize=2)
def render(path, n, dpi=150):
    return pdfium.PdfDocument(str(path))[n - 1].render(scale=dpi / 72).to_pil().convert("RGB")


def _hue_name(rgb):
    import colorsys
    r, g, b = (v / 255 for v in rgb)
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    if s < 0.2:
        return "grey"
    h *= 360
    for limit, name in ((15, "red"), (40, "orange"), (68, "yellow"), (165, "green"), (255, "blue"), (300, "purple")):
        if h < limit:
            return name
    return "red"


def legend(path, pagemap_path, n):
    """Raster colour legend on page n: {'title', 'ticks': [(label, y, colour name, rgb)]} or None.

    The legend title is the OCR word stack (>= 3 lines sharing one left edge) inside a figure; the colour bar
    is the saturated strip just below it; tick labels to its right are re-OCR'd from an enlarged crop.
    """
    import pytesseract
    pytesseract.pytesseract.tesseract_cmd = TESSERACT
    p = pages(path, pagemap_path)[n - 1]
    words = [w for w in ocr(path).get(n, []) if any(a <= (w[2] + w[4]) / 2 <= b and t <= (w[3] + w[5]) / 2 <= u
                                                   for a, t, b, u in p["images"]) and w[1] >= 60]
    groups = {}
    for w in words:
        groups.setdefault(round(w[2] / 2), []).append(w)
    stacks = [g for g in groups.values() if len({round(w[3]) for w in g}) >= 3]
    if not stacks:
        return None
    g = max(stacks, key=len)
    gx, ys = min(w[2] for w in g), sorted({w[3] for w in g})
    title_words = [w for w in words if w[2] >= gx - 1 and any(abs(w[3] - y) < 3 for y in ys)]
    line_of = {}
    for w in sorted(title_words, key=lambda w: w[3]):  # cluster words into lines by top edge
        line_of[w] = next((line_of[v] for v in line_of if abs(v[3] - w[3]) < 3), len(set(line_of.values())))
    title_words.sort(key=lambda w: (line_of[w], w[2]))
    title = " ".join(w[0] for w in title_words)
    bottom, right = max(w[5] for w in title_words), max(w[4] for w in title_words)
    k = OCR_DPI / 72
    img = render(path, n, OCR_DPI)
    sat = lambda px: max(px) - min(px) > 40
    x = int((gx + 3) * k)
    y = int(bottom * k)
    while y < img.height and not sat(img.getpixel((x, y))):
        y += 1
    top = y
    gap = int(2 * k)  # tick marks cut thin white lines across the bar
    while y < img.height and any(sat(img.getpixel((x, y + j))) for j in range(gap) if y + j < img.height):
        y += 1
    bar_bottom = y
    if bar_bottom - top < 10:
        return None
    xr = x
    while xr < img.width and sat(img.getpixel((xr, (top + bar_bottom) // 2))):
        xr += 1
    y_crop = max(int(bottom * k) + 2, top - int(4 * k))  # start just under the title so it is not re-read
    crop = img.crop((xr + 2, y_crop, int((right + 8) * k), bar_bottom + int(4 * k))).convert("L")
    d = pytesseract.image_to_data(crop.resize((crop.width * 3, crop.height * 3)), config="--psm 6",
                                  output_type=pytesseract.Output.DICT)
    ticks = []
    for w, c, t, h in zip(d["text"], d["conf"], d["top"], d["height"]):
        if w.strip() and float(c) >= 60:
            cy = y_crop + (t + h / 2) / 3
            cy = min(max(int(cy), top + 2), bar_bottom - 3)
            rgb = img.getpixel(((x + xr) // 2, cy))
            ticks.append((w.strip(), round(cy / k, 1), _hue_name(rgb), rgb))
    ends = (_hue_name(img.getpixel(((x + xr) // 2, top + 3))), _hue_name(img.getpixel(((x + xr) // 2, bar_bottom - 4))))
    return {"title": title, "ticks": ticks, "top_colour": ends[0], "bottom_colour": ends[1]}
