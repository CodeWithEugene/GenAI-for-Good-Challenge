"""Sheet-1 printed text readers for the Tombstone sheets: notes block, KEY and INDEX (split from tombstone)."""
import re
from functools import lru_cache

from . import _tombstone_ocr as T

S1 = "tombstone-1.jpg"
COLOURS = ("YELLOW", "RED", "BLUE", "GREY", "BROWN", "GREEN")  # colour vocabulary to match OCR tokens against


def _ok(v, n, tot):
    return f"{v} (OCR agreement {n}/{tot} variants)"


HYD = r"(\S{1,3})\s+(?:[HA]\w*[dt]\w*a\w*t\w*s?\b|Hyd)"


def hydrants(p, tx):
    """Hydrant count -> (value or None, description).

    Block-OCR readings of the number before 'Hydrants' are voted; a second, independent reading comes from a
    digits-only OCR of that number's own box at 3-4x. A value is stated only when the crop's top reading is one
    of the two leading block readings; otherwise both leading readings are reported with their counts."""
    c = T.Counter()
    for t in tx:
        m = re.search(HYD, t, re.I | re.M)
        if m:
            v = T.fold_number(m.group(1))
            if re.fullmatch(r"\d{1,3}", v):
                c[v] += 1
    if not c:
        return None, "hydrant count not OCR-read", []
    top2 = c.most_common(2)
    boxes = T.token_boxes(p, "notes", r"^[HA]\w*[dt]\w*a|^Hy")
    crop, rep = T.Counter(), None
    if boxes:
        box = sorted(boxes, key=lambda b: b[0])[len(boxes) // 2]
        crop = T.digit_crop_votes(p, box)
        rep = T.repeated_glyph(p, box)
    reads = ", ".join(f"{v} ({n} of {sum(c.values())})" for v, n in top2)
    ctop = crop.most_common(1)[0] if crop else None
    # tie-break between look-alike readings: the writer's two digits are the same glyph (correlation of the halves)
    twin = [v for v, _ in top2 if len(v) == 2 and v[0] == v[1]]
    if rep is not None and rep >= 0.7 and len(twin) == 1 and len(top2) == 2 and not (
            ctop and ctop[1] >= 3 and ctop[0] in dict(top2)):
        return twin[0], (f"{twin[0]} hydrants (block-OCR readings {reads}; the two hand-lettered digits are the same "
                         f"glyph, correlation {rep:.2f})"), [twin[0]]
    if ctop and ctop[1] >= 3 and ctop[0] in dict(top2):
        return ctop[0], (f"{ctop[0]} hydrants (block-OCR readings {reads}; digits-only crop of the number reads "
                         f"{ctop[0]} in {ctop[1]} of {sum(crop.values())})"), [ctop[0]]
    return None, (f"hydrant count uncertain from OCR: leading readings {reads}; digits-only crop readings "
                  f"{dict(crop.most_common(3)) or 'none'}. State both possibilities, do not pick one"), \
        [v for v, _ in top2]


def notes_facts(S, R, which):
    p = S.path(S1)
    tx = T.block_texts(p, "notes", script=True)
    sid = S.sid(S1)
    tag = R.ev(sid, "sheet 1, upper right notes block (Population, Water Facilities, Fire Department)",
               "water facilities, fire department and street notes")
    vals = {}
    if "water" in which:
        miles = T.vote(tx, r"(\S{1,3})\s+\S*[mnj]\S*[il]\S*es\b")
        feet = T.vote(tx, r"&\s+(\S{3,6})\s+\S*(?:ab|ah|wh|ch|th)\S*[ov]\S*e")
        pipe = T.vote(tx, r"(\d)\W{0,2}\s*[PTF]\w{0,3}es\s+t", leading=True)
        hyd = hydrants(p, tx)
        hua = T.count_hits(tx, r"hu?[ai]?\w?ach\w*ca|hu.chuca")
        fam = T.count_hits(tx, r"fam|tamily|tantly|ranily|tasmily")
        # the street the reservoir height is measured from: OCR'd word, matched to the index's street names
        above = T.vote(tx, r"&\s+\S{3,6}\s+\S*(?:ab|ah|wh|ch|th)\S*[ov]\S*e\W+([A-Za-z]{3,8})", numeric=False)
        names = {n for _, _, lines in _index_lines(p) for ln in lines
                 for n in re.findall(r"^\W*([A-Z][a-z]+(?:-[a-z]+)?)\s*,", ln)}
        street = max(names, key=lambda n: T.word_score(n.upper(), above[0]), default=None) if above[0] else None
        if street and T.word_score(street.upper(), above[0]) < 0.6:
            street = None
        R.fact(f"Sheet 1 'Water Facilities' note, OCR of the hand lettering [{tag}]: water from the Huachuca Water "
               f"Co's works (name read in {hua}/{len(tx)} variants); reservoir {_ok(*miles)} miles away and "
               f"{_ok(*feet)} ft above {street + ' Street' if street else 'a street (name not read)'}; water conveyed in {_ok(*pipe)}-inch pipes to the town limits; "
               f"hydrants: {hyd[1]}.")
        R.fact(f"Same note, separate sentence: the City Water Works Co's pipes are 'for family use only' "
               f"(read in {fam}/{len(tx)} variants) [{tag}]. So the stated fire-service supply (pipes, hydrants) is "
               f"the Huachuca Water Co's system; the City Water Works pipe is described as domestic supply, not "
               f"part of that fire provision.")
        vals = {"street": street, "miles": miles, "feet": feet, "pipe": pipe, "hyd": hyd, "hua": hua, "fam": fam, "n": len(tx)}
    if "fire" in which:
        carts = T.vote(tx, r"^\W*(\S{1,2})\s+.{0,30}?[HFA]l?[o0]se\s*[CG]", leading=True)
        hose = T.vote(tx, r"[CG]\w{0,3}[rt]\w{0,2}s\W+(\S{4,5})\s")
        R.fact(f"Sheet 1 'Fire Department' note [{tag}]: {_ok(*carts)} independent hose carts and {_ok(*hose)} ft of "
               f"hose (2½-inch hose per the same note; the engine count on the first line is not reliably OCR-read).")
        return carts, hose
    if "streets" in which:
        notp = T.count_hits(tx, r"streets?\s+\S{0,2}[nr]\S?[o0]?t\.?\s+pa")
        board = T.count_hits(tx, r"[BH]oard\s+S|[bfhs]ourd\s+S")
        R.fact(f"Sheet 1 notes block, last line [{tag}]: streets not paved, board sidewalks (OCR: 'not paved' in "
               f"{notp}/{len(tx)} variants, 'Board' sidewalks in {board}/{len(tx)}). So streets are unpaved (earth) "
               f"and sidewalks are wooden boards: neither is described as paved.")
        vals = {"notp": notp, "board": board, "n": len(tx)}
    return vals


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
    # roof-type words the OCR actually read next to the x mark (used by composed answers only when read)
    xroof = T.Counter(m.group(1).lower() for t in tx for m in re.finditer(r"\b(shingle|composi\w*|slate)\b", t, re.I))
    R.note("Reading the KEY: the number written in a building is its number of stories; an x mark and small "
           "circle marks in the key's symbol boxes denote roof coverings (the key pairs an x with one roof type, a "
           "solid dot and an open circle with others, see the OCR lines above); 1½ means one and a half stories. "
           "Use only this edition's own key (Analysis.md).")
    return xroof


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




# ---------- question and guide-text helpers (moved from tombstone) ----------

STOP = {"For", "The", "Near", "Find", "Can", "Could", "What", "Which", "Are", "Is", "Give", "Please", "Suppose",
        "How", "Would", "Does", "Do", "I", "If", "On", "In", "Of", "And", "Is", "Quick", "Someone", "Using"}


def _good(v, frac):
    """An OCR vote (value, votes, variants) that has a value agreed by at least frac of the variants."""
    return bool(v and v[0] and v[2] and v[1] >= frac * v[2])


def _list(items):
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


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
        k = re.sub(r"[^a-z ]", "", n.lower()).strip()
        if len(n) > 2 and k and not any(s == k or s.startswith(k + " ") or k.startswith(s + " ") for s in seen):
            seen.add(k)
            res.append(n)
    return res
