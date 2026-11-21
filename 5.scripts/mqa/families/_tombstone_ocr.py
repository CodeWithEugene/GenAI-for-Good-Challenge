"""OCR and pixel readers for the Tombstone 1886 Sanborn sheets (tombstone-1.jpg, tombstone-2.jpg).

Everything here reads the scanned images at run time with tesseract and pillow; no map content is typed in.
- words(): full-sheet sparse OCR at several scales and rotations -> word boxes in sheet pixels.
- block_texts(): an ensemble of OCR passes over one text block (crop, rescale, de-slant, binarise).
- vote(): majority value of a regex field across the ensemble, with OCR digit confusions folded.
- building(): the filled building polygon around a point (colour flood region), its fill colour class,
  and OCR of the storey number / roof marks inside it.
"""
from __future__ import annotations

import re
from collections import Counter
from functools import lru_cache

import numpy as np
import pytesseract
from PIL import Image, ImageOps
from scipy import ndimage

Image.MAX_IMAGE_PIXELS = None
pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"

# Layout regions as fractions of the sheet (x0, y0, x1, y1): where each printed text block sits.
REGIONS = {
    "notes": (0.651, 0.250, 0.848, 0.334),      # sheet 1: population, water facilities, fire department
    "key": (0.013, 0.778, 0.100, 0.900),        # sheet 1: KEY (colours, storey and roof marks)
    "index_l": (0.533, 0.388, 0.815, 0.619),    # sheet 1: index, streets + specials A-M
    "index_r": (0.807, 0.388, 0.955, 0.619),    # sheet 1: index, specials O-W
    "title": (0.562, 0.175, 0.955, 0.244),      # sheet 1: scale line and edition date
    "stamp": (0.784, 0.037, 0.955, 0.106),      # sheet 2: oval date stamp
}
_DIGIT_FOLD = str.maketrans({"O": "0", "o": "0", "D": "0", "Q": "0", "S": "5", "s": "5", "l": "1", "I": "1",
                             "|": "1", "/": "1", "i": "1", "J": "1", "[": "1", "(": "1", "Z": "2", "z": "2",
                             "B": "8", "%": "½"})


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


@lru_cache(maxsize=32)
def block_texts(path, name, script=False) -> tuple:
    """OCR one text block under several preprocessing variants. script=True adds de-slanting for italic hand lettering."""
    crop = gray(path).crop(region_box(path, name))
    slants = (0.2, 0.3, 0.4) if script else (0.0,)
    scales = (0.5, 0.65, 0.8) if script else (0.8, 1.0, 1.4)
    out = []
    for sl in slants:
        for sc in scales:
            for thr in (None, 160):
                out.append(pytesseract.image_to_string(prep(crop, sc, sl, thr), config="--psm 6"))
    return tuple(out)


def fold_number(tok: str) -> str:
    t = tok.strip(" .,;:'\"“”’‘-_")
    return t.translate(_DIGIT_FOLD).replace(",", "")


def vote(texts, pattern, numeric=True):
    """Majority value of regex group 1 across OCR variants -> (value, votes, n_variants) or (None, 0, n)."""
    c = Counter()
    for t in texts:
        m = re.search(pattern, t, re.I)
        if not m:
            continue
        v = fold_number(m.group(1)) if numeric else m.group(1)
        if numeric and not re.fullmatch(r"\d+(?:½)?|\d+(?:\.\d+)?", v):
            continue
        c[v] += 1
    if not c:
        return None, 0, len(texts)
    v, n = c.most_common(1)[0]
    return v, n, len(texts)


def best_line(texts, pattern):
    """The OCR line matching pattern that most variants agree on (for quoting a sentence)."""
    c = Counter()
    for t in texts:
        for ln in t.splitlines():
            if re.search(pattern, ln, re.I):
                c[re.sub(r"\s+", " ", ln).strip()] += 1
    return c.most_common(1)[0][0] if c else None


# ---------- full-sheet word boxes ----------

def _unrotate(box, rot, W, H):
    l, t, w, h = box
    pts = [(l, t), (l + w, t + h)]
    if rot == 90:
        pts = [(W - v, u) for u, v in pts]
    elif rot == 270:
        pts = [(v, H - u) for u, v in pts]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


@lru_cache(maxsize=4)
def words(path) -> tuple:
    """(text, conf, x0, y0, x1, y1, rot) for every OCR word on the sheet, sheet pixel coordinates."""
    g = gray(path)
    W, H = g.size
    out = []
    for sc in (0.35, 0.6, 1.0):
        s = ImageOps.autocontrast(g.resize((int(W * sc), int(H * sc)), Image.LANCZOS))
        for rot in (0, 90, 270):
            r = s.rotate(rot, expand=True) if rot else s
            d = pytesseract.image_to_data(r, config="--psm 11", output_type=pytesseract.Output.DICT)
            for i, txt in enumerate(d["text"]):
                if not txt.strip() or float(d["conf"][i]) < 30:
                    continue
                box = [v / sc for v in (d["left"][i], d["top"][i], d["width"][i], d["height"][i])]
                x0, y0, x1, y1 = _unrotate(box, rot, W, H)
                out.append((txt.strip(), float(d["conf"][i]), int(x0), int(y0), int(x1), int(y1), rot))
    return tuple(out)


def find(path, pattern, min_conf=40):
    """Word boxes whose text matches the regex (case-insensitive), best confidence first, duplicates merged."""
    hits = sorted((w for w in words(path) if re.fullmatch(pattern, w[0], re.I) and w[1] >= min_conf),
                  key=lambda w: -w[1])
    kept = []
    for w in hits:
        cx, cy = (w[2] + w[4]) / 2, (w[3] + w[5]) / 2
        if all(not (k[2] <= cx <= k[4] and k[3] <= cy <= k[5]) for k in kept):
            kept.append(w)
    return kept


def near(a, b, dist):
    ax, ay = (a[2] + a[4]) / 2, (a[3] + a[5]) / 2
    bx, by = (b[2] + b[4]) / 2, (b[3] + b[5]) / 2
    return abs(ax - bx) <= dist and abs(ay - by) <= dist


def phrase(path, *patterns, dist=600):
    """Locate a multi-word label: the first word's boxes that have every other word nearby -> union box."""
    out = []
    for w in find(path, patterns[0]):
        group = [w]
        for p in patterns[1:]:
            cand = [v for v in find(path, p) if near(w, v, dist)]
            if not cand:
                break
            group.append(min(cand, key=lambda v: abs(v[2] - w[2]) + abs(v[3] - w[3])))
        else:
            out.append((min(g[2] for g in group), min(g[3] for g in group),
                        max(g[4] for g in group), max(g[5] for g in group)))
    return out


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


def building(path, seed_box, pad=0):
    """The coloured building region containing the label in seed_box: its bounding box and fill shares.

    Coloured (non-paper, non-ink) pixels are grown into connected regions at 1/4 resolution; the region
    overlapping the label most is the building. Text strokes inside are holes, filled afterwards.
    """
    x0, y0, x1, y1 = map(int, seed_box)
    win = (max(0, x0 - 700), max(0, y0 - 700), x1 + 700, y1 + 700)
    a = np.asarray(sheet(path).crop(win))[::4, ::4].astype(float)
    mx, mn = a.max(2), a.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    filled = (sat >= 0.12) & (mx / 255 >= 0.55)
    lab, n = ndimage.label(filled)
    sx0, sy0 = (x0 - win[0]) // 4, (y0 - win[1]) // 4
    sx1, sy1 = (x1 - win[0]) // 4 + 1, (y1 - win[1]) // 4 + 1
    ids = Counter(lab[sy0:sy1, sx0:sx1].ravel())
    ids.pop(0, None)
    if not ids:
        return None
    k = ids.most_common(1)[0][0]
    mask = ndimage.binary_fill_holes(lab == k)
    ys, xs = np.nonzero(mask)
    bx = (win[0] + xs.min() * 4, win[1] + ys.min() * 4, win[0] + xs.max() * 4 + 4, win[1] + ys.max() * 4 + 4)
    return {"box": bx, "colours": colours_in(path, bx), "mask": mask, "win": win}


def inside_text(path, bld, psm=11):
    """OCR the building interior only (outside masked to white): storey digits, x roof marks, labels."""
    win, mask = bld["win"], bld["mask"]
    g = np.asarray(gray(path).crop(win)).copy()
    big = np.kron(mask, np.ones((4, 4), dtype=bool))[: g.shape[0], : g.shape[1]]
    big = ndimage.binary_dilation(big, iterations=6)
    pad = np.ones_like(g, dtype=bool)
    pad[: big.shape[0], : big.shape[1]] = ~big
    g[pad] = 255
    x0, y0, x1, y1 = [v - o for v, o in zip(bld["box"], (win[0], win[1], win[0], win[1]))]
    crop = Image.fromarray(g).crop((max(0, x0 - 20), max(0, y0 - 20), x1 + 20, y1 + 20))
    outs = []
    for sc in (0.5, 0.7, 1.0):
        for thr in (None, 150):
            outs.append(pytesseract.image_to_string(prep(crop, sc, 0, thr), config=f"--psm {psm}"))
    return outs
