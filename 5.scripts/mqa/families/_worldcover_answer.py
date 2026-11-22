"""Composed final answers for WorldCover questions (R.answer). Every figure is recomputed from the cached
tables in _worldcover_data; a branch that cannot fully answer leaves no draft, so the model fallback runs."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

from shapely.geometry import box

from ..core import fmt, has, numbers
from . import _worldcover_data as D

NON_VEG = r"built|bare|snow|water"


def compose(c, fired, cmp: bool, green: bool) -> None:
    try:
        _compose(c, set(fired), cmp, green)
    except Exception:  # noqa: BLE001 - a composer bug must fall back to the model, never break retrieval
        c.R.answers.clear()


# ---------- small helpers ----------

def km(m2: float, nd: int = 1) -> str:
    return f"{fmt(m2 / 1e6, nd)} km²"


def pct(x: float) -> str:
    return f"{fmt(x, 2)}%"


def ver(r) -> str:
    return r["meta"]["version"].lower().replace(".", "")  # 'V2.0.0' -> 'v200'


def ed(r) -> str:
    return f"{r['meta']['year']} {ver(r)} map"


def stats(c, feat, r):
    tb = D.tab(r["path"], c.gjp, feat["i"])["in"]
    nd0 = int(r["meta"]["nodata"] or 0)
    valid = {k: v for k, v in tb.items() if k != nd0}
    return valid, sum(v[0] for v in valid.values()), sum(v[1] for v in valid.values())


def cname(c, k) -> str:
    return c.legend.get(k, f"code {k}")


def joined(items) -> str:
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def pn_has(c, pattern) -> str | None:
    p = c.doc("ProductNotes.txt")
    hit = D.quote(p, pattern, 1) if p else []
    return hit[0][1] if hit else None


def single_target(c):
    if len(c.targets) != 1 or not c.targets[0][1]:
        return None
    return c.targets[0][0], c.targets[0][1][-1]


def _meta(c) -> dict:
    p = c.doc("metadata.json")
    return json.loads(Path(p).read_text(encoding="utf-8")) if p else {}


# ---------- router ----------

def _compose(c, fired, cmp, green):
    t = c.t
    if cmp:
        st = single_target(c)
        if st and len(c.by_city[st[0]["i"]]) >= 2:
            eds = c.by_city[st[0]["i"]]
            _compare(c, st[0], eds[0], eds[-1])
        return
    doc = fired - {"green"}
    if len(doc) > 1:
        return
    if doc:
        DOC[doc.pop()](c)
        return
    if green:
        _green(c)
    elif has(t, r"additional .*tile|missing (piece|part)|which tile|\bgap\b"):
        _tile(c)
    elif has(t, r"rectangle|every cell|count every"):
        _rect(c)
    elif has(t, r"covered by|coverage|vector area") and not c.classes:
        _coverage(c)
    elif has(t, r"100 ?m|nominal|multipl"):
        _nominal(c)
    elif c.classes:
        _classes(c)


# ---------- edition comparison ----------

def _compare(c, feat, ra, rb):
    t, R, nd = c.t, c.R, c.nd
    ma, mb = ra["meta"], rb["meta"]
    ya, yb, city = ma["year"], mb["year"], feat["name"]
    xt = D.xtab(ra["path"], rb["path"], c.gjp, feat["i"])
    n, a = sum(v[0] for v in xt.values()), sum(v[1] for v in xt.values())
    codes = c.classes
    if has(t, r"\bfrom\b") and len(codes) >= 2:
        k1, k2 = codes[:2]
        cells, ar = xt.get((k1, k2), (0, 0.0))
        R.answer(f"On the aligned grids, {cells:,} cells inside the {city} boundary that are valid in both editions are "
                 f"labelled {cname(c, k1)} in the {ed(ra)} and {cname(c, k2)} in the {ed(rb)}, an area of {km(ar, nd)}.")
        if has(t, r"label|actual|real|claim") and pn_has(c, r"Different classification algorithms"):
            R.answer(f"This is a change of map label between two editions made with different classification algorithms, "
                     f"not verified conversion of {cname(c, k1)} to {cname(c, k2)} on the ground.")
        return
    if has(t, r"newly|stopped") and codes:
        k = codes[0]
        gain = sum(v[0] for (x, y), v in xt.items() if y == k and x != k)
        loss = sum(v[0] for (x, y), v in xt.items() if x == k and y != k)
        na = stats(c, feat, ra)[0].get(k, (0, 0.0))[0]
        nb = stats(c, feat, rb)[0].get(k, (0, 0.0))[0]
        L = cname(c, k)
        R.answer(f"Within the {city} boundary, {gain:,} cells valid in both editions are newly labelled {L} in the "
                 f"{ed(rb)} (another class in {ya}), and {loss:,} cells stopped being labelled {L} ({L} in {ya}, "
                 f"another class in {yb}).")
        R.answer(f"Their balance is {gain - loss:+,} cells, which {'matches exactly' if gain - loss == nb - na else 'does not match'}"
                 f" the net change in cells labelled {L}, from {na:,} in {ya} to {nb:,} in {yb} ({nb - na:+,}).")
        return
    if has(t, r"different label|changed label|across all classes"):
        ch = sum(v[0] for (x, y), v in xt.items() if x != y)
        ca = sum(v[1] for (x, y), v in xt.items() if x != y)
        R.answer(f"Of the {n:,} cells inside the {city} boundary that are valid in both editions, {ch:,} have a different "
                 f"label in the {ed(rb)} than in the {ed(ra)}, which is {pct(ch / n * 100)} of the jointly valid cells "
                 f"({pct(ca / a * 100)} by area).")
        return
    if has(t, r"resampl|cell-by-cell|be aligned"):
        if not (ma["transform"] == mb["transform"] and ma["shape"] == mb["shape"] and ma["crs"] == mb["crs"]):
            return
        tr, (h, w) = ma["transform"], ma["shape"]
        wins = _windows(c, (ra, rb))
        same_win = len(wins) == 2 and wins[0] == wins[1]
        win = f", cut from the same parent-tile window (col_off {wins[0][0]}, row_off {wins[0][1]})" if same_win else ""
        R.answer(f"No resampling is needed: {ra['name']} and {rb['name']} share CRS {ma['crs']}, the same {w:,} x {h:,} "
                 f"grid of 1/{round(1 / tr.a)}-degree cells and an identical transform{win}, so they are already "
                 f"cell-aligned for a cell-by-cell comparison.")
        R.answer(f"The algorithm change ({ma['tags'].get('algorithm_version')} for the {ya} {ver(ra)} edition, "
                 f"{mb['tags'].get('algorithm_version')} for the {yb} {ver(rb)} edition) does not prevent alignment; it "
                 f"means label differences can reflect the method as well as the landscape.")
        return
    if len(codes) != 1:
        return
    k = codes[0]
    aa = stats(c, feat, ra)[0].get(k, (0, 0.0))[1]
    bb = stats(c, feat, rb)[0].get(k, (0, 0.0))[1]
    d = bb - aa
    L = cname(c, k)
    if has(t, r"actual|real\b|really|fair to say|prove|genuine"):
        if not pn_has(c, r"Different classification algorithms"):
            return
        R.answer(f"No: the mapped {L} area within the {city} boundary is {km(aa, nd)} in the {ed(ra)} and {km(bb, nd)} in "
                 f"the {ed(rb)} (a difference of {km(abs(d), nd)}), but ProductNotes states that different classification "
                 f"algorithms were used for the two editions, so a change in map labels can reflect either the landscape "
                 f"or the method.")
        R.answer(f"The gap between the two map totals therefore does not show an actual {'gain' if d >= 0 else 'loss'} of "
                 f"{km(abs(d), nd)} of {L} in one year.")
        return
    if has(t, r"larger|smaller|increase|decrease|differ|how much|change|grow|grew|\bmore\b|\bless\b") and aa > 0:
        R.answer(f"The mapped {L} area within the {city} boundary is {km(bb, nd)} in the {ed(rb)} and {km(aa, nd)} in the "
                 f"{ed(ra)}, so the {yb} figure is {km(abs(d), nd)} {'larger' if d >= 0 else 'smaller'}, which is "
                 f"{pct(abs(d) / aa * 100)} of the older {ya} figure.")


def _windows(c, rs):
    p = c.doc("DERIVATION.json")
    if not p:
        return []
    der = {d["key"]: d for d in json.loads(Path(p).read_text(encoding="utf-8")).get("derivations", [])}
    out = []
    for r in rs:
        d = der.get(r["name"].rsplit(".", 1)[0])
        if d:
            out.append((d["window"]["col_off"], d["window"]["row_off"], d["window"]["width"], d["window"]["height"]))
    return out


# ---------- documentation questions ----------

def _a_inputquality(c):
    if not c.rasters or {r["meta"]["count"] for r in c.rasters} != {1}:
        return
    if not (pn_has(c, r"distinct InputQuality product") and pn_has(c, r"No InputQuality files")):
        return
    thr = [x for x in numbers(c.q.question) if 0 < x <= 100]
    level = f"{format(thr[0], 'g')}% confidence" if thr else "a confidence threshold"
    c.R.answer(f"No: the supplied WorldCover rasters are single-band categorical Map files that store only class codes, "
               f"with no per-cell confidence or probability values, so the cells cannot be filtered to {level}.")
    c.R.answer("According to ProductNotes, InputQuality is a separate product that counts Sentinel-1 and Sentinel-2 "
               "observations and the percentage of invalid Sentinel-2 observations, which describes the input data rather "
               "than class probabilities, and no InputQuality files are supplied.")


def _a_code_value(c):
    m = re.search(r"(?:value|code|labell?ed)\s+(\d+)|(\d+)\s+(?:value|code)", c.t)
    if not m or not pn_has(c, r"Codes identify classes"):
        return
    v = int(m.group(1) or m.group(2))
    name = c.legend.get(v)
    if not name:
        return
    lead = "No: " if has(c.t, r"chance|probab|percent|%|likel|confiden") else ""
    c.R.answer(f"{lead}value {v} is the class code for {name} in the raster legend (TIFF legend tag), so the cell is "
               f"mapped as {name}.")
    c.R.answer(f"Class codes identify categories; they are not probabilities or counts of objects, so {v} does not mean "
               f"a {v}% chance of anything.")


def _a_created(c):
    years = {int(y) for y in re.findall(r"\b(20\d\d)\b", c.t)}
    rs = [r for r in c.rasters if int(r["meta"]["tags"].get("creation_time", "0")[:4] or 0) in years]
    if not rs or not pn_has(c, r"creation timestamp"):
        return
    refs = {r["meta"]["year"] for r in rs}
    cys = {int(r["meta"]["tags"]["creation_time"][:4]) for r in rs}
    if len(refs) != 1 or len(cys) != 1:
        return
    ref, cy = refs.pop(), cys.pop()
    if ref == cy:
        return
    tg = rs[0]["meta"]["tags"]
    dates = joined(sorted({r["meta"]["tags"]["creation_time"][:10] for r in rs}))
    c.R.answer(f"No, {cy} is the wrong year for the slide: {cy} comes from the TIFF creation_time ({dates}), which "
               f"records when the file was produced, while the file's reference period is {tg.get('time_start', '')[:10]} "
               f"to {tg.get('time_end', '')[:10]} (ESA WorldCover {ref} {ver(rs[0])}), so the slide should say {ref}.")


def _a_boundary_date(c):
    m = _meta(c)
    yr = str(m.get("boundaryYearRepresented", ""))
    qy = re.findall(r"\b(20\d\d)\b", c.t)
    if not yr or not qy or yr in qy:
        return
    der = ""
    p = c.doc("DERIVATION.json")
    if p and yr in json.loads(Path(p).read_text(encoding="utf-8")).get("boundary_source", ""):
        der = f", and DERIVATION.json describes them as {yr} boundaries"
    names = joined([f["name"] for f in D.features(c.gjp)]) if c.gjp else ""
    c.R.answer(f"No: metadata.json gives boundaryYearRepresented = {yr}; the {qy[0]} build date ({m.get('buildDate')}) is "
               f"when the geoBoundaries release was built, not the year the boundaries represent{der}.")
    c.R.answer(f"They are {m.get('boundaryType')} units, which the metadata labels '{m.get('boundaryCanonical')}', and the "
               f"supplied subset contains {names}.")


def _a_population(c):
    if any(re.search(r"population|resident|inhabitant", c.S.text(n), re.I)
           for n in c.S.names() if n.lower().endswith((".txt", ".md", ".json"))):
        return
    props = joined(sorted({k for f in D.features(c.gjp) for k in f["props"]})) if c.gjp else "no attributes"
    park = has(c.t, r"park|walk")
    c.R.answer(f"No: none of the supplied files contains population or resident figures"
               f"{', park locations or a walking network' if park else ''}; the boundary features carry only {props}, "
               f"and the rasters hold land-cover class codes, so this cannot be calculated from the attached files.")
    if park and pn_has(c, r"urban parks") and not any(has(n, r"park") for n in c.legend.values()):
        c.R.answer("ProductNotes also says urban parks and sports grounds are not part of the Built-up class, and the "
                   "legend has no park class, so parks cannot be picked out of the map either.")
    st = single_target(c)
    if st and len(c.classes) == 1:
        feat, r = st
        tb, n, a = stats(c, feat, r)
        k = c.classes[0]
        c.R.answer(f"Only the area itself can be given: mapped {cname(c, k)} is {km(tb.get(k, (0, 0.0))[1], c.nd)} "
                   f"within the {feat['name']} boundary in the {ed(r)}.")


def _a_road(c):
    if not pn_has(c, r"Built-up includes buildings, roads"):
        return
    c.R.answer("No: Built-up cells are 10 m land-cover cells that combine buildings, roads and other constructed "
               "surfaces in one class, and the files contain no road centrelines or road class, so they give an area "
               "(km²), not a road-network length.")


def _a_label(c):
    st = single_target(c)
    s = pn_has(c, r"Tree cover includes")
    if not st or len(c.classes) != 1 or not s or not has(cname(c, c.classes[0]), r"tree"):
        return
    feat, r = st
    k = c.classes[0]
    tb, n, a = stats(c, feat, r)
    ar = tb.get(k, (0, 0.0))[1]
    m = re.search(r"at least (\d+)\s*%", s)
    by = _meta(c).get("boundaryYearRepresented")
    bnd = f"{by} {feat['name']}" if by else feat["name"]
    label = f"Mapped {cname(c, k)} class area, ESA WorldCover {r['meta']['year']} {ver(r)} (10 m), {bnd} boundary"
    if has(c.t, r"measured|okay label|canopy"):
        if not m:
            return
        c.R.answer(f"No: {cname(c, k)} is a map class for areas dominated by trees with at least {m.group(1)}% tree cover, "
                   f"where other surfaces can occur beneath the canopy, so its total is not a measured canopy area.")
        c.R.answer(f"Call it \"{label}\", which is {km(ar, c.nd)} within the {feat['name']} boundary.")
    elif has(c.t, r"can we|could we|use|defensible|suggest"):
        c.R.answer(f"Yes, as a historical map statistic: the {ed(r)} labels {km(ar, c.nd)} as {cname(c, k)} within the "
                   f"{bnd} boundary ({pct(ar / a * 100)} of the valid mapped area).")
        c.R.answer(f"A defensible label is \"{label}\", which does not present it as measured canopy, a tree count or a "
                   f"current survey.")


def _a_objects(c):
    st = single_target(c)
    if not st or len(c.classes) != 1 or not pn_has(c, r"individual-object counts"):
        return
    feat, r = st
    k = c.classes[0]
    cells, ar = stats(c, feat, r)[0].get(k, (0, 0.0))
    s = pn_has(c, r"Tree cover includes")
    m = re.search(r"at least (\d+)\s*%", s or "")
    c.R.answer(f"In the {ed(r)}, {cells:,} cells inside the {feat['name']} boundary are labelled {cname(c, k)}, covering "
               f"{km(ar, c.nd)}.")
    extra = (f", and a {cname(c, k)} cell only means tree cover of at least {m.group(1)}%, so one cell can contain many "
             f"trees or only part of one") if m and has(cname(c, k), r"tree") else ""
    c.R.answer(f"That is a count of 10 m map cells, not of individual objects: ProductNotes says class codes are not "
               f"individual-object counts{extra}.")


def _a_roof(c):
    st = single_target(c)
    if not st or len(c.classes) != 1 or not has(cname(c, c.classes[0]), r"built"):
        return
    if not pn_has(c, r"Built-up includes buildings, roads"):
        return
    feat, r = st
    k = c.classes[0]
    tb, n, a = stats(c, feat, r)
    ar = tb.get(k, (0, 0.0))[1]
    c.R.answer(f"No: the mapped Built-up area within the {feat['name']} boundary is {km(ar, c.nd)} ({pct(ar / a * 100)} "
               f"of the valid mapped area, {ed(r)}), but Built-up includes buildings, roads and other constructed "
               f"surfaces, so it measures constructed land cover, not available roof area.")
    c.R.answer("Use it only as a starting context figure; roof area would need building footprint or roof data, which "
               "these files do not contain.")


DOC = {"inputquality": _a_inputquality, "code_value": _a_code_value, "created": _a_created,
       "boundary_date": _a_boundary_date, "population": _a_population, "road": _a_road, "label": _a_label,
       "objects": _a_objects, "roof": _a_roof}


# ---------- statistics questions ----------

def _green(c):
    st = single_target(c)
    if not st:
        return
    feat, r = st
    tb, n, a = stats(c, feat, r)
    veg = [k for k in sorted(tb) if k in c.legend and not has(c.legend[k], NON_VEG)]
    crop = [k for k in veg if has(c.legend[k], r"crop")]
    nat = [k for k in veg if k not in crop]
    if len(crop) != 1 or not nat:
        return
    a_nat = sum(tb[k][1] for k in nat)
    a_crop = tb[crop[0]][1]
    parts = joined(f"{cname(c, k)} {km(tb[k][1], c.nd)}" for k in nat)
    c.R.answer(f"There is no single 'green' class: within the {feat['name']} boundary in the {ed(r)}, the natural "
               f"vegetation classes ({parts}) total {km(a_nat, c.nd)}, {pct(a_nat / a * 100)} of the {km(a, c.nd)} valid "
               f"mapped area including water.")
    c.R.answer(f"Counting {cname(c, crop[0])} (farms, {km(a_crop, c.nd)}) as well gives {km(a_nat + a_crop, c.nd)}, "
               f"{pct((a_nat + a_crop) / a * 100)}, so the figure should say whether farms are included.")


def _coverage(c):
    st = single_target(c)
    if not st:
        return
    feat, r = st
    cov = D.coverage(r["path"], feat)
    out = cov["total"] - cov["inside"]
    tail = (", so a figure for the whole municipality cannot come from this raster alone" if cov["pct"] < 99.99
            else ", so it covers the whole boundary")
    c.R.answer(f"{r['name']} covers {km(cov['inside'])} of the {km(cov['total'])} supplied {feat['name']} boundary, "
               f"which is {pct(cov['pct'])} by WGS84 geodesic vector area; the remaining {pct(100 - cov['pct'])} "
               f"({km(out)}) lies outside the raster{tail}.")


def _tile(c):
    st = single_target(c)
    if not st:
        return
    feat, r = st
    cov = D.coverage(r["path"], feat)
    rest, rb = cov["rest"], r["meta"]["bounds"]
    if rest.is_empty:
        return
    x0, y0, x1, y1 = rest.bounds
    sides = [s for s, out in (("south", y0 < rb[1] - 1e-9), ("north", y1 > rb[3] + 1e-9),
                              ("west", x0 < rb[0] - 1e-9), ("east", x1 > rb[2] + 1e-9)) if out]
    own, tiles = r["meta"]["tile"], []
    for la in range(math.floor(y0 / 3) * 3, math.ceil(y1 / 3) * 3, 3):
        for lo in range(math.floor(x0 / 3) * 3, math.ceil(x1 / 3) * 3, 3):
            name = D.tile_name(lo + 1.5, la + 1.5)
            if name != own and not rest.intersection(box(lo, la, lo + 3, la + 3)).is_empty:
                tiles.append((name, lo, la))
    if len(tiles) != 1 or not sides:
        return
    name, lo, la = tiles[0]

    def deg(v, pos, neg):
        return f"{abs(v)}°{pos if v >= 0 else neg}"
    span = f"{deg(lo, 'E', 'W')} to {deg(lo + 3, 'E', 'W')}, {deg(la, 'N', 'S')} to {deg(la + 3, 'N', 'S')}"
    c.R.answer(f"The missing part of {feat['name']} ({km(cov['total'] - cov['inside'])}, {pct(100 - cov['pct'])} of the "
               f"boundary) lies to the {joined(sides)} of the supplied {own} window, so on the same 3x3-degree grid the "
               f"additional 2021 tile needed is {name} ({span}).")
    asked = [d for d in re.findall(r"\b(south|north|east|west)\b", c.t) if d not in sides]
    if asked:
        c.R.answer(f"The gap is to the {joined(sides)}, not the {joined(sorted(set(asked)))}.")


def _rect(c):
    st = single_target(c)
    if not st:
        return
    feat, r = st
    tbs = D.tab(r["path"], c.gjp, feat["i"])
    nd0 = int(r["meta"]["nodata"] or 0)
    rn = sum(v[0] for k, v in tbs["rect"].items() if k != nd0)
    ra = sum(v[1] for k, v in tbs["rect"].items() if k != nd0)
    tb, n, a = stats(c, feat, r)
    if rn <= n:
        return
    c.R.answer(f"No: the TIFFs are rectangular native-grid crops without a municipal mask, so the {r['name']} rectangle "
               f"holds {rn:,} valid cells ({km(ra)}), while only {n:,} cells ({km(a)}) have their centres inside the "
               f"{feat['name']} boundary.")
    c.R.answer(f"Counting the whole rectangle would overstate the municipal total by {rn - n:,} cells ({km(ra - a)}); "
               f"select cells by the supplied boundary instead.")


def _nominal(c):
    st = single_target(c)
    if not st or len(c.classes) != 1:
        return
    feat, r = st
    k = c.classes[0]
    cells, ar = stats(c, feat, r)[0].get(k, (0, 0.0))
    if not cells:
        return
    nominal = cells * 100.0
    quoted = [x for x in numbers(c.q.question) if x != 100]
    claim = f"not roughly {format(quoted[0], 'g')} km²" if quoted else f"not {km(nominal, 2)}"
    c.R.answer(f"The {cname(c, k)} area should be {km(ar)}, {claim}: the {ed(r)} has {cells:,} {cname(c, k)} cells "
               f"inside the {feat['name']} boundary, and {cells:,} x 100 m² = {km(nominal, 2)}, but the cells are "
               f"1/{round(1 / r['meta']['transform'].a)}-degree cells whose WGS84 geodesic areas average about "
               f"{fmt(ar / cells, 1)} m² here.")
    c.R.answer(f"The 100 m² shortcut overstates the area by {km(nominal - ar)} ({fmt((nominal - ar) / ar * 100, 1)}%).")


def _classes(c):
    t, nd, codes = c.t, c.nd, c.classes
    if c.excl_water:
        st = single_target(c)
        if not st or len(codes) != 1 or codes[0] == c.water:
            return
        feat, r = st
        tb, n, a = stats(c, feat, r)
        ar, aw = tb.get(codes[0], (0, 0.0))[1], tb.get(c.water, (0, 0.0))[1]
        s1, s2 = ar / a * 100, ar / (a - aw) * 100
        differ = fmt(s1, 2) != fmt(s2, 2)
        c.R.answer(f"{'Yes, they differ' if differ else 'No, not at two-decimal precision'}: {cname(c, codes[0])} is "
                   f"{km(ar, nd)} within the {feat['name']} boundary in the {ed(r)}, which is {pct(s1)} of the "
                   f"{km(a, nd)} valid mapped area with water included and {pct(s2)} of the {km(a - aw, nd)} when the "
                   f"{km(aw, nd)} of {cname(c, c.water)} is excluded, a difference of {fmt(s2 - s1, 2)} percentage points.")
        return
    if len(codes) >= 2 and has(t, r"\bmean|defin|group|combin|together|\bsum\b"):
        st = single_target(c)
        if not st:
            return
        feat, r = st
        tb, n, a = stats(c, feat, r)
        ar = sum(tb.get(k, (0, 0.0))[1] for k in codes)
        m = re.search(r"[\"“]([^\"”]+)[\"”]", c.q.question)
        name = m.group(1) if m else "The requested group"
        c.R.answer(f"{name[0].upper() + name[1:]} ({joined(cname(c, k) for k in codes)}) covers {km(ar, nd)} within the "
                   f"{feat['name']} boundary in the {ed(r)}, which is {pct(ar / a * 100)} of the {km(a, nd)} valid mapped "
                   f"area including water.")
        return
    if len(c.targets) == 2 and len(codes) == 1:
        _two_cities(c, codes[0])
        return
    st = single_target(c)
    if not st or len(codes) > 3:
        return
    feat, r = st
    tb, n, a = stats(c, feat, r)
    cov = D.coverage(r["path"], feat)
    partial = cov["pct"] < 99.99
    where = f"the mapped part of {feat['name']} ({r['name']}, {r['meta']['year']} {ver(r)})" if partial else \
        f"the {feat['name']} boundary ({ed(r)})"
    yesno = has(t, r"^(does|do|is|are|has|have)\b|put zero|\bany\b")
    for i, k in enumerate(codes):
        cells, ar = tb.get(k, (0, 0.0))
        body = (f"{km(ar, nd)} ({cells:,} cells), which is {pct(ar / a * 100)} of the {km(a)} valid mapped area "
                f"including water")
        if yesno and i == 0:
            if cells:
                c.R.answer(f"Yes, {where} contains {cname(c, k)}: {body}, so the value is not zero.")
            else:
                c.R.answer(f"No, {where} contains no {cname(c, k)} cells, so the value is zero.")
        elif i == 0:
            c.R.answer(f"In {where}, {cname(c, k)} covers {body}.")
        else:
            c.R.answer(f"On the same basis, {cname(c, k)} covers {km(ar, nd)} ({cells:,} cells), {pct(ar / a * 100)}.")
    if partial:
        c.R.answer(f"These figures cover only the {pct(cov['pct'])} of the {feat['name']} boundary inside {r['name']}, "
                   f"not the whole municipality.")


def _two_cities(c, k):
    rows = []
    for feat, picked in c.targets:
        if not picked:
            return
        r = picked[-1]
        tb, n, a = stats(c, feat, r)
        ar = tb.get(k, (0, 0.0))[1]
        cov = D.coverage(r["path"], feat)
        rows.append((feat, r, ar, a, cov["pct"]))
    parts = [f"{pct(ar / a * 100)} in {'the ' + f['name'] + ' extract' if p < 99.99 else f['name']} "
             f"({km(ar, c.nd)} of {km(a, c.nd)}, {ed(r)})" for f, r, ar, a, p in rows]
    c.R.answer(f"Mapped {cname(c, k)} is {parts[0]} and {parts[1]}, as shares of each valid mapped area including water.")
    if has(c.t, r"prove|greener|whole"):
        partial = [(f, p) for f, r, ar, a, p in rows if p < 99.99]
        why = [f"the {f['name']} raster covers only {pct(p)} of its boundary" for f, p in partial]
        s = pn_has(c, r"Tree cover includes")
        m = re.search(r"at least (\d+)\s*%", s or "")
        if m and has(cname(c, k), r"tree"):
            why.append(f"{cname(c, k)} is a mapped class with at least {m.group(1)}% tree cover, not measured canopy or "
                       f"all greenery")
        if why:
            c.R.answer(f"This does not prove which whole city is greener, because {joined(why)}.")
