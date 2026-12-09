"""WorldCover calculators that write facts: class areas and shares, coverage, missing tiles, edition comparison."""
from __future__ import annotations

import json
import math
from pathlib import Path

from shapely.geometry import box

from ..core import fmt, has
from . import _worldcover_data as D
from . import _worldcover_docs as W

NON_VEG = r"built|bare|snow|water"  # legend classes that are not vegetation


def wants_rect(t: str) -> bool:
    return has(t, r"rectangle|every cell|whole (crop|file|window|tile)|cropped|count every")


def wants_coverage(t: str) -> bool:
    return has(t, r"covered by|coverage|cover(s|ed)? .*boundary|vector area|whole city|city-wide|durban-wide"
                  r"|whole (municipality|metro)|which whole|prove")


def wants_tile(t: str) -> bool:
    return has(t, r"additional .*tile|missing (piece|part)|which tile|\bgap\b|south or|west or")


def km2(m2: float, nd: int = 1) -> str:
    return f"{fmt(m2 / 1e6, nd)} km²"


def _label(r: dict) -> str:
    m = r["meta"]
    return f"{m['year']} map ({r['name']}, WorldCover {m['year']} {m['version'].lower()})"


def _ev_raster(c, r, feat, codes, claim) -> str:
    h, w = r["meta"]["shape"]
    vals = ", ".join(str(x) for x in codes) if codes else "all non-zero"
    return c.R.ev(r["sid"], f"band 1, {w}x{h} window, cells with centre inside {feat['name']} boundary "
                            f"(all_touched=False), value {vals}", claim)


def _ev_boundary(c, feat) -> str:
    return c.R.ev(c.S.sid(c.gj), f"features[properties.shapeName={feat['name']}]",
                  f"{feat['name']} boundary polygon, geodesic area {km2(feat['area'])}")


def coverage_facts(c, feat, r, force=False) -> float:
    cov = D.coverage(r["path"], feat)
    if cov["pct"] >= 99.99 and not force:
        return cov["pct"]
    b = r["meta"]["bounds"]
    eb = _ev_boundary(c, feat)
    er = c.R.ev(r["sid"], "raster bounds (transform)", f"window lon {b[0]:.4f} to {b[2]:.4f}, lat {b[1]:.4f} to {b[3]:.4f}")
    c.R.fact(f"Vector coverage check: the {r['name']} window covers {fmt(cov['inside'] / 1e6, 1)} km² of the "
             f"{fmt(cov['total'] / 1e6, 1)} km² {feat['name']} boundary = {fmt(cov['pct'], 2)}% "
             f"(WGS84 geodesic polygon areas); {fmt(100 - cov['pct'], 2)}% ({fmt((cov['total'] - cov['inside']) / 1e6, 1)} km²) "
             f"of the boundary lies outside the supplied raster [{eb}] [{er}].")
    if cov["pct"] < 99.99:
        c.R.fact(f"All {feat['name']} statistics from {r['name']} describe only the mapped part (about "
                 f"{fmt(cov['pct'], 0)}% of the municipality), not the whole municipality.")
        W.cite(c, "ReadingGuide.md", r"supplies the .* tile only")
    return cov["pct"]


def tile_facts(c, feat, r):
    cov = D.coverage(r["path"], feat)
    rest = cov["rest"]
    if rest.is_empty:
        c.R.fact(f"The {r['name']} window already covers the whole {feat['name']} boundary; no extra tile is needed.")
        return
    rb, (x0, y0, x1, y1) = r["meta"]["bounds"], rest.bounds
    sides = [s for s, out in (("south", y0 < rb[1] - 1e-9), ("north", y1 > rb[3] + 1e-9),
                              ("west", x0 < rb[0] - 1e-9), ("east", x1 > rb[2] + 1e-9)) if out]
    own = r["meta"]["tile"]
    tiles = []
    for la in range(math.floor(y0 / 3) * 3, math.ceil(y1 / 3) * 3, 3):
        for lo in range(math.floor(x0 / 3) * 3, math.ceil(x1 / 3) * 3, 3):
            name = D.tile_name(lo + 1.5, la + 1.5)
            if name != own and not rest.intersection(box(lo, la, lo + 3, la + 3)).is_empty:
                tiles.append((name, lo, la))
    span = "; ".join(f"{n} (spans {abs(lo)}{'E' if lo >= 0 else 'W'} to {abs(lo + 3)}{'E' if lo >= 0 else 'W'}, "
                     f"{abs(la)}{'S' if la < 0 else 'N'} to {abs(la + 3)}{'S' if la + 3 < 0 else 'N'})" for n, lo, la in tiles)
    eb = _ev_boundary(c, feat)
    er = c.R.ev(r["sid"], "TIFF tag product_tile and raster bounds",
                f"tile {own}; window lat {rb[1]:.4f} to {rb[3]:.4f}, lon {rb[0]:.4f} to {rb[2]:.4f}")
    c.R.fact(f"Missing piece: {fmt((cov['total'] - cov['inside']) / 1e6, 1)} km² ({fmt(100 - cov['pct'], 2)}%) of the "
             f"{feat['name']} boundary lies outside the {own} window, to the {' and '.join(sides) or 'outside'} "
             f"(boundary reaches lat {y0:.4f}, lon {x0:.4f} to {x1:.4f}; window bottom edge lat {rb[1]:.4f}) [{eb}] [{er}].")
    c.R.fact(f"Additional 2021 tile needed on the same 3x3-degree grid: {span or 'none found'}. The gap is to the "
             f"{' and '.join(sides)}, not the {'west' if 'west' not in sides else 'south'}.")
    W.cite(c, "ProductNotes.txt", r"spans \d+[EW] to \d+[EW]")
    W.cite(c, "ProductNotes.txt", r"adjacent tile")


def _valid(tb: dict, nodata) -> tuple[int, float]:
    vals = [v for k, v in tb.items() if k != int(nodata or 0)]
    return sum(v[0] for v in vals), sum(v[1] for v in vals)


def single(c, feat, r, green=False):
    t, nd = c.t, c.nd
    if wants_coverage(t) or wants_tile(t):
        coverage_facts(c, feat, r, force=True)
    if wants_tile(t):
        tile_facts(c, feat, r)
    tbs = D.tab(r["path"], c.gjp, feat["i"])
    tb, nodata = tbs["in"], r["meta"]["nodata"]
    n, a = _valid(tb, nodata)
    nw, aw = tb.get(c.water, (0, 0.0)) if c.water else (0, 0.0)
    lab = f"{feat['name']}, {_label(r)}"
    codes = list(c.classes)
    group = len(codes) >= 2 and has(t, r"\bmean|defin|group|combin|together|\bsum\b")
    if not codes and not green and not (wants_rect(t) or wants_coverage(t) or wants_tile(t)):
        codes = sorted(k for k in tb if k != int(nodata or 0))
        parts = [f"{c.cname(k)} {km2(tb[k][1], nd)} ({fmt(tb[k][1] / a * 100, 2)}%)" for k in codes]
        ev = _ev_raster(c, r, feat, [], f"{n:,} valid cells, {km2(a, nd)} within the boundary")
        c.R.fact(f"{lab}, class areas and shares of the valid mapped area: " + "; ".join(parts) + f" [{ev}].")
    elif codes and not group:
        for k in codes:
            cells, ar = tb.get(k, (0, 0.0))
            ev = _ev_raster(c, r, feat, [k], f"{c.cname(k)}: {cells:,} cells, {km2(ar, max(nd, 2))}")
            line = (f"{lab}: {c.cname(k)} = {cells:,} cells, area {km2(ar, nd)} (WGS84 geodesic), "
                    f"{fmt(ar / a * 100, 2)}% of the valid mapped area ({km2(a, nd)}, water included) [{ev}]")
            if c.excl_water and k != c.water:
                ew = _ev_raster(c, r, feat, [c.water], f"{c.cname(c.water)}: {nw:,} cells, {km2(aw, 2)}")
                line += (f" [{ew}]; excluding Permanent water ({nw:,} cells, {km2(aw, nd)}) the denominator is {km2(a - aw, nd)} "
                         f"and the share is {fmt(ar / (a - aw) * 100, 2)}% (difference "
                         f"{fmt(ar / (a - aw) * 100 - ar / a * 100, 2)} percentage points)")
            if cells == 0:
                line += " - no cells of this class, so the value is zero"
            c.R.fact(line + ".")
            if has(t, r"100 ?m|nominal|multipl"):
                nominal = cells * 100.0
                c.R.fact(f"Check of the nominal method: {cells:,} cells x 100 m² = {km2(nominal, 2)}, but the geodesic "
                         f"sum is {km2(ar, 1)} (mean cell {fmt(ar / cells, 1)} m² here); the 100 m² shortcut overstates by "
                         f"{km2(nominal - ar, 1)} ({fmt((nominal - ar) / ar * 100, 1)}%). Correct figure: {km2(ar, 1)}.")
    if group:
        cells = sum(tb.get(k, (0, 0))[0] for k in codes)
        ar = sum(tb.get(k, (0, 0.0))[1] for k in codes)
        parts = "; ".join(f"{c.cname(k)} {km2(tb.get(k, (0, 0.0))[1], nd)}" for k in codes)
        ev = _ev_raster(c, r, feat, codes, f"group of {len(codes)} classes: {cells:,} cells, {km2(ar, nd)}")
        c.R.fact(f"{lab}: requested group ({len(codes)} classes) = {km2(ar, nd)}, {fmt(ar / a * 100, 2)}% of the valid "
                 f"mapped area ({km2(a, nd)}, water included); {cells:,} cells. Components: {parts} [{ev}].")
    if green:
        veg = [k for k in sorted(tb) if k in c.legend and not has(c.legend[k], NON_VEG)]
        crop = [k for k in veg if has(c.legend[k], r"crop")]
        nat = [k for k in veg if k not in crop]
        a_nat = sum(tb[k][1] for k in nat)
        a_all = sum(tb[k][1] for k in veg)
        ev = _ev_raster(c, r, feat, veg, f"natural {km2(a_nat, nd)} ({fmt(a_nat / a * 100, 2)}%) + cropland "
                                         f"{km2(a_all - a_nat, nd)} = {km2(a_all, nd)} ({fmt(a_all / a * 100, 2)}%)")
        parts = "; ".join(f"{c.cname(k)} {km2(tb[k][1], nd)} ({fmt(tb[k][1] / a * 100, 2)}%)" for k in veg)
        c.R.fact(f"{lab}: there is no single 'green' class. Vegetation classes excluding cropland (farms): "
                 f"{km2(a_nat, nd)} = {fmt(a_nat / a * 100, 2)}% of the valid mapped area ({km2(a, nd)}); including "
                 f"Cropland: {km2(a_all, nd)} = {fmt(a_all / a * 100, 2)}%. By class: {parts} [{ev}].")
    if wants_rect(t):
        rect = tbs["rect"]
        rn, ra = _valid(rect, nodata)
        ev = _ev_raster(c, r, feat, [], f"{n:,} cells inside boundary vs {rn:,} in the rectangle")
        er = c.R.ev(r["sid"], "TIFF tag DERIVATION", "rectangular crop; municipal mask not applied to the stored crop")
        c.R.fact(f"No: the {r['name']} rectangle holds {rn:,} valid cells ({km2(ra)}), but only {n:,} cells "
                 f"({km2(a)}) have their centre inside the {feat['name']} boundary - the rectangle overstates the "
                 f"municipal total by {rn - n:,} cells / {km2(ra - a)} ({fmt(ra / a * 100 - 100, 2)}% more) [{ev}] [{er}].")
    cov = D.coverage(r["path"], feat)
    if cov["pct"] < 99.99 and not (wants_coverage(t) or wants_tile(t)):
        coverage_facts(c, feat, r)
    return a


def compare(c, feat, ra_, rb_):
    """Older edition ra_ versus newer rb_ on the same grid, cells valid in both and inside the boundary."""
    t, nd = c.t, c.nd
    ma, mb = ra_["meta"], rb_["meta"]
    xt = D.xtab(ra_["path"], rb_["path"], c.gjp, feat["i"])
    n = sum(v[0] for v in xt.values())
    a = sum(v[1] for v in xt.values())
    ya, yb = ma["year"], mb["year"]
    def evs(ka, kb, claim_a, claim_b) -> str:
        """One evidence line per edition, each stating the value it supports."""
        return f"[{_ev_raster(c, ra_, feat, ka, claim_a)}] [{_ev_raster(c, rb_, feat, kb, claim_b)}]"

    done = False
    codes = c.classes or [min(c.legend)]
    if has(t, r"resampl|align|grid|cell-by-cell"):
        done = True
        same = ma["transform"] == mb["transform"] and ma["shape"] == mb["shape"] and ma["crs"] == mb["crs"]
        tr, (h, w) = ma["transform"], ma["shape"]
        wins = _windows(c, (ra_, rb_))

        def grid(r) -> str:
            m = r["meta"]
            return c.R.ev(r["sid"], "TIFF transform, CRS and raster shape",
                          f"{m['year']}: {m['shape'][1]} x {m['shape'][0]} cells, {m['crs']}, cell 1/"
                          f"{round(1 / m['transform'].a)} degree; same grid as the other crop = {same}")
        tags = f"[{grid(ra_)}] [{grid(rb_)}]"
        c.R.fact(f"Grid check: both crops have CRS {ma['crs']}, {w} x {h} cells, cell size {tr.a:.10f} degrees "
                 f"(1/{round(1 / tr.a)}), origin lon {tr.c:.6f}, lat {tr.f:.6f}; identical = {same}. {wins}"
                 f"{'They are already cell-aligned, so no resampling is needed for a cell-by-cell comparison.' if same else 'They are not aligned.'} {tags}")
        c.R.fact(f"Alignment is a grid question; the algorithm change ({ma['tags'].get('algorithm_version')} for {ya} vs "
                 f"{mb['tags'].get('algorithm_version')} for {yb}) does not stop alignment but limits interpretation: "
                 f"label differences can reflect method as well as landscape.")
    if has(t, r"different label|changed|disagree|agree|across all classes"):
        done = True
        ch = [(k, v) for k, v in xt.items() if k[0] != k[1]]
        cn, ca = sum(v[0] for _, v in ch), sum(v[1] for _, v in ch)
        tags = evs([], [], f"{ya} {ma['version']} edition: {n:,} valid cells inside the boundary",
                   f"{yb} {mb['version']} edition: {cn:,} of {n:,} cells ({fmt(cn / n * 100, 2)}%) differ from {ya}")
        c.R.fact(f"{feat['name']}: of {n:,} jointly valid cells ({km2(a)}), {cn:,} have a different label in {yb} than in "
                 f"{ya} = {fmt(cn / n * 100, 2)}% of cells ({km2(ca)}, {fmt(ca / a * 100, 2)}% of the jointly valid area); "
                 f"{n - cn:,} cells ({fmt((n - cn) / n * 100, 2)}%) keep the same label {tags}.")
    if has(t, r"\bfrom\b") and len(c.classes) >= 2:
        done = True
        k1, k2 = c.classes[:2]
        cells, ar = xt.get((k1, k2), (0, 0.0))
        tags = evs([k1], [k2], f"{c.cname(k1)} in {ya}; {cells:,} of these cells are {c.cname(k2)} in {yb}",
                   f"{c.cname(k2)} in {yb}; {cells:,} cells were {c.cname(k1)} in {ya}, {km2(ar, 2)}")
        c.R.fact(f"{feat['name']}: {cells:,} jointly valid cells are labelled {c.cname(k1)} in {ya} and {c.cname(k2)} in {yb}; "
                 f"area {km2(ar, nd)} ({km2(ar, 2)} to two decimals), {fmt(cells / n * 100, 2)}% of the {n:,} jointly "
                 f"valid cells. This is a change of map label between editions, not verified land conversion {tags}.")
    if has(t, r"newly|stopped|gain\w* and los|loss\w* and gain|separate"):
        done = True
        for k in codes[:1]:
            gain = sum(v[0] for (x, y), v in xt.items() if y == k and x != k)
            loss = sum(v[0] for (x, y), v in xt.items() if x == k and y != k)
            na = D.tab(ra_["path"], c.gjp, feat["i"])["in"].get(k, (0, 0))[0]
            nb = D.tab(rb_["path"], c.gjp, feat["i"])["in"].get(k, (0, 0))[0]
            tags = evs([k], [k], f"{c.cname(k)} in {ya}: {na:,} cells; {loss:,} stopped being labelled in {yb}",
                       f"{c.cname(k)} in {yb}: {nb:,} cells; {gain:,} newly labelled vs {ya}")
            c.R.fact(f"{feat['name']}, {c.cname(k)} label flows {ya}->{yb} (jointly valid cells): newly labelled "
                     f"(other class in {ya}, {c.legend[k]} in {yb}) = {gain:,} cells; stopped being labelled ({c.legend[k]} "
                     f"in {ya}, other class in {yb}) = {loss:,} cells; net = {gain - loss:,} cells. {c.legend[k]}-labelled cell "
                     f"totals inside the boundary: {ya} {na:,}, {yb} {nb:,}, difference {nb - na:,}; the balance "
                     f"{'matches exactly' if gain - loss == nb - na else 'does not match'} {tags}.")
    if not done or has(t, r"larger|smaller|\bmore\b|\bless\b|increase|decrease|\bdiffers?\b|difference|gain|grew|how much"):
        for k in codes:
            aa = D.tab(ra_["path"], c.gjp, feat["i"])["in"].get(k, (0, 0.0))
            bb = D.tab(rb_["path"], c.gjp, feat["i"])["in"].get(k, (0, 0.0))
            d = bb[1] - aa[1]
            tags = evs([k], [k], f"{c.cname(k)} in {ya}: {aa[0]:,} cells, {km2(aa[1], 2)}",
                       f"{c.cname(k)} in {yb}: {bb[0]:,} cells, {km2(bb[1], 2)}")
            c.R.fact(f"{feat['name']}, mapped {c.cname(k)}: {ya} edition {km2(aa[1], nd)} ({aa[0]:,} cells); {yb} edition "
                     f"{km2(bb[1], nd)} ({bb[0]:,} cells); the {yb} figure is {km2(d, nd)} {'larger' if d >= 0 else 'smaller'}"
                     f" = {fmt(d / aa[1] * 100, 2)}% of the {ya} figure (computed from unrounded areas) {tags}.")
    c.R.fact(f"Interpretation: the {ya} (algorithm {ma['tags'].get('algorithm_version')}) and {yb} "
             f"(algorithm {mb['tags'].get('algorithm_version')}) editions were made with different "
             f"classification algorithms, so these differences are map-label differences, not proof of real land-cover change.")
    W.cite(c, "ProductNotes.txt", r"Different classification algorithms")


def _windows(c, rs) -> str:
    p = c.doc("DERIVATION.json")
    if not p:
        return ""
    der = {d["key"]: d for d in json.loads(Path(p).read_text(encoding="utf-8")).get("derivations", [])}
    out = []
    for r in rs:
        d = der.get(r["name"].rsplit(".", 1)[0])
        if d:
            w = d["window"]
            tag = c.R.ev(c.S.sid("DERIVATION.json"), f"derivations[key={d['key']}].window",
                         f"col_off {w['col_off']}, row_off {w['row_off']}, {w['width']}x{w['height']}")
            out.append(f"{r['name']} window col_off {w['col_off']}, row_off {w['row_off']}, {w['width']}x{w['height']} [{tag}]")
    return ("DERIVATION.json: " + "; ".join(out) + ". ") if out else ""
