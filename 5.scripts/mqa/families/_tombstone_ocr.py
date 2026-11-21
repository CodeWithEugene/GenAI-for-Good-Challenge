"""OCR and pixel readers for the Tombstone 1886 Sanborn sheets (tombstone-1.jpg, tombstone-2.jpg).

Everything is read from the scanned images at run time with tesseract and pillow; no map content is typed in.
Region boxes below only say WHERE to look (layout); the text, colours and numbers come from OCR and pixels.
- block_texts(): ensemble OCR of one region (crop, rescale, de-slant italic lettering, binarise).
- vote(): majority value of a regex field across the ensemble, with common OCR digit confusions folded.
- region_words(): word boxes inside a region (several rotations), mapped back to sheet pixels.
- building(): the coloured building polygon around a label, its fill-colour shares and digit marks inside.
- street_lines() / block_number(): street labels and the block number of the street cell holding a point.
"""
from __future__ import annotations

import difflib
import re
from collections import Counter
from functools import lru_cache

import numpy as np
import pytesseract
from PIL import Image, ImageOps
from scipy import ndimage

import functools
import json
import os
from pathlib import Path

Image.MAX_IMAGE_PIXELS = None
if os.path.exists("/opt/homebrew/bin/tesseract"):
    pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"
CACHE = Path(__file__).resolve().parents[3] / "outputs" / "cache" / "tombstone"


def _tuplify(x):
    return tuple(_tuplify(v) for v in x) if isinstance(x, list) else x


def disk_cached(fn):
    """lru_cache plus a JSON cache under outputs/cache/tombstone, keyed by function, image file, args and the
    tesseract version (OCR output differs between versions)."""
    @functools.lru_cache(maxsize=64)
    def wrapper(path, *args):
        try:
            ver = str(pytesseract.get_tesseract_version())
        except Exception:  # noqa: BLE001
            ver = "unknown"
        f = CACHE / f"{fn.__name__}_{Path(path).name}_{'_'.join(map(str, args))}_{ver}.json"
        try:
            return _tuplify(json.loads(f.read_text()))
        except (OSError, ValueError):
            pass
        val = fn(path, *args)
        try:
            CACHE.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps(val))
        except OSError:
            pass
        return val
    return wrapper

# Layout regions as fractions of the sheet (x0, y0, x1, y1). Sheet 1 printed blocks, then sheet 2 label areas.
REGIONS = {
    "notes": (0.651, 0.250, 0.848, 0.334),       # sheet 1: population, water facilities, fire department
    "key": (0.013, 0.778, 0.100, 0.900),         # sheet 1: KEY text
    "keysym": (0.0169, 0.7889, 0.0461, 0.8058),  # sheet 1: KEY symbol column (storeys, roof marks)
    "keycol": (0.0194, 0.8481, 0.0969, 0.8699),  # sheet 1: KEY colour lines only
    "index_l": (0.533, 0.388, 0.815, 0.619),     # sheet 1: index, streets + specials A-M
    "index_r": (0.807, 0.388, 0.955, 0.619),     # sheet 1: index, specials O-W
    "index_s": (0.5329, 0.3876, 0.6759, 0.6189),  # sheet 1: index, streets column only
    "title": (0.562, 0.175, 0.955, 0.244),       # sheet 1: scale line and edition date
    "copyright": (0.6975, 0.2340, 0.7935, 0.2376),  # sheet 1: copyright line under the date
    "stamp": (0.784, 0.037, 0.955, 0.106),       # sheet 2: oval date stamp
    "m1": (0.5329, 0.8878, 0.6809, 0.9690),      # sheet 2: south-east corner lots (engine house, cabins)
    "m2": (0.1590, 0.2376, 0.2516, 0.3501),      # sheet 2: north-west corner of block at Fremont
    "m3": (0.6375, 0.6617, 0.6836, 0.7590),      # sheet 2: strip of lots on the south side of Allen
    "m4": (0.2673, 0.7735, 0.3180, 0.7956),      # sheet 2: large crossed building, south-west block
    "m5": (0.1813, 0.6578, 0.2704, 0.6695),      # sheet 2: corner label at Allen and the west street
    "m6": (0.3840, 0.3490, 0.4733, 0.3562),      # sheet 2: pipe label, north side of Fremont
    "m7": (0.3871, 0.3691, 0.4455, 0.3762),      # sheet 2: pipe label, south side of Fremont
}
MAP_REGIONS = ("m1", "m2", "m3", "m4", "m5", "m6", "m7")
# Digit look-alikes in OCR output. q -> 4: the open-topped italic 4 of this lettering is read as q.
_DIGIT_FOLD = str.maketrans({"O": "0", "o": "0", "D": "0", "Q": "0", "S": "5", "s": "5", "l": "1", "I": "1",
                             "|": "1", "/": "1", "i": "1", "J": "1", "[": "1", "(": "1", "Z": "2", "z": "2",
                             "B": "8", "q": "4", "%": "½"})


@lru_cache(maxsize=4)
def sheet(path) -> Image.Image:
    return Image.open(path).convert("RGB")


@lru_cache(maxsize=4)
def gray(path) -> Image.Image:
    return sheet(path).convert("L")


def region_box(path, name):
    W, H = gray(path).size
    x0, y0, x1, y1 = REGIONS[name]
    return int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)


def prep(img: Image.Image, scale=1.0, slant=0.0, thr=None) -> Image.Image:
    """Grey crop -> de-slant (shear right-leaning script upright) -> rescale -> autocontrast -> optional binarise."""
    if slant:
        w, h = img.size
        img = img.transform((int(w + h * slant), h), Image.AFFINE, (1, -slant, 0, 0, 1, 0),
                            resample=Image.BICUBIC, fillcolor=235)
    if scale != 1:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.LANCZOS)
    img = ImageOps.autocontrast(img)
    if thr:
        img = img.point(lambda v: 255 if v > thr else 0)
    return ImageOps.expand(img, 12, fill=255)


_PSMS = {"keycol": (6, 4), "keysym": (6, 4), "index_s": (6, 4)}
_SCALES = {"keysym": (2.0, 3.0, 4.0), "keycol": (1.5, 2.0, 3.0), "index_s": (1.0, 1.5, 2.0), "copyright": (2.0, 3.0, 4.0), "m6": (1.5, 2.0, 3.0), "m7": (1.5, 2.0, 3.0)}


@lru_cache(maxsize=64)
def block_texts(path, name, script=False) -> tuple:
    """OCR one region under several preprocessing variants. script=True adds de-slanting for italic hand lettering."""
    crop = gray(path).crop(region_box(path, name))
    slants = (0.2, 0.3, 0.4) if script else (0.0,)
    scales = _SCALES.get(name, (0.5, 0.65, 0.8) if script else (0.8, 1.0, 1.4))
    out = []
    for sl in slants:
        for sc in scales:
            for thr in (None, 160):
                for psm in _PSMS.get(name, (6,)):
                    out.append(pytesseract.image_to_string(prep(crop, sc, sl, thr), config=f"--psm {psm}"))
    return tuple(out)


def token_boxes(path, name, follow, script=True):
    """Sheet-pixel boxes of the OCR token that precedes a word matching `follow` in a text region (all variants)."""
    x0, y0, x1, y1 = region_box(path, name)
    crop = gray(path).crop((x0, y0, x1, y1))
    boxes = []
    for sl in ((0.2, 0.3, 0.4) if script else (0.0,)):
        for sc in ((0.5, 0.65, 0.8) if script else (1.0,)):
            ws = _ocr_words(crop, sc, sl, 0, 6, x0, y0, min_conf=0)
            for a, b in zip(ws, ws[1:]):
                if re.match(follow, b[0], re.I) and len(a[0]) <= 4:
                    boxes.append(a[2:6])
    return boxes


def _glyph(a):
    ys, xs = np.nonzero(a)
    if len(xs) < 15:
        return None
    g = Image.fromarray((a[ys.min():ys.max() + 1, xs.min():xs.max() + 1] * 255).astype(np.uint8))
    return np.asarray(g.resize((24, 32), Image.BILINEAR), dtype=float) / 255


def repeated_glyph(path, box, pad=6):
    """For a two-digit hand-lettered number: normalised correlation of its left and right glyphs (1 = identical).

    The two halves are split at the emptiest ink column in the middle third of the box."""
    x0, y0, x1, y1 = map(int, box)
    a = np.asarray(gray(path).crop((x0 - pad, y0 - pad, x1 + pad, y1 + pad))) < 150
    if a.shape[1] < 12:
        return None
    cols = a.sum(0)
    lo, hi = a.shape[1] // 3, 2 * a.shape[1] // 3
    cut = lo + int(np.argmin(cols[lo:hi]))
    g1, g2 = _glyph(a[:, :cut]), _glyph(a[:, cut:])
    if g1 is None or g2 is None:
        return None
    g1, g2 = g1 - g1.mean(), g2 - g2.mean()
    den = np.sqrt((g1 ** 2).sum() * (g2 ** 2).sum())
    return float((g1 * g2).sum() / den) if den else None


def fold_number(tok: str) -> str:
    t = tok.strip(" .,;:'\"“”’‘-_)")
    return t.translate(_DIGIT_FOLD).replace(",", "")


def vote(texts, pattern, numeric=True, leading=False):
    """Majority value of regex group 1 across OCR variants -> (value, votes, n_variants); (None, 0, n) if unread.

    leading=True keeps only the leading digits of a folded token (a stray letter after a count)."""
    c = Counter()
    for t in texts:
        m = re.search(pattern, t, re.I | re.M)
        if not m:
            continue
        v = fold_number(m.group(1)) if numeric else m.group(1)
        if numeric and leading:
            v = (re.match(r"\d+", v) or [None])[0]
        if numeric and not (v and re.fullmatch(r"\d+(?:½)?", v)):
            continue
        c[v] += 1
    if not c:
        return None, 0, len(texts)
    v, n = c.most_common(1)[0]
    return v, n, len(texts)


def count_hits(texts, pattern):
    return sum(bool(re.search(pattern, t, re.I | re.M)) for t in texts)


def word_score(word: str, tok: str) -> float:
    """Similarity of a name word to an OCR token; a clean prefix fragment ('ARI' of ARIZONA) also counts."""
    tok = tok.upper().strip(".'’,:;()")
    if not tok:
        return 0.0
    r = difflib.SequenceMatcher(None, word, tok).ratio()
    if len(tok) >= 2 and word.startswith(tok):
        r = max(r, min(0.9, 0.7 + 0.05 * len(tok)))
    return r


def fuzzy_in(name: str, text: str, cut=0.62, top=0.65) -> float:
    """Mean over the name's words of the best word_score against the OCR tokens (0 below cut / weak best word)."""
    toks = [t for t in re.findall(r"[A-Za-z][A-Za-z'.]+", text.upper())]
    words = [w for w in re.findall(r"[A-Za-z]{3,}", name.upper())]
    if not words or not toks:
        return 0.0
    best = [max(word_score(w, t) for t in toks) for w in words]
    s = sum(best) / len(best)
    return s if s >= cut and max(best) >= top else 0.0


# ---------- word boxes inside regions ----------

def _unrotate(box, rot, W, H):
    l, t, w, h = box
    pts = [(l, t), (l + w, t + h)]
    if rot == 90:
        pts = [(W - v, u) for u, v in pts]
    elif rot == 270:
        pts = [(v, H - u) for u, v in pts]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def _ocr_words(img, sc, sl, rot, psm, x_off, y_off, min_conf=30):
    """image_to_data on a (rotated, de-slanted, scaled) crop -> words in the crop's original pixel frame + offset."""
    r = img.rotate(rot, expand=True) if rot else img
    p = prep(r, sc, sl, None)
    d = pytesseract.image_to_data(p, config=f"--psm {psm}", output_type=pytesseract.Output.DICT)
    out = []
    for i, txt in enumerate(d["text"]):
        if not txt.strip() or float(d["conf"][i]) < min_conf:
            continue
        l, t = (d["left"][i] - 12) / sc, (d["top"][i] - 12) / sc
        w, h = d["width"][i] / sc, d["height"][i] / sc
        if sl:  # undo the shear approximately: x_in = x_out - slant * y
            l -= sl * (t + h / 2)
        x0, y0, x1, y1 = _unrotate((l, t, w, h), rot, img.width, img.height)
        out.append((txt.strip(), float(d["conf"][i]), int(x0 + x_off), int(y0 + y_off), int(x1 + x_off),
                    int(y1 + y_off), rot))
    return out


@lru_cache(maxsize=16)
def region_words(path, name) -> tuple:
    """Words in a map region under several rotations / de-slants: (text, conf, x0, y0, x1, y1, rot), sheet pixels."""
    x0, y0, x1, y1 = region_box(path, name)
    crop = gray(path).crop((x0, y0, x1, y1))
    sc_list = _SCALES.get(name, (0.5, 0.8, 1.0))
    out = []
    for rot in (0, 270):
        for sl in (0.0, 0.25, 0.4):
            for sc in sc_list:
                out += _ocr_words(crop, sc, sl, rot, 11, x0, y0)
    return tuple(out)


def region_text(path, name) -> str:
    return " ".join(w[0] for w in region_words(path, name))


def find_label(path, name, regions=MAP_REGIONS):
    """Map region whose OCR words best match the label name -> (region, score, [word boxes of the label])."""
    best = (None, 0.0, [])
    for rg in regions:
        ws = region_words(path, rg)
        s = fuzzy_in(name, " ".join(w[0] for w in ws))
        if s > best[1]:
            parts = [w for w in ws if any(word_score(nw, w[0]) >= 0.65
                                          for nw in re.findall(r"[A-Za-z]{3,}", name.upper()))]
            best = (rg, s, parts)
    return best


def union(boxes):
    return (min(b[2] for b in boxes), min(b[3] for b in boxes), max(b[4] for b in boxes), max(b[5] for b in boxes))


# ---------- colours and buildings ----------

def colour_class(rgb) -> str:
    """Name a fill colour of the aged scan: yellow, brown, red (pink), blue-green, grey, or paper/ink."""
    r, g, b = [float(v) for v in rgb]
    mx, mn = max(r, g, b), min(r, g, b)
    v, s = mx / 255, (mx - mn) / mx if mx else 0
    if v < 0.55:
        return "ink"
    if s < 0.12:
        return "paper" if v > 0.8 else "grey"
    if mx == r:
        h = (60 * (g - b) / (mx - mn)) % 360
    elif mx == g:
        h = 60 * (b - r) / (mx - mn) + 120
    else:
        h = 60 * (r - g) / (mx - mn) + 240
    if h < 20 or h >= 330:
        return "red"
    if h < 40:
        return "brown"
    if h < 75:
        return "yellow"
    if h < 260:
        return "blue-green"
    return "red"


def colours_in(path, box):
    """Share of each fill-colour class among the coloured pixels in box (paper and ink ignored)."""
    x0, y0, x1, y1 = map(int, box)
    a = np.asarray(sheet(path).crop((x0, y0, x1, y1)).resize((max(1, (x1 - x0) // 4), max(1, (y1 - y0) // 4))))
    c = Counter(colour_class(p) for p in a.reshape(-1, 3))
    fills = {k: n for k, n in c.items() if k not in ("paper", "ink")}
    tot = sum(fills.values())
    return {k: n / tot for k, n in sorted(fills.items(), key=lambda kv: -kv[1])} if tot else {}


def _fill_mask(a):
    a = a.astype(float)
    mx, mn = a.max(2), a.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    return (sat >= 0.12) & (mx / 255 >= 0.55)


def building(path, seed_box, f=2):
    """The coloured building region under the label in seed_box: bounding box, fill shares, mask.

    Coloured (non-paper, non-ink) pixels are grown into connected regions at 1/f resolution (the black
    outlines between buildings split them); the region overlapping the label most is the building.
    """
    x0, y0, x1, y1 = map(int, seed_box)
    win = (max(0, x0 - 700), max(0, y0 - 700), x1 + 700, y1 + 700)
    filled = _fill_mask(np.asarray(sheet(path).crop(win))[::f, ::f])
    lab, _ = ndimage.label(filled)
    ids = Counter(lab[(y0 - win[1]) // f:(y1 - win[1]) // f + 1, (x0 - win[0]) // f:(x1 - win[0]) // f + 1].ravel())
    ids.pop(0, None)
    if not ids:
        return None
    mask = ndimage.binary_fill_holes(lab == ids.most_common(1)[0][0])
    ys, xs = np.nonzero(mask)
    bx = (win[0] + xs.min() * f, win[1] + ys.min() * f, win[0] + xs.max() * f + f, win[1] + ys.max() * f + f)
    return {"box": bx, "colours": colours_in(path, bx), "mask": mask, "win": win, "f": f}


def marks_inside(path, bld):
    """Digits (storey numbers, ½ as % or 1/2) and x / o roof marks OCR'd inside the building only.

    Returns (Counter of digit tokens, Counter of mark tokens) over the variants."""
    win, mask, f = bld["win"], bld["mask"], bld["f"]
    g = np.asarray(gray(path).crop(win)).copy()
    big = np.kron(mask, np.ones((f, f), dtype=bool))[: g.shape[0], : g.shape[1]]
    big = ndimage.binary_dilation(big, iterations=4)
    outside = np.ones(g.shape, dtype=bool)
    outside[: big.shape[0], : big.shape[1]] = ~big
    g[outside] = 255
    bx0, by0, bx1, by1 = [v - o for v, o in zip(bld["box"], (win[0], win[1], win[0], win[1]))]
    crop = Image.fromarray(g).crop((max(0, bx0 - 15), max(0, by0 - 15), bx1 + 15, by1 + 15))
    digits, marks = Counter(), Counter()
    for sc in (1.0, 1.5, 2.0):
        for sl in (0.0, 0.25):
            for psm in (11, 12):
                t = pytesseract.image_to_string(prep(crop, sc, sl, None), config=f"--psm {psm}")
                for tok in re.findall(r"(?<![A-Za-z0-9])(\d(?:\s?(?:½|%|1/2|42))?)(?![A-Za-z0-9])", t):
                    tok = re.sub(r"\s?(?:%|1/2|42)$", "½", tok.replace(" ", ""))
                    digits[tok] += 1
                for tok in re.findall(r"(?<![A-Za-z])([xX×oO°])(?![A-Za-z])", t):
                    marks["x" if tok in "xX×" else "o"] += 1
    return digits, marks


def components(path, box, cls, min_area=150, max_area=20000, f=2):
    """Boxes of connected pieces of one fill-colour class inside box (half resolution areas)."""
    x0, y0, x1, y1 = map(int, box)
    a = np.asarray(sheet(path).crop((x0, y0, x1, y1)))[::f, ::f]
    m = np.zeros(a.shape[:2], dtype=bool)
    flat = a.reshape(-1, 3)
    m.ravel()[:] = [colour_class(p) == cls for p in flat]
    lab, n = ndimage.label(ndimage.binary_opening(m))
    out = []
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        area = int((lab[sl] == i).sum())
        if min_area <= area <= max_area:
            out.append((x0 + sl[1].start * f, y0 + sl[0].start * f, x0 + sl[1].stop * f, y0 + sl[0].stop * f, area))
    return out


# ---------- streets and blocks ----------

@disk_cached
def sheet_words(path) -> tuple:
    """Sparse OCR of the whole sheet at two small scales, rotations 0 and 270 (street names, block numbers)."""
    g = gray(path)
    out = []
    for sc in (0.35, 0.6):
        s = g.resize((int(g.width * sc), int(g.height * sc)), Image.LANCZOS)
        for rot in (0, 270):
            out += [(w[0], w[1], int(w[2] / sc), int(w[3] / sc), int(w[4] / sc), int(w[5] / sc), rot)
                    for w in _ocr_words(s, 1.0, 0.0, rot, 11, 0, 0, min_conf=60)]
    return tuple(out)


def street_lines(path, names):
    """Horizontal street labels found by OCR: {name: y-centre} for the given names (fuzzy, conf >= 60)."""
    out = {}
    for nm in names:
        hits = [w for w in sheet_words(path) if w[6] == 0 and (w[4] - w[2]) > 2 * (w[5] - w[3])
                and difflib.SequenceMatcher(None, nm.upper(), w[0].upper().strip(".-")).ratio() >= 0.8]
        if hits:
            out[nm] = int(np.median([(w[3] + w[5]) / 2 for w in hits]))
    return out


def vertical_streets(path):
    """x-centres of vertical street labels ('ST.' set vertically), clustered west to east."""
    xs = sorted((w[2] + w[4]) / 2 for w in sheet_words(path)
                if w[6] == 270 and re.fullmatch(r"ST\.?,?", w[0], re.I) and w[1] >= 60
                and (w[5] - w[3]) > (w[4] - w[2]))
    clusters = []
    for x in xs:
        if clusters and x - clusters[-1][-1] < 400:
            clusters[-1].append(x)
        else:
            clusters.append([x])
    # a real street label is found at both OCR scales; single stray hits are dropped
    return [int(np.mean(c)) for c in clusters if len(c) >= 2]


def roof_marks(path, bld, exclude=()):
    """Small marks inside a building outline classified from pixels (not OCR):
    'open circle' (ink ring with a hole), 'solid dot' (filled blob), 'x' (crossing strokes, no hole).
    Size window 9-30 px keeps out full stops and lettering."""
    win, mask, f = bld["win"], bld["mask"], bld["f"]
    g = np.asarray(gray(path).crop(win))
    big = np.kron(mask, np.ones((f, f), dtype=bool))[: g.shape[0], : g.shape[1]]
    big = ndimage.binary_erosion(big, iterations=3)  # stay inside the outline
    ink = np.zeros(g.shape, dtype=bool)
    ink[: big.shape[0], : big.shape[1]] = (g[: big.shape[0], : big.shape[1]] < 140) & big
    lab, n = ndimage.label(ink)
    out = Counter()
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if not (9 <= h <= 30 and 9 <= w <= 30 and 0.6 <= h / w <= 1.6):
            continue
        cx, cy = win[0] + (sl[1].start + sl[1].stop) / 2, win[1] + (sl[0].start + sl[0].stop) / 2
        if any(b[0] - 15 <= cx <= b[2] + 15 and b[1] - 15 <= cy <= b[3] + 15 for b in exclude):
            continue  # part of the OCR'd label lettering
        comp = lab[sl] == i
        area, filled = comp.sum(), ndimage.binary_fill_holes(comp).sum()
        if filled - area > 0.25 * area:
            out["open circle"] += 1
        elif area / (h * w) > 0.6:
            out["solid dot"] += 1
        else:
            out["x"] += 1
    return out


def block_number(path, cell):
    """Largest-lettered number OCR'd inside a street cell (the block number) -> (number, box) or (None, None)."""
    x0, y0, x1, y1 = map(int, cell)
    crop = gray(path).crop((x0, y0, x1, y1))
    cands = []
    for sc in (0.2, 0.3):
        for w in _ocr_words(crop, sc, 0.0, 0, 11, x0, y0, min_conf=50):
            if re.fullmatch(r"\d{1,3}|[A-Z]", w[0]) and (w[5] - w[3]) >= 50:
                cands.append(((w[5] - w[3]), w[0], w[2:6]))
    if not cands:
        return None, None
    h, num, box = max(cands)
    return num, box
