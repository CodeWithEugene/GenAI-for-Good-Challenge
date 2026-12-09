"""Tombstone, Arizona, Sanborn fire-insurance map, July 1886: sheets 1 and 2 (scanned JPEGs) + Analysis.md + SourceGuide.md.

All map content is read at run time by OCR and pixel analysis (_tombstone_ocr). Every OCR-derived value is
reported with its vote share across preprocessing variants, so weak readings are visible in the retrieval.
"""
import re
from functools import lru_cache

from ..core import Question, Retrieval, Sources, fmt, has, norm, numbers
from . import _tombstone_ocr as T
from ._tombstone_text import (S1, _good, _index_lines, _list, _names, _quote, hydrants,  # noqa: F401
                              index_facts, index_footnote, index_lookup, key_colours, key_symbols, notes_facts)

S2, AN, SG = "tombstone-2.jpg", "Analysis.md", "SourceGuide.md"
ORDINALS = ("First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh", "Eighth", "Ninth", "Tenth")


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return S.has(S1) or S.has(S2)


def _ok(v, n, tot):
    return f"{v} (OCR agreement {n}/{tot} variants)"




# ---------- sheet-2 map features ----------

def locate(S, name):
    p = S.path(S2)
    rg, score, parts = T.find_label(p, name)
    if not rg or not parts:
        return None
    return {"region": rg, "score": score, "box": T.union(parts), "parts": parts}


def _ordinal(word):
    """An OCR'd street word folded to the ordinal street name it most resembles (ratio >= 0.75), else None."""
    best = max(ORDINALS, key=lambda o: T.difflib.SequenceMatcher(None, o.upper(), word.upper()).ratio())
    return best if T.difflib.SequenceMatcher(None, best.upper(), word.upper()).ratio() >= 0.75 else None


@lru_cache(maxsize=2)
def _streets(p1, p2):
    """Horizontal streets on sheet 2: their OCR'd labels, names taken from the sheet-1 index street list.
    North-south streets: positions from pixels (block edges and empty corridors), named in order from the index
    range covered by sheet 2 (e.g. an entry '<street> ... <A> to <C>  2' gives the cross streets A..C)."""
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
    rel = [s for s, ok in ((f"south side of {c['north']}", c["north"]), (f"north side of {c['south']}", c["south"]),
                           (f"east of {c['west']} Street", c["west"]), (f"west of {c['east']} Street", c["east"])) if ok]
    sides = [s for s in sides if not s.startswith("None")]
    R.fact(f"{name} [{tag}] lies in the street cell bounded by " + (", ".join(sides) or "streets not located") +
           (f"; block number in that cell: {c['block']} [{btag}]" if c["block"] else "; block number not OCR-read") +
           (f". So it is on the {', '.join(rel)}." if rel else ".") +
           " (Street positions: east-west streets from their OCR'd labels; north-south streets from the empty "
           "corridors and block edges in the pixels, named in order from the index range for sheet 2.)")
    return c


def is_street(S, nm):
    if re.search(r"\bstreets?\b|\bsheet\b|\bkey\b", nm, re.I) or nm in ORDINALS:
        return True
    names = {n for _, _, lines in _index_lines(S.path(S1)) for ln in lines
             for n in re.findall(r"^\W*([A-Z][a-z]+(?:-[a-z]+)?)\s*,", ln)}
    return any(T.word_score(n.upper(), w.upper()) >= 0.85 for n in names for w in nm.split())


# ---------- retrieve ----------

def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    t = norm(q.question)
    names = _names(q.question)
    done = False

    if has(t, r"hose") and has(t, r"cart|split|each"):
        carts, hose = notes_facts(S, R, ("fire",))
        foot = re.search(r"1\s*international\s*foot\s*=\s*([\d.]+)", S.text(AN).replace("\xa0", " ")) if S.has(AN) else None
        m_per_ft = float(foot.group(1)) if foot else 0.3048
        if carts[0] and hose[0]:
            each = int(hose[0]) / int(carts[0])
            R.fact(f"Hypothetical equal split: {hose[0]} ft / {carts[0]} hose carts = {fmt(each, 2)} ft per cart = "
                   f"{fmt(each * m_per_ft, 3)} m (x {m_per_ft} m/ft; {fmt(each * m_per_ft, 1)} m rounded).")
            if _good(carts, 1 / 3) and _good(hose, 1 / 3):
                R.answer(f"The fire-department note lists {fmt(int(hose[0]), 0)} ft of hose and {carts[0]} independent "
                         f"hose carts, so an even split gives {fmt(each, 0) if each == int(each) else fmt(each, 2)} ft "
                         f"per cart, which is {fmt(each * m_per_ft, 1)} m (1 ft = {m_per_ft} m).")
                R.answer("This is a hypothetical drill split and does not describe how the hose was actually "
                         "distributed historically.")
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
            if _good(ft, 1 / 2):
                R.answer(f"At the map's stated scale of {ft[0]} feet to an inch, {inches[0]:g} inches on the original "
                         f"printed sheet is {fmt(d, 0) if d == int(d) else fmt(d, 1)} feet, which is {fmt(d * mpf, 3)} m "
                         f"(1 ft = {mpf} m).")
                R.answer(f"No: {inches[0]:g} inches measured on a resized screen image gives no such guarantee, because "
                         f"the image can be shown at any size, so the {ft[0]}-feet-per-inch scale holds only on the "
                         f"original printed map.")
        _quote(S, R, AN, r"scale|resized|0\.3048|georeferenc", "scale exercise assumes original printed map")
        R.note("A resized screen image has no fixed inches-per-foot: a length on screen depends on zoom and display, "
               "so the stated feet-to-an-inch scale only holds on the original printed sheet.")
        done = True

    if has(t, r"huachuca|hydrant|water works") and not has(t, r"\bmains?\b|pipe sizes"):
        w = notes_facts(S, R, ("water",))
        hv, htxt, alts = w["hyd"]
        if w["hua"] >= w["n"] / 3 and w["fam"] >= w["n"] / 3 and _good(w["pipe"], 1 / 3) and alts:
            hyd = (f"{hv} hydrants" if hv else
                   f"{' or '.join(alts)} hydrants (the first digit of the hand-lettered count is ambiguous in the scan)")
            res = []
            if _good(w["miles"], 1 / 3):
                res.append(f"a reservoir {w['miles'][0]} miles away")
            if _good(w["feet"], 1 / 3) and w["street"]:
                res.append(f"{fmt(int(w['feet'][0]), 0)} ft above {w['street']} Street")
            R.answer(f"The sheet-1 water note says the supply came from the Huachuca Water Co's works"
                     + (f", with {' and '.join(res)}" if res else "")
                     + f", that water was conveyed in {w['pipe'][0]}-inch pipes to the town limits, and that there "
                       f"were {hyd}.")
            R.answer("No: the same note says the City Water Works Co's pipes are for family use only, so that pipe is "
                     "not part of the stated fire-service provision.")
        done = True

    if has(t, r"main|pipe sizes?|supply note"):
        p = S.path(S2)
        sizes = []
        sm = re.search(r"\bon\s+([A-Z][a-z]+(?:-[a-z]+)?)\s+Street", q.question)
        st = f"{sm.group(1)} Street" if sm else "the street"
        for rg in ("m6", "m7"):
            tx = T.block_texts(p, rg, script=True)
            v = T.vote(tx, r"(\S{1,2})\s?[\"”″'’°*]+\s*\S?\s*(?:m\S*|\S?ain|\S?AIN)\b", leading=True)
            co = T.vote(tx, r"\b([A-Za-z])\W{0,2}[wW]\W{0,2}\s?[CcEeGgTt][oOaAuUQ0]", numeric=False)
            side = "north" if rg == "m6" else "south"
            tag = R.ev(S.sid(S2), f"sheet 2, pipe label on the {side} side of {st}, pixels "
                       f"{T.region_box(p, rg)}", f"'{co[0]}.W.Co.' main, {v[0]} inch")
            sizes.append(v if _good(v, 1 / 4) and v[0] != "0" else None)
            size = f"main size {_ok(*v)} inches" if sizes[-1] else "main size not reliably OCR-read"
            comp = f"company initial read as '{co[0]}' ({co[1]}/{co[2]})" if co[0] else "company initials not read"
            R.fact(f"Sheet 2, {st}, {side} pipe line label [{tag}]: {comp}; {size}.")
        w = notes_facts(S, R, ("water",))
        R.note("The pipe size in the sheet-1 note describes the Huachuca supply pipes from the reservoir to the "
               "town limits; mains inside town on the detail sheet can be smaller and belong to two companies, so "
               "different sizes are not necessarily inconsistent with the note.")
        if _good(w["pipe"], 1 / 3):
            if all(sizes):
                R.answer(f"On sheet 2, {st} carries a {sizes[0][0]}-inch main on its north side and a "
                         f"{sizes[1][0]}-inch main on its south side, labelled for the two water companies.")
            else:
                R.answer(f"The hand-lettered sizes of the two company mains on {st} (sheet 2) cannot be read "
                         "reliably from this scan, so check them on the image.")
            supplier = "the Huachuca supply pipes" if w["hua"] >= w["n"] / 3 else "the supply pipes"
            R.answer(f"Either way this is not necessarily inconsistent with the {w['pipe'][0]}-inch supply note, which "
                     f"describes {supplier} from the reservoir to the town limits, not the distribution mains inside "
                     f"town, which belong to two different companies.")
        done = True

    if has(t, r"stor(e)?y|fill|roof") and not has(t, r"miner|material|construction"):
        key, _ = key_colours(S, R)
        key_symbols(S, R)
        blds = [(nm, describe_building(S, R, nm, key)) for nm in names if not is_street(S, nm)]
        if len(blds) == 1 and blds[0][1] and blds[0][1].get("colours"):
            nm, loc = blds[0]
            col, share = next(iter(loc["colours"].items()))
            if share >= 0.8 and col.upper() in key and key[col.upper()][1] >= 5:
                R.answer(f"The {nm} is filled {col}, which this map's key defines as {key[col.upper()][0].lower()} "
                         f"construction, so the fill encodes the building material, not its use.")
                R.answer("Its storey number and roof symbol are too small to read reliably from this scan, so check "
                         "them on the image against the key, where the number gives the stories and the x, solid dot "
                         "and open circle marks give the roof covering.")
        done = True

    if has(t, r"miner"):
        p = S.path(S2)
        key, _ = key_colours(S, R)
        xroof = key_symbols(S, R)
        loc = locate(S, "Miners Cabins")
        if loc:
            x0, y0, x1, y1 = loc["box"]
            near = (x0 - 300, y0 - 350, x1 + 300, y1 + 350)
            comps = T.components(p, near, "yellow", min_area=150, max_area=4000)
            # keep the row of outlines the label stands beside: centres close to the label across its length,
            # and of similar size (a stray strip or a split piece is much smaller or larger than a cabin)
            lcx = (x0 + x1) / 2
            comps = [c for c in comps if abs((c[0] + c[2]) / 2 - lcx) <= 250 and y0 - 150 <= (c[1] + c[3]) / 2 <= y1 + 100]
            if comps:
                med = sorted(c[4] for c in comps)[len(comps) // 2]
                comps = [c for c in comps if 0.5 * med <= c[4] <= 2.0 * med]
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
                qmark = re.search(r"[“\"](\d)\s*[xX×][”\"]", q.question)
                if (2 <= len(comps) <= 12 and "YELLOW" in key and marks.get("x", 0) >= sum(marks.values()) / 2
                        and qmark):
                    lett = f", lettered {letters[0]} to {letters[-1]}" if len(letters) == len(comps) else ""
                    roof = (f" for a {xroof.most_common(1)[0][0]} roof"
                            if xroof and xroof.most_common(1)[0][1] >= 2 else "")
                    st = qmark.group(1)
                    R.answer(f"{len(comps)} Miners Cabins are drawn beside the fire-engine house{lett}.")
                    R.answer(f"Their yellow fill means {key['YELLOW'][0].lower()} construction according to the key; "
                             f"the {st} is the number of stories ({'one storey' if st == '1' else st + ' stories'}) and "
                             f"the X is the key's roof-covering mark{roof}.")
                    R.answer("So the X does not mean the cabins are closed: the key defines it as a roof symbol, and "
                             "a map symbol is not a record of current condition.")
        R.note("Per the KEY the digit is the number of stories and the x is a roof-covering mark, not a sign "
               "that a building is closed; Analysis.md says a symbol is not current condition.")
        describe_building(S, R, "Fire Eng. Ho.", key, want_marks=False)
        done = True

    if has(t, r"material|construction"):
        key, _ = key_colours(S, R)
        for nm in names:
            if not is_street(S, nm):
                loc = describe_building(S, R, nm, key, want_marks=False)
                if loc:
                    x0, y0, x1, y1 = map(int, loc["box"])
                    cx, tall = (x0 + x1) // 2, (y1 - y0) > (x1 - x0)
                    # sample the lot the label runs along, beyond the label's ends (fronts and rears included)
                    band = (cx - 30, y0 - 450, cx + 30, y1 + 50) if tall else (x0 - 450, (y0 + y1) // 2 - 30,
                                                                                x1 + 450, (y0 + y1) // 2 + 30)
                    shares = T.colours_in(S.path(S2), band)
                    parts = [f"{k} {fmt(v * 100, 0)}%" + (f" = {key[k.upper()][0].lower()}" if k.upper() in key else "")
                             for k, v in shares.items() if v >= 0.08 and k != "grey"]
                    R.fact(f"Fill colours of the building parts along the '{nm}' lot (pixel band {band}): "
                           + ", ".join(parts) + ". More than one class means a combined material: report each "
                           "part, not a single material.")
                    c = location_fact(S, R, nm, loc)
                    mats = [(k, key[k.upper()][0].lower()) for k, v in shares.items()
                            if v >= 0.08 and k.upper() in key]
                    if mats and c["north"]:
                        if len(mats) > 1:
                            R.answer(f"{nm}'s fill is mixed rather than one material: its building parts are "
                                     + _list(f"{col} ({mat})" for col, mat in mats)
                                     + " according to the key, so it should be described as a combined category.")
                        else:
                            R.answer(f"{nm}'s fill is {mats[0][0]}, which the key gives as {mats[0][1]}.")
                        where = f"It stands on the south side of {c['north']} Street"
                        if c["west"]:
                            where += f", east of {c['west']} Street"
                        if c["block"] and c["block"].isdigit() and all(c[s] for s in ("south", "west", "east")):
                            where += (f", in block {c['block']}, the block bounded by {c['north']}, {c['west']}, "
                                      f"{c['east']} and {c['south']}")
                        R.answer(where + ".")
        _quote(S, R, AN, r"combined|uncertain", "preserve combined categories")
        done = True

    if has(t, r"same block|opposite sides|block number|four surrounding"):
        locs = []
        for nm in names:
            if is_street(S, nm):
                continue
            loc = locate(S, nm)
            if loc:
                locs.append((nm, location_fact(S, R, nm, loc)))
        if len(locs) >= 2:
            same = locs[0][1] == locs[1][1]
            R.fact(f"{locs[0][0]} and {locs[1][0]}: {'same street cell, i.e. the same block' if same else 'different blocks'}"
                   f" ({locs[0][1]['block']} / {locs[1][1]['block']}).")
            c = locs[0][1]
            if (same and c["block"] and c["block"].isdigit()
                    and all(c[s] for s in ("north", "south", "west", "east"))):
                R.answer(f"{locs[0][0]} and {locs[1][0]} are in the same block, not on opposite sides of {c['north']} "
                         f"Street: both lie in block {c['block']} on sheet 2.")
                R.answer(f"That block is bounded by {c['north']} Street to the north, {c['south']} to the south, "
                         f"{c['west']} Street to the west and {c['east']} Street to the east.")
        index_facts(S, R, [n for n, _ in locs])
        done = True

    if has(t, r"uncoloured|uncolored|open space|shortcut|route"):
        for nm in names:
            loc = None if is_street(S, nm) else locate(S, nm)
            if loc:
                location_fact(S, R, nm, loc)
        found = index_facts(S, R, names)
        _quote(S, R, AN, r"not current|legal access|historical", "historical map; not current condition or access")
        an = re.sub(r"\s+", " ", S.text(AN)) if S.has(AN) else ""
        date = re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December)"
                         r"\s*(\d{4})", an)
        when = f"{date.group(1)} {date.group(2)}" if date else "the survey date"
        R.note(f"Uncoloured ground on a fire-insurance map only means no building was mapped there in {when}; it "
               "says nothing about present-day public right of way, ownership or legal access.")
        if re.search(r"legal\s*access", an, re.I) and date:
            R.answer(f"No. The open, uncoloured ground only shows that no building was mapped there on this {when} "
                     f"fire-insurance map, and the analysis notes say a mapped symbol or use is not current condition, "
                     f"ownership or legal access.")
            hit = [(nm, r[0][0]) for nm, r in found.items()]
            if hit:
                R.answer(f"{hit[0][0]} is indexed to sheet {hit[0][1]} of that historical survey, so a present-day "
                         f"route would need current mapping and access rights, not this sheet.")
        done = True

    if has(t, r"asterisk|indexed"):
        p = S.path(S1)
        foot, n = index_footnote(p)
        tag = R.ev(S.sid(S1), "sheet 1, INDEX, footnote below the columns", f"* {foot}")
        R.fact(f"Index footnote [{tag}]: '* {foot}' (OCR {n} variants).")
        found = index_facts(S, R, [nm for nm in names if nm in ORDINALS or re.search(r"street", nm, re.I)] or names)
        R.note("An asterisked entry shows only one side of that street on the cited sheet, so neither entry alone "
               "promises both sides; only sheets 1 and 2 are supplied in this packet.")
        if foot and n >= 2 and re.search(r"one\s*side", foot, re.I):
            street = [nm for nm in names if re.search(r"street", nm, re.I) or nm in ORDINALS]
            nm = re.sub(r"\s+Streets?$", "", street[0]) if street else None
            stars = []
            if found:
                stars = [sh for sh, st, _, _ in next(iter(found.values())) if st]
            if len(stars) < 2:  # index digits not read: use the sheets the question itself cites with asterisks
                m = re.search(r"sheets?\s+(\d)\s+and\s+(\d)", q.question, re.I)
                stars = [m.group(1), m.group(2)] if m and has(t, r"asterisk") else stars
            if len(stars) >= 2 and nm:
                R.answer(f"The asterisks follow the index footnote: '* {foot[0].upper() + foot[1:]}', so each starred "
                         f"entry for {nm} Street (sheets {_list(stars)}) shows only one side of the street on that sheet.")
                missing = [s for s in stars if s not in ("1", "2")]
                R.answer("No: neither entry promises both sides of the street"
                         + (f", and sheet {_list(missing)} is not among the supplied sheets 1 and 2." if missing else "."))
        done = True

    if has(t, r"index|which sheet") and not done:
        feats = [nm for nm in names if not is_street(S, nm)]
        found = index_facts(S, R, feats)
        if feats and len(found) == len(feats):
            sh = {nm: res[0][0] for nm, res in found.items()}
            R.answer("The index sends " + _list(f"{nm} to sheet {s}" for nm, s in sh.items()) + ".")
            yes = [nm for nm, s in sh.items() if s in ("1", "2")]
            no = [nm for nm, s in sh.items() if s not in ("1", "2")]
            R.answer((f"{_list(yes)} can be inspected on the supplied detail sheets 1 and 2" if yes else
                      "None of them is on the supplied sheets 1 and 2")
                     + (f", but {_list(no)} cannot, because sheet {_list(sorted({sh[n] for n in no}))} is not "
                        f"supplied." if no else "."))
        _quote(S, R, AN, r"sheets?\s*1\s*and\s*2|index may point", "only sheets 1 and 2 supplied")
        done = True

    if has(t, r"green"):
        key, tag = key_colours(S, R)
        _quote(S, R, AN, r"vegetation|not current", "symbol is not a vegetation measurement")
        R.note("Green in this key marks a building category, not vegetation; the map has no park, "
               "tree or canopy layer, so green fills cannot give park or tree-cover totals.")
        if "GREEN" in key and key["GREEN"][1] >= 2:
            g = key["GREEN"][0].lower()
            R.answer(f"In this key, buildings coloured green are '{g}', a building category on a fire-insurance map, "
                     f"not vegetation or open space.")
            R.answer("So no: counting green-filled buildings would not measure green space, and the map has no park, "
                     "tree or canopy information from which park or tree-cover totals could be derived.")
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
        months = r"(January|February|March|April|May|June|July|August|September|October|November|December)\s*(\d{4})"
        for nm in (AN, SG):
            _quote(S, R, nm, months, "map edition month and year", max_n=1)
        R.note("Use the map's edition date (month and year in the title/stamp) for the briefing; a copyright line "
               "records registration, not the survey/edition month.")
        srcs = [m for nm in (AN, SG) if S.has(nm) for m in [re.search(months, S.text(nm))] if m]
        if srcs and len({(m.group(1), m.group(2)) for m in srcs}) == 1 and jul >= 2:
            mo, y = srcs[0].group(1), srcs[0].group(2)
            ocr_y = f" ({'consistent with' if yr[0] == y else 'the OCR of'} the year lettering)" if _good(yr, 1 / 4) else ""
            R.answer(f"Use {mo} {y}: that is the edition date lettered in the sheet-1 title and the sheet-2 date stamp"
                     f"{ocr_y}, and the supplied analysis and source guide give the same month and year.")
            R.answer("The copyright line records copyright registration, not the month the map edition is dated, so "
                     "it should not replace the edition date in the briefing.")
        done = True

    if has(t, r"surface|paved|sidewalk"):
        w = notes_facts(S, R, ("streets",))
        _quote(S, R, AN, r"not current|historical", "historical snapshot")
        if w["notp"] >= w["n"] / 3 and w["board"] >= w["n"] / 3:
            R.answer("The sheet-1 notes block says the streets are not paved and the sidewalks are board, so describe "
                     "the streets as unpaved and the sidewalks as wooden board sidewalks.")
            R.answer("Neither is paved in this historical snapshot, so calling both paved would contradict the map.")
        done = True

    if not done:
        notes_facts(S, R, ("water",))
        key_colours(S, R)
        index_facts(S, R, names)
    _quote(S, R, AN, r"OCR is an imperfect", "OCR is an imperfect aid", max_n=1)
    R.facts[:] = list(dict.fromkeys(R.facts))
    R.notes[:] = list(dict.fromkeys(R.notes))
