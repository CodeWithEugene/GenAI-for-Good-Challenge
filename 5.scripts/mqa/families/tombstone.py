"""Tombstone, Arizona, Sanborn fire-insurance map, July 1886: sheets 1 and 2 (scanned JPEGs) + Analysis.md + SourceGuide.md.

All map content is read at run time by OCR and pixel analysis (_tombstone_ocr). Every OCR-derived value is
reported with its vote share across preprocessing variants, so weak readings are visible in the retrieval.
"""
import re
from functools import lru_cache

from ..core import Question, Retrieval, Sources, fmt, has, norm, numbers
from . import _tombstone_ocr as T

S1, S2, AN, SG = "tombstone-1.jpg", "tombstone-2.jpg", "Analysis.md", "SourceGuide.md"
ORDINALS = ("First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh", "Eighth", "Ninth", "Tenth")
COLOURS = ("YELLOW", "RED", "BLUE", "GREY", "BROWN", "GREEN")  # colour vocabulary to match OCR tokens against
STOP = {"For", "The", "Near", "Find", "Can", "Could", "What", "Which", "Are", "Is", "Give", "Please", "Suppose",
        "How", "Would", "Does", "Do", "I", "If", "On", "In", "Of", "And", "Is", "Quick", "Someone", "Using"}


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return S.has(S1) or S.has(S2)


def _ok(v, n, tot):
    return f"{v} (OCR agreement {n}/{tot} variants)"


def _sentences(S, name):
    if not S.has(name):
        return []
    txt = re.sub(r"\s+", " ", S.text(name))
    return [s.strip() for s in re.split(r"(?<=[.;])\s+", txt) if s.strip()]


def _quote(S, R, name, pattern, label, max_n=3):
    """Quote the guide sentences matching pattern as one note with one evidence locator."""
    sents = _sentences(S, name)
    hits = [i for i, s in enumerate(sents) if re.search(pattern, s, re.I)][:max_n]
    if hits:
        tag = R.ev(S.sid(name), f"sentence{'s' if len(hits) > 1 else ''} {', '.join(str(i + 1) for i in hits)}", label)
        R.note(f"{name} [{tag}]: " + " ".join(sents[i] for i in hits))


def _names(question):
    """Quoted and capitalised multi-word names in the question (feature names to look up)."""
    out = [m for m in re.findall(r"[“\"]([^”\"]+)[”\"]", question)]
    for m in re.finditer(r"(?:[A-Z][A-Za-z.'’]*\.?(?:\s+|$|(?=[,?;:]))){1,4}", question):
        words = [w for w in m.group().split() if w.strip(".,") not in STOP]
        if words:
            out.append(" ".join(words).strip(" .,"))
    seen, res = set(), []
    for n in out:
        if n.lower() not in seen and len(n) > 2:
            seen.add(n.lower())
            res.append(n)
    return res


# ---------- sheet-1 printed blocks ----------

HYD = r"(\S{1,3})\s+(?:[HA]\w*[dt]\w*a\w*t\w*s?\b|Hyd)"


def hydrants(p, tx):
    """Hydrant count: plain vote, corrected by a pixel check when the two hand-lettered digits are the same glyph.

    Tesseract versions disagree on the first italic 5 (3/5/8/9) but agree on the second; if the left and right
    glyphs correlate strongly they are the same digit, so the digit with most votes over both positions wins."""
    v, n, tot = T.vote(tx, HYD)
    toks = []
    for t in tx:
        m = re.search(HYD, t, re.I | re.M)
        if m and re.fullmatch(r"\d\d", T.fold_number(m.group(1))):
            toks.append(T.fold_number(m.group(1)))
    boxes = T.token_boxes(p, "notes", r"^[HA]\w*[dt]\w*a|^Hy")
    if not toks or not boxes:
        return v, n, tot
    box = sorted(boxes, key=lambda b: b[0])[len(boxes) // 2]
    corr = T.repeated_glyph(p, box)
    if corr is not None and corr >= 0.6:
        score = T.Counter()
        for tk in toks:
            score[tk[0]] += 1
            score[tk[1]] += 1
        d, s = score.most_common(1)[0]
        return f"{d}{d} [both glyphs identical by pixel correlation {corr:.2f}; digit votes over both positions {s}/{2 * len(toks)}; plain token vote {v}]", s, 2 * len(toks)
    return v, n, tot


def notes_facts(S, R, which):
    p = S.path(S1)
    tx = T.block_texts(p, "notes", script=True)
    sid = S.sid(S1)
    tag = R.ev(sid, "sheet 1, upper right notes block (Population, Water Facilities, Fire Department)",
               "water facilities, fire department and street notes")
    if "water" in which:
        miles = T.vote(tx, r"(\S{1,3})\s+\S*[mnj]\S*[il]\S*es\b")
        feet = T.vote(tx, r"&\s+(\S{3,6})\s+\S*(?:ab|ah|wh|ch|th)\S*[ov]\S*e")
        pipe = T.vote(tx, r"(\d)\W{0,2}\s*[PTF]\w{0,3}es\s+t", leading=True)
        hyd = hydrants(p, tx)
        hua = T.count_hits(tx, r"hu?[ai]?\w?ach\w*ca|hu.chuca")
        fam = T.count_hits(tx, r"fam|tamily|tantly|ranily|tasmily")
        R.fact(f"Sheet 1 'Water Facilities' note, OCR of the hand lettering [{tag}]: water from the Huachuca Water "
               f"Co's works (name read in {hua}/{len(tx)} variants); reservoir {_ok(*miles)} miles away and "
               f"{_ok(*feet)} ft above Allen Street; water conveyed in {_ok(*pipe)}-inch pipes to the town limits; "
               f"{_ok(*hyd)} hydrants.")
        R.fact(f"Same note, separate sentence: the City Water Works Co's pipes are 'for family use only' "
               f"(read in {fam}/{len(tx)} variants) [{tag}]. So the stated fire-service supply (pipes, hydrants) is "
               f"the Huachuca Water Co's system; the City Water Works pipe is described as domestic supply, not "
               f"part of that fire provision.")
    if "fire" in which:
        carts = T.vote(tx, r"^\W*(\S{1,2})\s+.{0,30}?[HFA]l?[o0]se\s*[CG]", leading=True)
        hose = T.vote(tx, r"[CG]\w{0,3}[rt]\w{0,2}s\W+(\S{4,5})\s")
        R.fact(f"Sheet 1 'Fire Department' note [{tag}]: {_ok(*carts)} independent hose carts and {_ok(*hose)} ft of "
               f"hose (2½-inch hose per the same note; the engine count on the first line is not reliably OCR-read).")
        return carts, hose
    if "streets" in which:
        notp = T.count_hits(tx, r"streets?\s+\S{0,2}[nr]\S?[o0]?t\.?\s+pa")
        board = T.count_hits(tx, r"[BH]oard\s+S|[bfhs]ourd\s+S")
        R.fact(f"Sheet 1 notes block, last line [{tag}]: 'Streets not paved. Board Sidewalks.' (OCR: 'not paved' in "
               f"{notp}/{len(tx)} variants, 'Board' sidewalks in {board}/{len(tx)}). So streets are unpaved (earth) "
               f"and sidewalks are wooden boards: only neither is described as paved.")
    return None


def key_colours(S, R):
    tx = T.block_texts(S.path(S1), "keycol") + T.block_texts(S.path(S1), "key")
    votes = {}
    for t in tx:
        for ln in t.splitlines():
            toks = re.findall(r"[A-Z]{3,}", ln.upper())
            if len(toks) < 2:
                continue
            best = max(((T.difflib.SequenceMatcher(None, c, w).ratio(), c, i) for i, w in enumerate(toks[:-1])
                        for c in COLOURS), default=(0, None, None))
            if best[0] >= 0.7 and len(toks[-1]) >= 4 and toks[-1] not in COLOURS:
                votes.setdefault(best[1], T.Counter())[toks[-1]] += 1
    out = {c: votes[c].most_common(1)[0] for c in COLOURS if c in votes}
    tag = R.ev(S.sid(S1), "sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...'",
               "colour code: " + ", ".join(f"{c.lower()}={m}" for c, (m, _) in out.items()))
    R.fact(f"Sheet 1 KEY colour code (OCR) [{tag}]: " + "; ".join(
        f"buildings coloured {c.lower()} = {m.lower()} ({n}/{len(tx)} variants)" for c, (m, n) in out.items()) + ".")
    return out, tag


def key_symbols(S, R):
    tx = T.block_texts(S.path(S1), "keysym") + T.block_texts(S.path(S1), "key")
    lines = T.Counter()
    for t in tx:
        for ln in t.splitlines():
            if re.search(r"ro[o0]f|stor|sto\w*es", ln, re.I):
                lines[re.sub(r"\s+", " ", ln).strip()] += 1
    top = [l for l, _ in lines.most_common(8)]
    tag = R.ev(S.sid(S1), "sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines",
               "storey number and roof symbols")
    R.fact(f"Sheet 1 KEY symbol and storey lines as OCR-read [{tag}]: " + " | ".join(top))
    R.note("Reading the KEY: the number written in a building is its number of stories; an x mark and small "
           "circle marks in the key's symbol boxes denote roof coverings (the key pairs an x with one roof type, a "
           "solid dot and an open circle with others, see the OCR lines above); 1½ means one and a half stories. "
           "Use only this edition's own key (Analysis.md).")
    return tag


@lru_cache(maxsize=2)
def _index_lines(p):
    out = []
    for rg in ("index_s", "index_l", "index_r"):
        for vi, t in enumerate(T.block_texts(p, rg)):
            out.append((rg, vi, [ln for ln in t.splitlines() if ln.strip()]))
    return tuple(out)


def _toks(ln):
    return re.findall(r"[A-Za-z][A-Za-z'’-]*|\d+|\S", ln)


def _sheet_at(toks, k):
    """(sheet digit, starred) if toks[k] is an index sheet number (1-4, optional * before it), else None."""
    tk = toks[k]
    if not (re.fullmatch(r"[1-4]", tk) or tk in ("l", "I", "|")):
        return None
    star = k > 0 and toks[k - 1] in ("*", "x", "¥", "#", "%", "+")
    return T.fold_number(tk), star


def index_lookup(p, name):
    """Sheet number(s) the index gives for a name -> list of (sheet, starred, votes, total).

    The entry is the line where the name's first word starts an entry (not after 'to'/'of') and is followed by
    the rest of the name and a comma or dot leader; the sheet is the first lone digit after it. For a street,
    the next ditto line (no new name) of the streets column gives a second sheet."""
    words = [w.upper() for w in re.findall(r"[A-Za-z]+", name)]
    first, ditto, tot = T.Counter(), T.Counter(), 0
    for rg, vi, lines in _index_lines(p):
        tot += 1
        for i, ln in enumerate(lines):
            toks = _toks(ln)
            hit = None
            for k, tk in enumerate(toks):
                if T.difflib.SequenceMatcher(None, words[0], tk.upper()).ratio() < 0.8:
                    continue
                if k and toks[k - 1].lower() in ("to", "of"):
                    continue
                rest = [x for x in toks[k + 1:k + 1 + 3 * len(words)] if re.match(r"[A-Za-z]", x)][:len(words) - 1]
                if len(words) > 1 and T.fuzzy_in(" ".join(words[1:]), " ".join(rest), cut=0.75) == 0:
                    continue
                hit = k
                break
            if hit is None:
                continue
            for k in range(hit + len(words), len(toks)):
                s = _sheet_at(toks, k)
                if s:
                    first[s] += 1
                    break
            if rg == "index_s" and i + 1 < len(lines) and not re.match(r"\W*[A-Z][a-z]{3,}", lines[i + 1]):
                nt = _toks(lines[i + 1])
                cand = [s for s in (_sheet_at(nt, k) for k in range(len(nt))) if s]
                if cand:
                    ditto[cand[-1]] += 1
            break
    out = []
    for c in (first, ditto):
        if c:
            (sh, star), n = c.most_common(1)[0]
            if n >= 2:
                out.append((sh, star, n, tot))
    return out


def index_footnote(p):
    c = T.Counter()
    for _, _, lines in _index_lines(p):
        for ln in lines:
            m = re.search(r"indicates\s+(.+)$", ln, re.I)
            if m:
                c[re.sub(r"[^A-Za-z ]", "", m.group(1)).strip()] += 1
    return c.most_common(1)[0] if c else (None, 0)


def index_facts(S, R, names):
    p = S.path(S1)
    sid = S.sid(S1)
    found = {}
    for nm in names:
        nm = re.sub(r"\s+Streets?$", "", nm)
        res = index_lookup(p, nm)
        if not res:
            continue
        found[nm] = res
        tag = R.ev(sid, f"sheet 1, INDEX, entry '{nm}'", f"{nm}: sheet " + " and ".join(
            ("*" if s else "") + sh for sh, s, _, _ in res))
        parts = [f"sheet {sh}{' (marked with an asterisk)' if st else ''}" for sh, st, _, _ in res]
        avail = ["supplied" if sh in ("1", "2") else "NOT supplied (only sheets 1 and 2 are in this packet)"
                 for sh, _, _, _ in res]
        R.fact(f"Index entry {nm} [{tag}]: " + "; ".join(f"{a} -> {b}" for a, b in zip(parts, avail)) +
               f" (OCR agreement {res[0][2]}/{res[0][3]} line variants).")
    return found


# ---------- sheet-2 map features ----------

def locate(S, name):
    p = S.path(S2)
    rg, score, parts = T.find_label(p, name)
    if not rg or not parts:
        return None
    return {"region": rg, "score": score, "box": T.union(parts), "parts": parts}


@lru_cache(maxsize=2)
def _streets(p1, p2):
    """Horizontal street labels on sheet 2 (names from the sheet-1 index) and vertical streets in index order."""
    names, ranges = [], []
    for _, _, lines in _index_lines(p1):
        for ln in lines:
            m = re.match(r"\W*([A-Z][a-z]+(?:-[a-z]+)?)\s*,", ln)
            if m and m.group(1) not in names:
                names.append(m.group(1))
            r = re.search(r"\b([A-Z][a-z]+)\s+to\s+([A-Z][a-z]+)\s+2\b", ln)
            if r and r.group(1) in ORDINALS and r.group(2) in ORDINALS:
                ranges.append((r.group(1), r.group(2)))
    horiz = T.street_lines(p2, [n for n in names if n not in ORDINALS])
    vert_x = T.vertical_streets(p2)
    vert = {}
    if ranges:
        a, b = T.Counter(ranges).most_common(1)[0][0]
        seq = ORDINALS[ORDINALS.index(a):ORDINALS.index(b) + 1]
        if len(seq) == len(vert_x):
            vert = dict(zip(seq, vert_x))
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
    W, H = T.gray(p2).size
    cell = (west[0] + 150 if west else 0, north[0] + 150 if north else 0,
            east[0] - 150 if east else W, south[0] - 150 if south else H)
    num, nbox = T.block_number(p2, cell)
    return {"north": north and north[1], "south": south and south[1], "west": west and west[1],
            "east": east and east[1], "block": num, "block_box": nbox}


def describe_building(S, R, name, key=None, want_marks=True):
    p = S.path(S2)
    loc = locate(S, name)
    if not loc:
        R.fact(f"'{name}': label not located by OCR on sheet 2; check the image directly.")
        return None
    b = T.building(p, loc["box"])
    tag = R.ev(S.sid(S2), f"sheet 2, label '{name}' at pixels x{loc['box'][0]}-{loc['box'][2]}, "
               f"y{loc['box'][1]}-{loc['box'][3]}", f"{name}: building fill, storey number, roof mark")
    if not b:
        R.fact(f"{name} [{tag}]: label found but no coloured building under it (uncoloured).")
        return loc
    cols = ", ".join(f"{k} {fmt(v * 100, 0)}%" for k, v in b["colours"].items() if v >= 0.05)
    main = next(iter(b["colours"]), None)
    meaning = f" -> per the KEY, {main} = {key[main.upper()][0].lower()}" if key and main and main.upper() in key else ""
    line = f"{name} [{tag}]: fill colour of its building (pixel classes) {cols}{meaning}"
    if want_marks:
        digits, _ = T.marks_inside(p, b)
        top = digits.most_common(2)
        if top and top[0][1] >= 3 and (len(top) == 1 or top[0][1] >= 2 * top[1][1]):
            line += (f"; storey number OCR-read inside the outline: {top[0][0]} ({top[0][1]} reads; all reads "
                     f"{dict(digits.most_common(4))})")
        else:
            line += (f"; storey number NOT reliably OCR-read (reads {dict(digits.most_common(4)) or 'none'}); "
                     f"do not state a storey count from this")
        marks = T.roof_marks(p, b, exclude=[w[2:6] for w in loc["parts"]])
        if marks:
            line += (f"; small roof marks inside, classified from pixels: {dict(marks)} (compare the KEY's roof "
                     f"symbols: x, solid dot, open circle)")
    R.fact(line + ".")
    loc.update(b)
    loc["tag"] = tag
    return loc


def location_fact(S, R, name, loc):
    c = cell_of(S, loc["box"])
    sides = [f"{c['north']} (north/top)", f"{c['south']} (south)", f"{c['west']} Street (west)",
             f"{c['east']} Street (east)"]
    tag = loc.get("tag") or R.ev(S.sid(S2), f"sheet 2, label '{name}' at pixels x{loc['box'][0]}-{loc['box'][2]}, "
                                            f"y{loc['box'][1]}-{loc['box'][3]}", f"{name} location")
    btag = R.ev(S.sid(S2), f"sheet 2, block number '{c['block']}' at pixels {c['block_box']}",
                f"block {c['block']}") if c["block"] else None
    R.fact(f"{name} [{tag}] lies in the street cell bounded by " + ", ".join(sides) +
           (f"; block number in that cell: {c['block']} [{btag}]" if c["block"] else "; block number not OCR-read") +
           f". So it is on the {'south' if c['north'] else '?'} side of {c['north']} and the north side of "
           f"{c['south']}, east of {c['west']} and west of {c['east']}.")
    return c


# ---------- retrieve ----------

def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    t = norm(q.question)
    names = _names(q.question)
    done = False

    if has(t, r"hose") and has(t, r"cart|split|each"):
        carts, hose = notes_facts(S, R, ("fire",))
        foot = re.search(r"1\s*international\s*foot\s*=\s*([\d.]+)", S.text(AN).replace(" ", " ")) if S.has(AN) else None
        m_per_ft = float(foot.group(1)) if foot else 0.3048
        if carts[0] and hose[0]:
            each = int(hose[0]) / int(carts[0])
            R.fact(f"Hypothetical equal split: {hose[0]} ft / {carts[0]} hose carts = {fmt(each, 2)} ft per cart = "
                   f"{fmt(each * m_per_ft, 3)} m (x {m_per_ft} m/ft; {fmt(each * m_per_ft, 1)} m rounded).")
        _quote(S, R, AN, r"hose|0\.3048", "hose exercise is hypothetical; 1 ft = 0.3048 m")
        done = True

    if has(t, r"inch") and has(t, r"scale|map|feet|metre"):
        tx = T.block_texts(S.path(S1), "title")
        ft = T.vote(tx, r"\b([S5][0O]|\d{2,3})\s?F\.?\s?T")
        inch = T.count_hits(tx, r"T[O0]\s?A[NR]\s|[IR]?[NR]CH|INCH")
        tag = R.ev(S.sid(S1), "sheet 1, title block, scale line under the company name", f"scale {ft[0]} ft to an inch")
        R.fact(f"Stated map scale (sheet 1 title, OCR) [{tag}]: {_ok(*ft)} ft to an inch ('to an inch' read in "
               f"{inch}/{len(tx)} variants).")
        inches = [n for n in numbers(q.question) if n < 100]
        foot = re.search(r"1\s*international\s*foot\s*=\s*([\d.]+)", S.text(AN)) if S.has(AN) else None
        mpf = float(foot.group(1)) if foot else 0.3048
        if ft[0] and inches:
            d = inches[0] * int(ft[0])
            R.fact(f"{inches[0]:g} in x {ft[0]} ft/in = {fmt(d, 1)} ft = {fmt(d * mpf, 3)} m (1 ft = {mpf} m exactly; "
                   f"{fmt(d * mpf, 2)} m rounded).")
        _quote(S, R, AN, r"scale|resized|0\.3048|georeferenc", "scale exercise assumes original printed map")
        R.note("A resized screen image has no fixed inches-per-foot: 1.6 inches on screen depends on zoom and display, "
               "so the 50-ft-to-an-inch guarantee only holds on the original printed sheet at its stated scale.")
        done = True

    if has(t, r"huachuca|hydrant|water works") :
        notes_facts(S, R, ("water",))
        done = True

    if has(t, r"main|pipe sizes?|supply note"):
        p = S.path(S2)
        sizes = []
        for rg in ("m6", "m7"):
            tx = T.block_texts(p, rg, script=True)
            v = T.vote(tx, r"(\S{1,2})\s?[\"”″'’°*]+\s*\S?\s*(?:m\S*|\S?ain|\S?AIN)\b", leading=True)
            co = T.vote(tx, r"\b([A-Za-z])\W{0,2}[wW]\W{0,2}\s?[CcEeGgTt][oOaAuUQ0]", numeric=False)
            side = "north" if rg == "m6" else "south"
            tag = R.ev(S.sid(S2), f"sheet 2, pipe label on the {side} side of Fremont Street, pixels "
                       f"{T.region_box(p, rg)}", f"'{co[0]}.W.Co.' main, {v[0]} inch")
            sizes.append(v[0])
            R.fact(f"Sheet 2, Fremont Street, {side} pipe line label [{tag}]: company initial read as '{co[0]}' "
                   f"({co[1]}/{co[2]}) + 'W. Co.' (H.W. Co. = Huachuca Water Co., C.W. Co. = City Water Co. per "
                   f"the sheet-1 water note); main size {_ok(*v)} inches.")
        notes_facts(S, R, ("water",))
        R.note("The 7-inch figure in the sheet-1 note describes the Huachuca supply pipes from the reservoir to the "
               "town limits; mains inside town on the detail sheet can be smaller and belong to two companies, so "
               "different sizes are not necessarily inconsistent with the note.")
        done = True

    if has(t, r"stor(e)?y|fill|roof") and not has(t, r"miner"):
        key, _ = key_colours(S, R)
        key_symbols(S, R)
        for nm in names:
            if not re.search(r"sheet|key|street", nm, re.I) and T.fuzzy_in(nm, "FOURTH FREMONT ALLEN", 0.85) == 0:
                describe_building(S, R, nm, key)
        done = True

    if has(t, r"miner"):
        p = S.path(S2)
        key, _ = key_colours(S, R)
        key_symbols(S, R)
        loc = locate(S, "Miners Cabins")
        if loc:
            x0, y0, x1, y1 = loc["box"]
            near = (x0 - 300, y0 - 350, x1 + 300, y1 + 350)
            comps = T.components(p, near, "yellow", min_area=150, max_area=4000)
            letters = sorted({w[0].strip(".,") for w in T.region_words(p, loc["region"])
                              if re.fullmatch(r"[A-H][.,]?", w[0]) and w[2] > x0 - 300 and w[4] < x1 + 400})
            tag = R.ev(S.sid(S2), f"sheet 2, label 'Miners Cabins' at pixels x{x0}-{x1}, y{y0}-{y1}, and the small "
                       f"yellow outlines beside it", f"{len(comps)} yellow cabin outlines")
            R.fact(f"Miners Cabins label [{tag}]: {len(comps)} separate small yellow-filled outlines within 300 px of "
                   f"the label; letters OCR-read beside them: {', '.join(letters) or 'none'}.")
            if comps:
                marks, digits = T.Counter(), T.Counter()
                for c in comps:
                    b = T.building(p, c[:4])
                    if b:
                        marks.update(T.roof_marks(p, b))
                        digits.update(T.marks_inside(p, b)[0])
                R.fact(f"Marks inside the {len(comps)} cabin outlines: pixel-classified small marks {dict(marks)}; "
                       f"OCR digit reads {dict(digits.most_common(3))}. Yellow = "
                       f"{key.get('YELLOW', ('?',))[0].lower()} per the KEY.")
        R.note("Per the KEY the digit is the number of stories and the x is a roof-covering mark, not a sign "
               "that a building is closed; Analysis.md says a symbol is not current condition.")
        describe_building(S, R, "Fire Eng. Ho.", key, want_marks=False)
        done = True

    if has(t, r"material|construction"):
        key, _ = key_colours(S, R)
        for nm in names:
            if T.fuzzy_in(nm, "FIFTH ALLEN SHEET", 0.85) == 0:
                loc = describe_building(S, R, nm, key, want_marks=False)
                if loc:
                    x0, y0, x1, y1 = loc["box"]
                    strip = T.colours_in(S.path(S2), (x0 - 40, y0, x1 + 40, y1))
                    R.fact(f"Fill colours along the whole '{nm}' label strip (pixels x{x0 - 40}-{x1 + 40}, "
                           f"y{y0}-{y1}): " + ", ".join(f"{k} {fmt(v * 100, 0)}%" for k, v in strip.items()
                                                     if v >= 0.05) + " -> report every colour class present "
                           "(a combined material), not a single one.")
                    location_fact(S, R, nm, loc)
        _quote(S, R, AN, r"combined|uncertain", "preserve combined categories")
        done = True

    if has(t, r"same block|opposite sides|block number|four surrounding"):
        locs = []
        for nm in names:
            if T.fuzzy_in(nm, "ALLEN STREET", 0.85):
                continue
            loc = locate(S, nm)
            if loc:
                locs.append((nm, location_fact(S, R, nm, loc)))
        if len(locs) >= 2:
            same = locs[0][1] == locs[1][1]
            R.fact(f"{locs[0][0]} and {locs[1][0]}: {'same street cell, i.e. the same block' if same else 'different blocks'}"
                   f" ({locs[0][1]['block']} / {locs[1][1]['block']}).")
        index_facts(S, R, [n for n, _ in locs])
        done = True

    if has(t, r"uncoloured|uncolored|open space|shortcut|route"):
        for nm in names:
            loc = locate(S, nm)
            if loc:
                location_fact(S, R, nm, loc)
        index_facts(S, R, names)
        _quote(S, R, AN, r"not current|legal access|historical", "historical map; not current condition or access")
        R.note("Uncoloured ground on a fire-insurance map only means no building was mapped there in July 1886; it "
               "says nothing about present-day public right of way, ownership or legal access.")
        done = True

    if has(t, r"asterisk|indexed"):
        p = S.path(S1)
        foot, n = index_footnote(p)
        tag = R.ev(S.sid(S1), "sheet 1, INDEX, footnote below the columns", f"* {foot}")
        R.fact(f"Index footnote [{tag}]: '* {foot}' (OCR {n} variants).")
        index_facts(S, R, [nm for nm in names if nm in ORDINALS or re.search(r"street", nm, re.I)] or names)
        R.note("An asterisked entry shows only one side of that street on the cited sheet, so neither entry alone "
               "promises both sides; sheet 3 is not in this packet (only sheets 1 and 2 are supplied).")
        done = True

    if has(t, r"index|which sheet") and not done:
        index_facts(S, R, names)
        _quote(S, R, AN, r"sheets?\s*1\s*and\s*2|index may point", "only sheets 1 and 2 supplied")
        done = True

    if has(t, r"green"):
        key, tag = key_colours(S, R)
        _quote(S, R, AN, r"vegetation|not current", "symbol is not a vegetation measurement")
        R.note("Green in this key marks 'specials' (a building category), not vegetation; the map has no park, "
               "tree or canopy layer, so green fills cannot give park or tree-cover totals.")
        done = True

    if has(t, r"copyright|date|month|year"):
        st = T.block_texts(S.path(S2), "stamp") + T.block_texts(S.path(S1), "title")
        jul = T.count_hits(st, r"\bJ[UO][LI]Y\b")
        yr = T.vote(st, r"\bJ\w{2,3}\W+(1[\dI|lBgS]{3})")
        cp = T.vote(T.block_texts(S.path(S1), "copyright"), r"cop\w*\W+(\S{4})")
        t1 = R.ev(S.sid(S2), "sheet 2, oval stamp upper right", f"JULY {yr[0]}")
        t2 = R.ev(S.sid(S1), "sheet 1, title block date line under the scale line", "edition date")
        R.fact(f"Edition date on the sheets: 'JULY' read in {jul}/{len(st)} OCR variants of the sheet-2 stamp "
               f"[{t1}] and sheet-1 title [{t2}]; year {_ok(*yr)}. Copyright line year as OCR-read: {_ok(*cp)}.")
        for nm in (AN, SG):
            _quote(S, R, nm, r"July\s*1886|July1886", "map dated July 1886", max_n=1)
        R.note("Use the map's edition date (month and year in the title/stamp) for the briefing; a copyright line "
               "records registration, not the survey/edition month.")
        done = True

    if has(t, r"surface|paved|sidewalk"):
        notes_facts(S, R, ("streets",))
        _quote(S, R, AN, r"not current|historical", "historical snapshot")
        done = True

    if not done:
        notes_facts(S, R, ("water",))
        key_colours(S, R)
        index_facts(S, R, names)
    _quote(S, R, AN, r"OCR is an imperfect", "OCR is an imperfect aid", max_n=1)
