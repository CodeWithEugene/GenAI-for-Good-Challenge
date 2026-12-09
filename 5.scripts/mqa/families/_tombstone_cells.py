"""Street cells, block numbers and hand-lettered storey digits on sheet 2 of the Tombstone sheets (split from tombstone).

Layout windows below only say WHERE a number is lettered; the digit itself is found as an ink component and read
by tesseract at run time, with its vote share reported (an unclear read is never turned into a claim).
"""
import re
from collections import Counter
from functools import lru_cache

import numpy as np
from scipy import ndimage

from . import _tombstone_ocr as T
from ._tombstone_text import S1, _index_lines, _list

S2 = "tombstone-2.jpg"
ORDINALS = ("First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh", "Eighth", "Ninth", "Tenth")
# Search windows (fractions of sheet 2) where the storey number of a labelled building is lettered.
STOREY_WINDOWS = {"STAGE": (0.1678, 0.2424, 0.1984, 0.2567), "THEATRE": (0.1814, 0.2653, 0.2075, 0.2806)}
_NUM = {"1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight",
        "9": "nine"}


def _ordinal(word):
    """An OCR'd street word folded to the ordinal street name it most resembles (ratio >= 0.75), else None."""
    best = max(ORDINALS, key=lambda o: T.difflib.SequenceMatcher(None, o.upper(), word.upper()).ratio())
    return best if T.difflib.SequenceMatcher(None, best.upper(), word.upper()).ratio() >= 0.75 else None


def _label_x(p2):
    """x centre of each rotated '4TH'-style street label OCR'd on sheet 2 -> {ordinal name: x}."""
    xs = {}
    for w in T.sheet_words(p2):
        m = w[6] == 270 and re.fullmatch(r"(\d)\W{0,2}(?:T|7|1)?H\W*", w[0].strip(), re.I)
        if m and 1 <= int(m.group(1)) <= len(ORDINALS):
            xs.setdefault(ORDINALS[int(m.group(1)) - 1], []).append((w[2] + w[4]) / 2)
    return {k: sorted(v)[len(v) // 2] for k, v in xs.items()}


def _name_verticals(p2, vert_x):
    """Name the pixel-found north-south streets from OCR'd ordinal labels: consecutive ordinals, west to east."""
    names = [None] * len(vert_x)
    for o, lx in _label_x(p2).items():
        i = min(range(len(vert_x)), key=lambda k: abs(vert_x[k] - lx))
        if abs(vert_x[i] - lx) <= 600:
            names[i] = o
    anchor = next((i for i, n in enumerate(names) if n), None)
    if anchor is None:
        return {}
    base = ORDINALS.index(names[anchor]) - anchor
    if base < 0 or base + len(vert_x) > len(ORDINALS) or any(
            n and n != ORDINALS[base + i] for i, n in enumerate(names)):
        return {}
    return {ORDINALS[base + i]: x for i, x in enumerate(vert_x)}


@lru_cache(maxsize=2)
def _streets(p1, p2):
    """Horizontal streets on sheet 2: their OCR'd labels, names taken from the sheet-1 index street list.
    North-south streets: positions from pixels (block edges and empty corridors), named in order from the index
    range covered by sheet 2 (e.g. an entry '<street> ... <A> to <C>  2' gives the cross streets A..C), else from
    the OCR'd ordinal labels ('4TH', '5TH') on the sheet."""
    names, ranges = [], []
    for _, _, lines in _index_lines(p1):
        for ln in lines:
            m = re.match(r"\W*([A-Z][a-z]+(?:-[a-z]+)?)\s*,", ln)
            if m and m.group(1) not in names:
                names.append(m.group(1))
            r = re.search(r"\b([A-Za-z]{4,8})\s+t[o0]\s+([A-Za-z]{4,8})\W{0,3}\s*2\b", ln)
            if r:
                a, b = (_ordinal(r.group(1)), _ordinal(r.group(2)))
                if a and b and ORDINALS.index(a) < ORDINALS.index(b):
                    ranges.append((a, b))
    horiz = T.street_lines(p2, [n for n in names if n not in ORDINALS])
    vert_x = T.vertical_streets(p2, min(horiz.values()), max(horiz.values())) if len(horiz) >= 2 else ()
    vert = {}
    if ranges:
        a, b = T.Counter(ranges).most_common(1)[0][0]
        seq = ORDINALS[ORDINALS.index(a):ORDINALS.index(b) + 1]
        if len(seq) == len(vert_x):
            vert = dict(zip(seq, vert_x))
        elif len(seq) == len(vert_x) - 2:  # outer entries are block-fill edges at the sheet margins, not streets
            vert = dict(zip(seq, vert_x[1:-1]))
    if not vert and len(vert_x) >= 2:
        vert = _name_verticals(p2, vert_x)
    return horiz, vert


def cell_of(S, box):
    """Streets around a point on sheet 2 and the block number in that street cell."""
    p2 = S.path(S2)
    horiz, vert = _streets(S.path(S1), p2)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    north = max(((y, n) for n, y in horiz.items() if y < cy), default=None)
    south = min(((y, n) for n, y in horiz.items() if y > cy), default=None)
    west = max(((x, n) for n, x in vert.items() if x < cx), default=None)
    east = min(((x, n) for n, x in vert.items() if x > cx), default=None)
    num = nbox = None
    if west and east and north and south:  # only a closed street cell gives a trustworthy block number
        num, nbox = T.block_number(p2, (west[0] + 150, north[0] + 150, east[0] - 150, south[0] - 150))
    return {"north": north and north[1], "south": south and south[1], "west": west and west[1],
            "east": east and east[1], "block": num, "block_box": nbox}


# ---------- storey numbers ----------

def storey_read(path, name):
    """Hand-lettered storey number beside a label -> (value like '2' or '1½', vote share, reads, window box) or None.

    The digit is the tallest whole ink component in the label's window (components cut by the window edge are
    lettering or outlines and are dropped), read by digits-only OCR over several de-slants and thresholds. A
    smaller mark to its right (or a two-glyph read of a wide component) makes it a fraction: 1 + 1/2 -> '1½'."""
    win = STOREY_WINDOWS.get(name.upper())
    if not win:
        return None
    g0 = T.gray(path)
    W, H = g0.size
    box = (int(win[0] * W), int(win[1] * H), int(win[2] * W), int(win[3] * H))
    g = np.asarray(g0.crop(box))
    lab, _ = ndimage.label(g < 140, structure=np.ones((3, 3)))
    comps = []
    for sl in ndimage.find_objects(lab):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        edge = sl[0].start == 0 or sl[1].start == 0 or sl[0].stop >= g.shape[0] or sl[1].stop >= g.shape[1]
        if not edge:
            comps.append((sl[1].start, sl[0].start, sl[1].stop, sl[0].stop, h, w))
    big = [c for c in comps if 30 <= c[4] <= 110 and c[5] <= 110]
    if not big:
        return None
    main = max(big, key=lambda c: c[4])
    small = [c for c in comps if c is not main and 0.3 * main[4] <= c[4] <= 0.85 * main[4]
             and main[0] <= c[0] <= main[2] + main[4] and c[1] >= main[1] - 0.2 * main[4]
             and c[3] <= main[3] + 0.2 * main[4]]
    crop = g0.crop((box[0] + main[0] - 14, box[1] + main[1] - 14, box[0] + main[2] + 14, box[1] + main[3] + 14))
    reads, multi = Counter(), 0
    for sl in (0.0, 0.2):
        for thr in (None, 140, 170):
            for psm in (10, 8, 7):
                t = T.pytesseract.image_to_string(
                    T.prep(crop, 90 / main[4], sl, thr), config=f"--psm {psm} -c tessedit_char_whitelist=0123456789")
                t = re.sub(r"\D", "", t)
                if t and t[0] != "0":
                    reads[t[0]] += 1
                    multi += len(t) > 1
    n = sum(reads.values())
    if not n:
        return None
    d, k = reads.most_common(1)[0]
    frac = bool(small) or (multi >= n / 2 and main[5] > 0.9 * main[4])
    return d + ("½" if frac else ""), k / n, n, box


def _storeys(v):
    d = v.rstrip("½")
    if v.endswith("½"):
        return f"{_NUM[d]} and a half storeys"
    return f"{_NUM[d]} storey" + ("" if d == "1" else "s")


def storey_answer(S, R, names, two_q, differ):
    """Facts, evidence and composed answer for 'what storey counts do the labelled parts show?' (sheet 2)."""
    p = S.path(S2)
    ok, seen, wanted = {}, {}, [nm for nm in names if nm.upper() in STOREY_WINDOWS]
    for nm in wanted:
        r = storey_read(p, nm)
        if not r:
            R.fact(f"{nm}: no whole storey digit found in its lettering window on sheet 2.")
            continue
        v, share, n, b = r
        tag = R.ev(S.sid(S2), f"sheet 2, storey number lettered beside the label '{nm}', pixels x{b[0]}-{b[2]}, "
                   f"y{b[1]}-{b[3]}", f"{nm}: marked {v}")
        R.fact(f"{nm} storey number [{tag}], digits-only OCR of the lettered number: {v} (top read {share:.0%} of {n} reads).")
        seen[nm] = v
        if share >= 0.6 and n >= 6:
            ok[nm] = v
    if len(wanted) < 2:
        return
    if len(ok) == len(wanted):
        R.answer("On sheet 2, " + _list(f"the {nm} is marked {v} ({_storeys(v)})" for nm, v in ok.items()) + ".")
        two = [nm for nm, v in ok.items() if v == "2"]
        if not two_q:
            return
        if len(two) == len(ok):
            R.answer("Yes: both carry the number 2, so both can be labelled two-storey.")
        else:
            other = [f"the {nm} ({_storeys(v)})" for nm, v in ok.items() if v != "2"]
            R.answer(f"No: {_list(other)} is not two-storey, so labelling both parts as two-storey would be wrong; "
                     f"use each number as lettered.")
    elif differ:
        if seen:  # a lower-confidence read is still the best evidence the scan gives; say it is tentative
            unread = [nm for nm in wanted if nm not in seen]
            R.answer("On sheet 2, " + _list(f"the {nm} appears to be marked {v} ({_storeys(v)})" for nm, v in seen.items())
                     + (f", while the {_list(unread)} number cannot be read reliably from this scan" if unread else "") + ".")
        if seen:
            R.answer("No: the two parts carry different storey numbers, so they cannot both be labelled two-storey; "
                     "the number written in a building is its stories, per the key.")
        else:
            R.answer("No: the two parts carry different storey numbers on the map, so they cannot both be recorded as "
                     "two-storey. The hand-lettered numbers are too small to read reliably from this scan, so check "
                     "each on the image against the key, where the number written in a building is its stories.")
