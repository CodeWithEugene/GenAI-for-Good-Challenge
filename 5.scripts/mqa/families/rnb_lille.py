"""RNB (Référentiel National des Bâtiments) building extract, Lille cohort.

Files: Records.json (native list objects), BuildingDetails.json (detail objects, adds plots),
Buildings.geojson (same geometry as a FeatureCollection), Collection.json (acquisition scope),
SourceGuide.txt (field meanings). Areas and distances are planar in EPSG:2154 metres on the
unchanged source geometry (holes excluded). Handlers fire on question wording; every value is
read from the files and every parameter (IDs, addresses, thresholds, prices) from the question.
"""
from __future__ import annotations

import json
import re

from ..core import Question, Retrieval, Sources, fmt, has, norm
from . import _rnb_lille_links as links
from shapely.geometry import Polygon

from ._rnb_lille_data import COL, DET, GEO, GUIDE, REC, area_ev, guide_sentences, ids_in, load, m2

PCT = r"(\d+(?:\.\d+)?)\s*%"


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return S.has(DET) or (S.has(GEO) and S.has(REC) and S.has(COL))


class Ctx:
    """Data plus evidence helpers for one question."""

    def __init__(self, q, S, R):
        self.q, self.S, self.R, self.t = q, S, R, norm(q.question)
        self.D = load(S)
        self.B = self.D["blds"]
        self.ids = ids_in(q.question, self.B)
        self.rec = REC if S.has(REC) else DET
        self.authors = []

    def say(self, who, text):
        """Compose a sentence of the final answer; who names the handler (one handler per answer)."""
        self.authors.append(who)
        self.R.answer(text)

    def ev(self, name, loc, claim):
        if not self.S.has(name):
            name = self.rec
        return self.R.ev(self.S.sid(name), loc, claim)

    def guide(self, *pats, prefix=""):
        """Add the first SourceGuide sentence matching all regexes as a note."""
        for i, j, s in guide_sentences(self.S):
            if all(re.search(p, s, re.I) for p in pats):
                tag = self.R.ev(self.S.sid(GUIDE), f"paragraph {i}, sentence {j}", f'"{s}"')
                self.R.note(f"{prefix}SourceGuide.txt says: \"{s}\" [{tag}]")
                return True
        return False

    def polys(self):
        return [b for b in self.B.values() if b["poly"]]

    def area_txt(self, b):
        return f"{fmt(b['area'])} m² (unrounded {b['area']:.4f})"


def join_ids(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def tally(c, n):
    """'true for all 100' or 'X for 60, Y for 40' from a Counter of field values."""
    v = lambda x: str(x).lower() if isinstance(x, bool) else f"'{x}'"
    if len(c) == 1:
        return f"{v(next(iter(c)))} for all {n}"
    return ", ".join(f"{v(k)} for {m}" for k, m in c.most_common())


# ---------- snapshot, scope, status ----------

def h_snapshot(K):
    D, B = K.D, K.B
    n, ids = D["n_rec"] or D["n_det"], D["rec_ids"] or D["det_ids"]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    pts = [b for b in B.values() if not b["poly"]]
    polys = K.polys()
    e = K.ev(K.rec, f"all {n} objects, field rnb_id", f"{n} building objects, {len(set(ids))} distinct rnb_id")
    K.R.fact(f"The extract has {n} building records in {K.rec} with {len(set(ids))} distinct RNB IDs; "
             + (f"repeated IDs: {', '.join(dup)}" if dup else "no RNB ID repeats") + f" [{e}].")
    t = K.q.question
    q_ids, q_pts = has(t, r"how many building records|repeat|duplicate"), has(t, r"only a point|point-only|need an outline")
    q_pct = has(t, r"polygon-footprint total|left out\b|percentage of the supplied buildings")
    other = [f"{nm} has {c} objects" for nm, c in ((DET, D["n_det"]), (GEO, D["n_feat"])) if K.S.has(nm)]
    same = set(D["det_ids"]) == set(ids) and (not D["feat_ids"] or set(D["feat_ids"]) == set(ids))
    if other:
        K.R.fact("; ".join(other) + (" with the same set of RNB IDs (one record per building in each file)." if same
                                     else " (ID sets differ between files)."))
    if q_ids and other and same:
        for nm, loc, xs in ((DET, "all objects, field rnb_id", D["det_ids"]), (GEO, "features[].id", D["feat_ids"])):
            if K.S.has(nm):
                K.ev(nm, loc, f"{len(xs)} objects, {len(set(xs))} distinct RNB IDs, the same set as in {K.rec}")
    if q_ids and not (q_pts or q_pct):
        K.say("snap", f"The extract has {n} building records in {K.rec}, with {len(set(ids))} distinct RNB IDs, so "
              + (f"some RNB IDs repeat: {join_ids(dup)}." if dup else "no RNB ID repeats.")
              + (" BuildingDetails.json and Buildings.geojson hold the same set of RNB IDs." if other and same else ""))
        return  # shape-type evidence would support nothing in this answer)
    e2 = K.ev(GEO, "geometry.type of every feature", f"{len(polys)} polygon shapes, {len(pts)} Point shapes")
    K.R.fact(f"Shape types: {len(polys)} of {n} buildings have a Polygon/MultiPolygon shape = {fmt(len(polys) / n * 100)}% "
             f"can enter a polygon-footprint total; {len(pts)} would be left out = {fmt(len(pts) / n * 100)}% [{e2}].")
    for b in pts:
        e3 = K.ev(GEO, f"feature id={b['id']}, geometry", f"{b['id']} shape is a {b['stype']}")
        K.R.fact(f"{b['id']}: shape is only a {b['stype']} (lon {b['lonlat'][0]}, lat {b['lonlat'][1]}), same as its point "
                 f"marker; it has no outline, so its footprint cannot be measured and needs an outline [{e3}].")
    K.guide(r"shape is its representative geometry")
    if q_ids:
        K.say("snap", f"The extract has {n} building records in {K.rec}, with {len(set(ids))} distinct RNB IDs, so "
              + (f"some RNB IDs repeat: {join_ids(dup)}." if dup else "no RNB ID repeats.")
              + (" BuildingDetails.json and Buildings.geojson hold the same set of RNB IDs." if other and same else ""))
    if q_pts:
        K.say("snap", f"{len(pts)} of the {n} records have a shape that is only a Point and still need an outline before their "
              f"footprints can be measured: {join_ids(b['id'] for b in pts)}." if pts else
              f"None of the {n} records has a Point-only shape; all have polygon outlines.")
    if q_pct:
        K.say("snap", f"{len(polys)} of the {n} supplied buildings ({fmt(len(polys) / n * 100)}%) have a Polygon or MultiPolygon "
              f"shape and can be included in a polygon-footprint total; {len(pts)} ({fmt(len(pts) / n * 100)}%) would be left out"
              + (f" because their shape is only a Point ({join_ids(b['id'] for b in pts)})." if pts else "."))


def h_collection(K):
    if not K.S.has(COL):
        return
    c = json.loads(K.S.text(COL))
    cf = c.get("city_filter", {})
    sid = K.S.sid(COL)
    e = K.R.ev(sid, "city_complete, random_sample, continuation_available",
               f"city_complete={c.get('city_complete')}, random_sample={c.get('random_sample')}")
    e2 = K.R.ev(sid, "selection_method", str(c.get("selection_method", ""))[:88])
    n = K.D["n_rec"] or K.D["n_det"]
    verdict = "No" if c.get("city_complete") is False else "Possibly"
    K.R.fact(f"{verdict}: Collection.json records city_complete = {c.get('city_complete')}, random_sample = "
             f"{c.get('random_sample')}, continuation_available = {c.get('continuation_available')} [{e}].")
    K.R.fact(f"Selection method: \"{c.get('selection_method')}\" [{e2}]. The extract holds {n} buildings filtered on "
             f"INSEE code {cf.get('insee_code')} ({cf.get('city_name')}), acquired {c.get('acquired_date')}.")
    K.R.note("So the download supports a label such as 'first {} RNB records returned by the API for {} (INSEE {}), "
             "acquired {}; not complete, not a random sample'; it does not support 'all buildings in {}' and is not "
             "statistically representative of the city.".format(n, cf.get("city_name"), cf.get("insee_code"),
                                                                 c.get("acquired_date"), cf.get("city_name")))
    if c.get("city_complete") is False:
        lo = lambda x: str(x).lower()
        K.say("col", f"No: Collection.json records city_complete = {lo(c.get('city_complete'))} and random_sample = "
              f"{lo(c.get('random_sample'))} (continuation_available = {lo(c.get('continuation_available'))}), and its selection "
              f"method is \"{str(c.get('selection_method', '')).rstrip('.')}\".")
        K.say("col", f"It supports only a label such as \"the first {n} RNB buildings returned for {cf.get('city_name')} "
              f"(INSEE {cf.get('insee_code')}), acquired {c.get('acquired_date')}\", not \"all buildings in {cf.get('city_name')}\" "
              "and not a representative sample of the city.")


def h_status(K):
    from collections import Counter
    B = K.B.values()
    act, st = Counter(b["rec"].get("is_active") for b in B), Counter(b["rec"].get("status") for b in B)
    e = K.ev(K.rec, "all objects, fields is_active and status", f"is_active {tally(act, len(K.B))}; status {tally(st, len(K.B))}")
    K.R.fact(f"In the {len(K.B)} records: is_active values {dict(act)}; status values {dict(st)} [{e}].")
    g = K.guide(r"is_active")
    K.guide(r"No height|occupancy")
    if g and has(K.q.question, r"occupied|occupancy"):
        K.say("status", "No: SourceGuide.txt says is_active concerns the RNB identifier and status describes the building's "
              "physical state, and the package adds no occupancy data, so is_active cannot be read as currently occupied.")
        K.say("status", f"In these {len(K.B)} records, is_active is {tally(act, len(K.B))} and status is "
              f"{tally(st, len(K.B))}.")
    K.R.note("So is_active cannot be read as 'currently occupied': it concerns whether the RNB identifier is active, "
             "status is the physical state (e.g. constructed), and the package contains no occupancy data.")


# ---------- footprints ----------

def h_footprints(K):
    polys, n = K.polys(), len(K.B)
    if not polys:
        return
    tot = sum(b["area"] for b in polys)
    big = sorted(polys, key=lambda b: -b["area"])
    K.R.fact(f"Largest measurable footprint: {big[0]['id']} = {K.area_txt(big[0])} [{area_ev(K, big[0])}]; next "
             + "; ".join(f"{b['id']} {fmt(b['area'])} m²" for b in big[1:3]) + ".")
    e = K.ev(GEO, "geometry of all Polygon/MultiPolygon features", f"{len(polys)} polygon footprints, total {fmt(tot)} m²")
    K.R.fact(f"Measurable (polygon) footprints: {len(polys)} of {n} buildings; {n - len(polys)} Point-only shapes have no "
             f"area and are excluded, not counted as zero [{e}].")
    K.R.fact(f"Total measurable footprint (holes excluded) = {fmt(tot)} m² (unrounded {tot:.4f}) = {fmt(tot / 1e4, 5)} ha.")
    K.R.fact(f"Mean footprint over the {len(polys)} polygon buildings = {fmt(tot)} / {len(polys)} = {fmt(tot / len(polys))} m² "
             f"(denominator {len(polys)}; dividing by all {n} would give {fmt(tot / n)} m², which wrongly treats missing "
             "outlines as zero).")
    holed = [b for b in polys if b["holes"]]
    if holed:
        K.R.note("Interior holes are excluded from areas: " + "; ".join(
            f"{b['id']} has {b['holes']} hole(s) of {fmt(b['filled'] - b['area'])} m²" for b in holed) + ".")
    K.R.note("Areas: source WGS84 shapes projected unchanged to EPSG:2154 (Lambert-93, metres), planar area.")
    t, k = K.q.question, n - len(polys)
    if has(t, r"largest|biggest"):
        K.say("foot", f"{big[0]['id']} has the largest measurable footprint, {m2(big[0]['area'])} (planar area of its "
              "supplied polygon in EPSG:2154, holes excluded).")
    if has(t, r"average|(?<!i )\bmean\b"):
        K.say("foot", f"The mean footprint over the {len(polys)} buildings with a polygon is {fmt(tot)} m² / {len(polys)} = "
              f"{m2(tot / len(polys))}; the denominator is {len(polys)}"
              + (f", and the {k} Point-only records are excluded rather than counted as zero." if k else "."))
    if has(t, r"add up|hectare|\btotal\b"):
        K.say("foot", f"The {len(polys)} measurable polygon footprints add up to {m2(tot)} = {fmt(tot / 1e4, 5)} ha in "
              "EPSG:2154, with interior holes excluded"
              + (f"; the {k} Point-only records have no area and are not included." if k else "."))


def h_hole(K):
    for i in K.ids:
        b = K.B[i]
        if not b["poly"]:
            continue
        e = area_ev(K, b)
        K.R.fact(f"{i}: footprint with hole excluded = {K.area_txt(b)}; outline with hole filled = {fmt(b['filled'], 3)} m²; "
                 f"filling the {b['holes']} interior hole(s) would overstate the footprint by {fmt(b['filled'] - b['area'])} m² "
                 f"(unrounded {b['filled'] - b['area']:.4f}) [{e}].")
        if b["holes"]:
            multi = b["g93"].geom_type == "MultiPolygon"
            for pi, p in enumerate(b["g93"].geoms if multi else [b["g93"]]):
                for ri, ring in enumerate(p.interiors, 1):  # GeoJSON: ring 0 is the exterior, 1+ are holes
                    K.ev(GEO, f"feature id={i}, geometry.coordinates{f'[{pi}]' if multi else ''}[{ri}] (interior ring)",
                         f"hole area in EPSG:2154 = {m2(Polygon(ring).area)}")
            K.ev(GEO, f"feature id={i}, geometry.coordinates, exterior rings only",
                 f"outline with the hole filled = {fmt(b['filled'], 3)} m² in EPSG:2154")
            K.say("hole", f"Filling the interior hole of {i} would overstate its footprint by {m2(b['filled'] - b['area'])}: "
                  f"{fmt(b['filled'], 3)} m² with the hole filled minus {fmt(b['area'], 3)} m² with the hole excluded (EPSG:2154).")


def h_pair_cap(K):
    m = re.search(r"(?:capped at|cap of|at most|up to|no more than|limit of|maximum of)\s*([\d,]+(?:\.\d+)?)\s*(?:m²|m2|square)", K.t)
    if not m:
        return
    cap = float(m.group(1).replace(",", ""))
    polys = sorted(K.polys(), key=lambda b: -b["area"])
    best = []
    for i, a in enumerate(polys):
        for b in polys[i + 1:]:
            s = a["area"] + b["area"]
            if s <= cap:
                best.append((s, a, b))
    best.sort(key=lambda x: -x[0])
    if not best:
        K.R.fact(f"No pair of polygon buildings has a combined area at or under {fmt(cap, 0)} m².")
        return
    s, a, b = best[0]
    e1, e2 = area_ev(K, a), area_ev(K, b)
    K.R.fact(f"Best pair under the {fmt(cap, 0)} m² cap (pairs of the {len(polys)} polygon buildings, combined area <= cap): "
             f"{a['id']} ({fmt(a['area'])} m²) + {b['id']} ({fmt(b['area'])} m²) = {fmt(s)} m² [{e1}][{e2}].")
    K.say("cap", f"The pair with the greatest combined area within the {fmt(cap, 0)} m² cap is {a['id']} ({m2(a['area'])}) "
          f"and {b['id']} ({m2(b['area'])}), together {m2(s)} of EPSG:2154 polygon footprint.")
    if len(best) > 1:
        s2, c, d = best[1]
        K.R.fact(f"Runner-up pair: {c['id']} + {d['id']} = {fmt(s2)} m². Point-only buildings are excluded (no area).")


def h_pv(K):
    f = re.search(PCT + r"\s*of (?:its|the)", K.t)
    k = re.search(r"([\d.]+)\s*kwp per", K.t)
    y = re.search(r"([\d,]+(?:\.\d+)?)\s*kwh per kwp", K.t)
    for i in K.ids:
        b = K.B[i]
        if not (b["poly"] and f and k and y):
            continue
        fr, kk, yy = float(f.group(1)) / 100, float(k.group(1)), float(y.group(1).replace(",", ""))
        usable = b["area"] * fr
        cap = usable * kk
        e = area_ev(K, b)
        K.R.fact(f"{i}: projected footprint {K.area_txt(b)} [{e}]; usable = {fmt(fr * 100, 0)}% x footprint = {fmt(usable)} m²; "
                 f"capacity = {fmt(usable)} m² x {kk} kWp/m² = {fmt(cap)} kWp; annual generation = capacity x {yy:g} kWh/kWp "
                 f"= {fmt(cap * yy)} kWh per year (~{fmt(cap * yy / 1000)} MWh/yr).")
        K.say("pv", f"Using {i}'s projected EPSG:2154 footprint of {m2(b['area'])}, {fr * 100:g}% usable gives {m2(usable)}, "
              f"so the capacity is {fmt(usable)} m² x {kk:g} kWp/m² = {fmt(cap)} kWp and the annual generation is "
              f"{fmt(cap)} kWp x {yy:g} kWh/kWp = {fmt(cap * yy)} kWh per year.")
        K.say("pv", "This is only the question's illustrative rule on the 2D footprint; the package contains no roof data.")
    K.R.note("This is the question's hypothetical rule applied to the 2D projected footprint, not a measured roof.")
    K.guide(r"No height|roof")


# ---------- markers and pair geometry ----------

def h_marker(K):
    for i in K.ids:
        b = K.B[i]
        lon, lat = b["lonlat"]
        e = K.ev(K.rec, f"[rnb_id={i}].point.coordinates", f"point [{lon}, {lat}] (lon, lat WGS84)")
        e2 = K.ev(K.rec, f"[rnb_id={i}].shape", f"shape type {b['stype']}")
        K.R.fact(f"{i} marker (field point, WGS84, GeoJSON order [longitude, latitude]): longitude {lon}, latitude {lat} [{e}].")
        K.R.fact(f"For the outline use the shape field (in Buildings.geojson it is the feature geometry); for {i} it is a "
                 f"{b['stype']} [{e2}]. The point field is only a marker location, not the outline.")
        K.say("marker", f"In {K.rec}, {i}'s marker (the point field, WGS84) is at longitude {lon} and latitude {lat}.")
        K.say("marker", f"For the building outline use the shape field (the feature geometry in Buildings.geojson), which for {i} is a "
              f"{b['stype']}" + ("; the point field is only the marker." if b["poly"] else
                                 ", so this record has no polygon outline yet."))
    K.guide(r"point locates")


def _dist_table(K, i):
    o = K.B[i]["p93"]
    return sorted(((b["p93"].distance(o), b) for b in K.B.values() if b["id"] != i and b["p93"] is not None),
                  key=lambda x: x[0])


def h_radius(K):
    m = re.search(r"([\d,]+(?:\.\d+)?)\s*(?:metres|meters|m)\b", K.t)
    if not (m and K.ids):
        return
    r, i = float(m.group(1).replace(",", "")), K.ids[0]
    inside = [(d, b) for d, b in _dist_table(K, i) if d <= r]
    e = K.ev(K.rec, f"point of all objects; origin [rnb_id={i}].point", f"{len(inside)} markers within {fmt(r, 0)} m of {i}")
    K.R.fact(f"Markers within {fmt(r, 0)} m (inclusive) of {i}'s marker, straight-line EPSG:2154: {len(inside)} other buildings [{e}]: "
             + "; ".join(f"{b['id']} {fmt(d)} m" for d, b in inside) + ".")
    out = [(d, b) for d, b in _dist_table(K, i) if d > r][:1]
    if out:
        K.R.fact(f"Nearest marker outside the limit: {out[0][1]['id']} at {fmt(out[0][0])} m.")
    for d, b in inside:
        K.ev(K.rec, f"[rnb_id={b['id']}].point.coordinates", f"marker {list(b['lonlat'])} is {fmt(d)} m from {i}'s marker in EPSG:2154")
    if inside:
        K.say("radius", f"{len(inside)} other supplied marker{'s' if len(inside) > 1 else ''} fall inside or on the {fmt(r, 0)} m "
              f"limit from {i}'s marker (straight lines in EPSG:2154): "
              + join_ids([f"{b['id']} ({fmt(d)} m)" for d, b in inside]) + ".")
    elif out:
        K.say("radius", f"No other supplied marker falls inside or on the {fmt(r, 0)} m limit from {i}'s marker; the nearest is "
              f"{out[0][1]['id']} at {fmt(out[0][0])} m (straight line in EPSG:2154).")


def h_nearest(K):
    if not K.ids:
        return
    i = K.ids[0]
    tab = _dist_table(K, i)
    d, b = tab[0]
    e = K.ev(K.rec, f"[rnb_id={i}].point and [rnb_id={b['id']}].point", f"nearest marker {b['id']} at {fmt(d)} m")
    K.R.fact(f"Closest other marker to {i}: {b['id']} at {fmt(d)} m straight-line in EPSG:2154 (unrounded {d:.4f}) [{e}]; "
             "next: " + "; ".join(f"{x['id']} {fmt(y)} m" for y, x in tab[1:3]) + ".")
    K.R.note("Marker distances are straight lines between the point fields projected to EPSG:2154, not walking or road distances.")
    K.say("near", f"The closest other supplied marker to {i} is {b['id']}, {fmt(d)} m away as a straight line between the point "
          "markers in EPSG:2154, not a walking distance.")


def pair_geom(K, a, b):
    A, B = K.B[a], K.B[b]
    d = A["p93"].distance(B["p93"])
    e = K.ev(K.rec, f"[rnb_id={a}].point and [rnb_id={b}].point", f"marker distance {fmt(d)} m")
    K.R.fact(f"Marker-to-marker distance {a} to {b} (EPSG:2154 straight line) = {fmt(d)} m (unrounded {d:.4f}) [{e}].")
    K.say("pair", f"The markers of {a} and {b} are {fmt(d)} m apart (straight line in EPSG:2154).")
    if A["g93"] is None or B["g93"] is None:
        return
    gap, inter = A["g93"].distance(B["g93"]), A["g93"].intersection(B["g93"]).area
    e2 = K.ev(GEO, f"feature id={a} and id={b}, geometry", f"geometry gap {fmt(gap)} m, overlap {fmt(inter)} m²")
    txt = (f"Shortest gap between the supplied geometries ({A['stype']} vs {B['stype']}) = {fmt(gap)} m (unrounded {gap:.4f}); "
           f"overlap area = {fmt(inter)} m²")
    if A["poly"] and B["poly"]:
        txt += (f" ({fmt(inter / A['area'] * 100)}% of {a}'s {fmt(A['area'])} m², "
                f"{fmt(inter / B['area'] * 100)}% of {b}'s {fmt(B['area'])} m²)")
    K.R.fact(txt + (" - the footprints do not overlap." if inter == 0 else ".") + f" [{e2}]")
    if inter == 0:
        K.say("pair", f"Their supplied geometries do not overlap (overlap 0.00 m²); the shortest gap between them is {fmt(gap)} m.")
    elif A["poly"] and B["poly"]:
        K.say("pair", f"Their supplied footprints overlap by {m2(inter)} ({fmt(inter / A['area'] * 100)}% of {a} and "
              f"{fmt(inter / B['area'] * 100)}% of {b}), so the shortest gap between them is {fmt(gap)} m.")


# ---------- external ids ----------

def _src(s):
    return re.sub(r"[\s_-]", "", s.lower())


def h_ext_list(K):
    found = [(m.start(), "bdtopo" if "topo" in m.group() else "bdnb") for m in re.finditer(r"bd ?topo|bdnb", K.t)]
    order = list(dict.fromkeys(s for _, s in sorted(found)))
    if len(order) < 2:
        return
    want, lack = order
    sel = [b["id"] for b in K.B.values() if want in {_src(x["source"]) for x in b["ext"]}
           and lack not in {_src(x["source"]) for x in b["ext"]}]
    e = K.ev(K.rec, "all objects, ext_ids[].source", f"{len(sel)} buildings with {want} but no {lack} ext_id")
    K.R.fact(f"Buildings with a {want} external reference but no {lack} reference: {len(sel)} [{e}]: {', '.join(sel)}.")
    K.R.fact(f"For comparison, {sum(1 for b in K.B.values() if {want, lack} <= {_src(x['source']) for x in b['ext']})} "
             f"of {len(K.B)} buildings have both.")
    nm = {"bdnb": "BDNB", "bdtopo": "BD Topo"}
    K.say("extl", f"{len(sel)} supplied buildings have a {nm[want]} external reference but no {nm[lack]} reference"
          + (f": {join_ids(sel)}." if sel else "."))


def h_ext_building(K):
    t = K.q.question
    want = "bdtopo" if has(t, r"bd ?topo") else "bdnb" if has(t, r"bdnb") else None
    dated = has(t, r"created_at|construction|built|timestamp|date")
    for i in K.ids:
        for x in K.B[i]["ext"]:
            if want and _src(x["source"]) != want:  # links the question does not ask about get no evidence line
                e = "-"
            elif dated:
                e = K.ev(K.rec, f"[rnb_id={i}].ext_ids[id={x['id']}].created_at", f"created_at = {x.get('created_at')} ({x['source']} link)")
            else:
                e = K.ev(K.rec, f"[rnb_id={i}].ext_ids[id={x['id']}]", f"{x['source']} {x['id']}, {x.get('source_version')}")
            K.R.fact(f"{i} external reference: source {x['source']}, id {x['id']}, source_version {x.get('source_version')}, "
                     f"created_at {x.get('created_at')} [{e}].")
    nm = {"bdnb": "BDNB", "bdtopo": "BD Topo"}
    hits = [(i, x) for i in K.ids for x in K.B[i]["ext"] if want and _src(x["source"]) == want]
    if dated:
        g = K.guide(r"ext_ids")
        K.R.note("So created_at dates when the external-ID link was created in RNB, not when the building was constructed; "
                 "the records hold no construction-date field.")
        if g and len(hits) == 1:
            i, x = hits[0]
            K.say("ext", f"The created_at value {x.get('created_at')} on {i}'s {nm[want]} link ({x['id']}) dates when that "
                  "external-ID link was created; SourceGuide.txt describes it as the timestamp when each link was created.")
            K.say("ext", "It is not the building's construction date, and the records contain no construction-date field.")
    elif hits:
        for i, x in hits:
            K.say("ext", f"{i}'s {nm[want]} external reference is {x['id']}, with source_version {x.get('source_version')}.")


# ---------- overview and dispatch ----------

def overview(K):
    h_snapshot(K)
    h_footprints(K)
    links.addr_summary(K)
    K.guide(r"These are not ownership")


ROUTES = [
    (lambda K: has(K.q.question, r"how many building records|repeat|duplicate|only a point|point-only|need an outline|"
                                 r"polygon-footprint total|left out\b|percentage of the supplied buildings"), h_snapshot),
    (lambda K: has(K.q.question, r"all buildings in|collection record|complete|representative|random sample"), h_collection),
    (lambda K: has(K.q.question, r"is_active|occupied|\bstatus\b"), h_status),
    (lambda K: has(K.q.question, r"footprint", r"largest|biggest|smallest|average|(?<!i )\bmean\b|add up|hectare"), h_footprints),
    (lambda K: has(K.q.question, r"\bhole"), h_hole),
    (lambda K: has(K.q.question, r"pair|exactly two", r"cap"), h_pair_cap),
    (lambda K: has(K.q.question, r"kwp"), h_pv),
    (lambda K: has(K.q.question, r"longitude|latitude|web map"), h_marker),
    (lambda K: has(K.q.question, r"inside or on|within|zone is"), h_radius),
    (lambda K: has(K.q.question, r"closest|nearest"), h_nearest),
    (lambda K: not K.ids and has(K.q.question, r"bdnb|bd ?topo", r"\bno\b|without|but not|lack"), h_ext_list),
    (lambda K: K.ids and has(K.q.question, r"bd ?topo|external|created_at|ext_id")
     and not has(K.q.question, r"flatten|join|address"), h_ext_building),
]


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    K = Ctx(q, S, R)
    hit = False
    for trig, fn in ROUTES:
        if trig(K):
            fn(K)
            hit = True
    hit = links.route(K, pair_geom) or hit
    if not hit:
        overview(K)
    # one handler per composed answer (address lookup + pair geometry may combine); otherwise defer to the model
    if len(set(K.authors) - {"addr"}) > 1:
        R.answers.clear()
