"""Street, block and roof-mark readers for sheet 2 of the Tombstone sheets (split from _tombstone_ocr)."""
import difflib
import re
from collections import Counter

import numpy as np
from PIL import Image
from scipy import ndimage

from ._tombstone_ocr import _fill_mask, _ocr_words, disk_cached, gray, prep, pytesseract, sheet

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


@disk_cached
def vertical_streets(path, y_top, y_bot):
    """x positions of the north-south streets, from pixels: [west edge of the built blocks, centre of each
    empty corridor between blocks..., east edge of the built blocks], west to east.

    Coloured building fills (pieces >= ~5,000 px, so hydrant dots and margin stains drop out) are projected onto
    the x axis over the rows between the outer east-west streets; columns with no fill for >= 150 px are streets."""
    f = 4
    a = np.asarray(sheet(path).crop((0, int(y_top), sheet(path).width, int(y_bot))))[::f, ::f]
    m = _fill_mask(a)
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    H, W = m.shape
    keep = np.zeros(n + 1, dtype=bool)
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        touches = sl[1].start == 0 or sl[1].stop >= W or sl[0].start == 0 or sl[0].stop >= H
        keep[i] = sizes[i - 1] >= 300 and not touches
    cols = keep[lab].any(0)
    xs = np.nonzero(cols)[0]
    if not len(xs):
        return ()
    out, run = [int(xs[0] * f)], None
    for x in range(xs[0], xs[-1] + 1):
        if not cols[x]:
            run = x if run is None else run
        elif run is not None:
            if (x - run) * f >= 150:
                out.append(int((run + x) / 2 * f))
            run = None
    out.append(int(xs[-1] * f))
    return tuple(out)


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
            if (re.fullmatch(r"\d{1,3}", w[0]) or (re.fullmatch(r"[A-Z]", w[0]) and w[1] >= 70)) \
                    and (w[5] - w[3]) >= 60 and w[1] >= 60:
                cands.append((w[0].isdigit(), (w[5] - w[3]), w[0], w[2:6]))
    glyph, g = None, np.asarray(crop)
    lab, _ = ndimage.label(g < 120, structure=np.ones((3, 3)))
    for sl in ndimage.find_objects(lab):  # block numbers are lettered 2-3x taller than any other text
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if 75 <= h <= 220 and 0.25 * h <= w <= 1.1 * h and (glyph is None or h > glyph[0]):
            glyph = (h, sl)
    if glyph:
        h, sl = glyph
        b = (sl[1].start - 14, sl[0].start - 14, sl[1].stop + 14, sl[0].stop + 14)
        reads = Counter()
        for thr in (None, 140):
            for psm in (10, 8):
                t = re.sub(r"\D", "", pytesseract.image_to_string(
                    prep(crop.crop(b), 90 / h, 0.0, thr), config=f"--psm {psm} -c tessedit_char_whitelist=0123456789"))
                if len(t) == 1 and t != "0":
                    reads[t] += 1
        if reads and reads.most_common(1)[0][1] >= 3:  # 3 of 4 reads agree
            cands.append((True, h, reads.most_common(1)[0][0], (x0 + b[0], y0 + b[1], x0 + b[2], y0 + b[3])))
    if not cands:
        return None, None
    _, h, num, box = max(cands)  # numbered blocks first; a lettered block only when no number is found
    return num, box
