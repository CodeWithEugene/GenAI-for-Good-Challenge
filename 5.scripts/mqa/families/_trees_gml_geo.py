"""Spatial analyses for the trees_gml family: crown circles, radius counts, nearest pairs, CRS, boxes."""
from __future__ import annotations

import math
import re

import numpy as np
from scipy.spatial import cKDTree

from ..core import fmt, norm
from . import _trees_gml_data as D
from ._trees_gml_calc import WORDS as C_WORDS


def _crs_label(S) -> tuple[int | None, str | None]:
    srs = D.native_srs(S)
    return D.epsg_of(srs), srs


def _crs_ev(S, R) -> str:
    epsg, srs = _crs_label(S)
    f = D.src_file(S, D.LAYERS[0])
    loc = {"gml": "gml:Point @srsName", "geojson": "top-level crs.properties.name"}.get(f.rsplit(".", 1)[-1], "gpkg_spatial_ref_sys")
    return R.ev(S.sid(f), loc, f"coordinates in {srs} (easting, northing; metres)")


def circles(q, S, R, gids):
    idx = D.by_gisid(S)
    rs = [idx[g] for g in gids if g in idx]
    epsg, _ = _crs_label(S)
    ct = _crs_ev(S, R)
    for r in rs:
        tag = D.ev_rec(S, R, r, "kronedurch and gml:pos", f"{r['gisid']}: kronedurch {r['kronedurch']} m, point")
        rad = (r["kronedurch"] or 0) / 2
        R.fact(f"Tree {r['gisid']} ({D.LABEL[r['layer']]}): point E {r['x']:.4f}, N {r['y']:.4f} (EPSG:{epsg}); "
               f"kronedurch = {r['kronedurch']} m, so radius = {fmt(rad)} m; disc area = pi x {rad:g}^2 = "
               f"{fmt(math.pi * rad * rad)} m² (unrounded {math.pi * rad * rad:.4f}) [{tag}].")
    if len(rs) >= 2:
        a, b = rs[0], rs[1]
        r1, r2 = (a["kronedurch"] or 0) / 2, (b["kronedurch"] or 0) / 2
        d = math.hypot(a["x"] - b["x"], a["y"] - b["y"])
        lens = D.lens_area(r1, r2, d)
        a1, a2 = math.pi * r1 * r1, math.pi * r2 * r2
        gap = d - (r1 + r2)
        R.fact(f"Planar centre-to-centre distance {a['gisid']} to {b['gisid']} = {fmt(d)} m (unrounded {d:.4f}) in "
               f"EPSG:{epsg} [{ct}]; sum of radii = {fmt(r1 + r2)} m.")
        if gap > 0:
            R.fact(f"The circles do NOT overlap: gap between nearest edges = distance - (r1 + r2) = {d:.4f} - "
                   f"{r1 + r2:g} = {fmt(gap)} m. Overlap area = 0 m².")
        else:
            R.fact(f"The circles overlap (distance {fmt(d)} m < sum of radii {fmt(r1 + r2)} m; edge overlap depth "
                   f"{fmt(-gap)} m). Area covered by both circles (intersection, lens) = {fmt(lens)} m² "
                   f"(unrounded {lens:.4f}).")
            R.fact(f"Area covered by at least one circle (union, shared area counted once) = {a1:.4f} + {a2:.4f} - "
                   f"{lens:.4f} = {a1 + a2 - lens:.4f} = {fmt(a1 + a2 - lens)} m² (rounded at the end); the plain sum "
                   f"{fmt(a1 + a2)} m² would double-count the shared {fmt(lens)} m².")
        t = norm(q.question)
        ok = (a.get("kronedurch") or 0) > 0 and (b.get("kronedurch") or 0) > 0
        kinds = f"{a['gisid']} and {b['gisid']}"
        ka, kb = a.get("kronedurch") or 0, b.get("kronedurch") or 0
        diams = f"both {ka:g} m" if ka == kb else f"{ka:g} m and {kb:g} m"
        if ok and re.search(r"gap|nearest edge|do .*overlap", t):
            R.answer(f"{'No' if gap > 0 else 'Yes'}. With recorded crown diameters of {a['kronedurch']:g} m and "
                     f"{b['kronedurch']:g} m (radii {r1:g} m and {r2:g} m, sum {fmt(r1 + r2)} m), the centres of "
                     f"{kinds} are {fmt(d)} m apart in EPSG:{epsg}, so "
                     + (f"the circles do not overlap and the gap between their nearest edges is {fmt(gap)} m."
                        if gap > 0 else f"the circles overlap by {fmt(-gap)} m and there is no gap between their edges."))
        elif ok and re.search(r"at least one|double|union", t):
            R.answer(f"The ground covered by at least one of the crown circles of {kinds} (diameters {diams}, centres "
                     f"{fmt(d)} m apart) is {fmt(a1 + a2 - lens)} m²: the two disc areas ({fmt(a1)} m² and {fmt(a2)} m²) "
                     f"minus the {fmt(lens)} m² they share, computed before rounding so the shared area is counted only "
                     f"once. This is a planning approximation, not a measured canopy.")
        elif ok and re.search(r"covered by both|both circles|overlap area|intersect|shared", t):
            R.answer(f"Treating the crowns of {kinds} as circles with their recorded diameters ({diams}) and centres {fmt(d)} m apart in EPSG:{epsg}, the area covered by both "
                     f"circles is {fmt(lens)} m²; this is a planning approximation, not a measured canopy.")
    elif len(rs) == 1 and (rs[0].get("kronedurch") or 0) > 0 and re.search(r"disc|area", norm(q.question)):
        r = rs[0]
        rad = r["kronedurch"] / 2
        R.answer(f"With its recorded crown diameter of {r['kronedurch']:g} m (radius {rad:g} m), the circular crown "
                 f"disc of tree {r['gisid']} has an area of π × {rad:g}² = {fmt(math.pi * rad * rad)} m².")
    g = D.guide(S, R, r"hypothetical calculations")
    if g:
        R.note(f"Planning approximation only. SourceGuide.txt: \"{g[0]}\" [{g[1]}]")


def shade(q, S, R):
    lay = D.LAYERS[0]
    xt = D.ev_xsd(S, R, lay, "kronedurch", f"kronedurch = {D.xsd_doc(S, lay, 'kronedurch')}")
    xg = R.ev(S.sid(D.fname(lay, "schema.xsd")), "xsd:element name=geom",
              "geom type gml:PointPropertyType (point)")
    R.fact(f"No. The supplied geometries are single tree points (XSD geom type gml:PointPropertyType [{xg}]; GML "
           f"gml:Point / GeoJSON Point), i.e. recorded tree locations, not crown or canopy polygons. kronedurch is one "
           f"recorded number, '{D.xsd_doc(S, lay, 'kronedurch')}' (crown diameter in m) [{xt}].")
    R.fact("A circle drawn from that diameter is a hypothetical modelled footprint, not measured shade: noon shade "
           "depends on sun angle, date, tree height and crown shape, none of which the circle measures.")
    g = D.guide(S, R, r"hypothetical calculations")
    if g:
        R.note(f"SourceGuide.txt: \"{g[0]}\" [{g[1]}]")
    R.answer(f"No. A circle derived from the recorded crown diameter (kronedurch, '{D.xsd_doc(S, lay, 'kronedurch')}') "
             f"is a hypothetical modelled footprint, not the measured shaded ground area at noon, which would also "
             f"depend on sun position, tree height and crown shape. The supplied geometries are single points "
             f"(gml:PointPropertyType) marking each tree's recorded location, not crown or canopy polygons"
             + (", and the source guide states that question-defined circles are not actual canopy polygons or measured "
                "shade." if g else "."))


def radius(q, S, R, gids):
    m = re.search(r"within\s+(\d+(?:\.\d+)?)\s*(?:m\b|met)", norm(q.question))
    idx = D.by_gisid(S)
    if not m or not gids or gids[0] not in idx:
        return
    rad, c = float(m.group(1)), idx[gids[0]]
    recs = D.all_records(S)
    ds = [(math.hypot(r["x"] - c["x"], r["y"] - c["y"]), r) for r in recs]
    inside = sorted([(d, r) for d, r in ds if d <= rad + 1e-9], key=lambda t: t[0])
    by = {lay: sum(1 for _, r in inside if r["layer"] == lay) for lay in D.LAYERS}
    near = sorted([(d, r) for d, r in ds if abs(d - rad) < 0.5], key=lambda t: t[0])
    tag = D.ev_rec(S, R, c, "gml:pos", f"centre {c['gisid']} E {c['x']:.2f} N {c['y']:.2f}")
    ct = _crs_ev(S, R)
    for lay in D.LAYERS:  # one line per layer: every position was tested, and which features fall inside
        ins = [(d, r) for d, r in inside if r["layer"] == lay]
        out = min(((d, r) for d, r in ds if r["layer"] == lay and d > rad + 1e-9), key=lambda t: t[0], default=None)
        D.ev_layer(S, R, lay, "gml:pos", f"{len(ins)} of {len(D.layer_records(S, lay))} {lay} points within {rad:g} m of "
                   f"{c['gisid']}" + (": " + ", ".join(f"{r['gisid']} {d:.2f} m" for d, r in ins) if ins else "")
                   + (f"; nearest outside {out[1]['gisid']} {out[0]:.2f} m" if out else ""))
    R.fact(f"Returned tree points within {rad:g} m (planar, inclusive: distance <= {rad:g} m) of {c['gisid']} "
           f"[{tag}][{ct}], both layers: {len(inside)} including the centre tree "
           f"({by['anlagenbaeume']} park + {by['strassenbaeume']} street); {len(inside) - 1} excluding the centre.")
    if near:
        R.fact("Points close to the boundary: " + "; ".join(f"{r['gisid']} ({r['layer']}) {d:.4f} m"
                                                            f" {'in' if d <= rad + 1e-9 else 'out'}" for d, r in near[:5]))
    R.answer(f"{len(inside)} returned tree points lie within {rad:g} m of {'park' if c['layer'] == 'anlagenbaeume' else 'street'} "
             f"tree {c['gisid']} (planar distance in the projected CRS, boundary included), counting the centre tree: "
             f"{by['anlagenbaeume']} park and {by['strassenbaeume']} street records.")
    R.fact("Farthest included points: " + "; ".join(f"{r['gisid']} {d:.2f} m" for d, r in inside[-3:]) + ".")


def nearest_pair(q, S, R):
    positive = bool(re.search(r"positive|non-?zero|> ?0", norm(q.question)))
    pa = [r for r in D.layer_records(S, "anlagenbaeume") if not positive or (r.get("kronedurch") or 0) > 0]
    ps = [r for r in D.layer_records(S, "strassenbaeume") if not positive or (r.get("kronedurch") or 0) > 0]
    tree = cKDTree(np.array([[r["x"], r["y"]] for r in ps]))
    d, j = tree.query(np.array([[r["x"], r["y"]] for r in pa]))
    order = np.argsort(d)
    i0 = order[0]
    ties = [i for i in order if d[i] - d[i0] < 1e-9]
    ct = _crs_ev(S, R)
    drop = {}
    for lay, kept in (("anlagenbaeume", pa), ("strassenbaeume", ps)):
        L = D.layer_records(S, lay)
        drop[lay] = [r["gisid"] for r in L if not any(r is k for k in kept)] if positive else []
        D.ev_layer(S, R, lay, "gml:pos and kronedurch", f"{len(kept)} of {len(L)} {lay} records compared"
                   + (f"; {len(drop[lay])} without kronedurch > 0 removed"
                      + (f" ({', '.join(drop[lay][:10])})" if drop[lay] else "") if positive else ""))
    for i in ties:
        a, b = pa[i], ps[j[i]]
        dd = math.hypot(a["x"] - b["x"], a["y"] - b["y"])
        ta = D.ev_rec(S, R, a, "gml:pos and kronedurch", f"park {a['gisid']} kronedurch {a['kronedurch']}")
        tb = D.ev_rec(S, R, b, "gml:pos and kronedurch", f"street {b['gisid']} kronedurch {b['kronedurch']}")
        R.fact(f"Closest park-street pair ({len(pa)} park x {len(ps)} street records"
               f"{' with kronedurch > 0' if positive else ''}): park tree {a['gisid']} [{ta}] and street tree "
               f"{b['gisid']} [{tb}], planar centre-to-centre distance {fmt(dd)} m (unrounded {dd:.4f}) in the "
               f"projected CRS [{ct}]. Crown diameters: {a['kronedurch']} m and {b['kronedurch']} m.")
    if len(ties) == 1:
        a, b = pa[ties[0]], ps[j[ties[0]]]
        dd = math.hypot(a["x"] - b["x"], a["y"] - b["y"])
        R.answer(f"{'Among records with a positive crown diameter, the' if positive else 'The'} closest park-street "
                 f"pair is park tree {a['gisid']} and street tree {b['gisid']}, with a planar centre-to-centre distance "
                 f"of {fmt(dd)} m in the projected CRS."
                 + (f" The positive-crown filter removes {len(drop['anlagenbaeume'])} park and "
                    f"{len(drop['strassenbaeume'])} street records, so {len(pa)} park and {len(ps)} street records were "
                    f"compared." if positive else f" All {len(pa)} park and {len(ps)} street records were compared."))
    nxt = order[len(ties)]
    R.fact(f"Next closest pair: park {pa[nxt]['gisid']} / street {ps[j[nxt]]['gisid']} at {d[nxt]:.2f} m.")
    if positive:
        excl = [r["gisid"] for r in D.all_records(S) if not (r.get("kronedurch") or 0) > 0]
        R.note(f"Excluded records (kronedurch null or 0): {len(excl)} ({', '.join(excl[:4])}).")


def lonlat(q, S, R, gids):
    epsg = D.epsg_of(D.native_srs(S))
    idx = D.by_gisid(S)
    lays = {idx[g]["layer"] for g in gids if g in idx} or set(D.LAYERS)
    for lay in D.LAYERS:
        fj = D.fname(lay, "geojson")
        if lay not in lays or not S.has(fj):
            continue
        name = (D.read_geojson(S.path(fj)).get("crs") or {}).get("properties", {}).get("name")
        epsg = D.epsg_of(name) or epsg
        crs = D.CRS.from_epsg(epsg) if epsg else None
        ax = crs.axis_info if crs else []
        desc = (f"projected, units {ax[0].unit_name}, axis order {ax[0].name} then {ax[1].name}"
                if crs and crs.is_projected else "geographic")
        tag = R.ev(S.sid(fj), "top-level crs.properties.name", f"crs = {name}")
        R.fact(f"The native {lay}.geojson declares crs = {name} [{tag}]: {D.crs_name(epsg)}, {desc}. "
               f"Its coordinates are NOT longitude/latitude (the RFC 7946 default is WGS84 lon/lat); transform them "
               f"before plotting on a lon/lat web map.")
    for g in gids:
        r = idx.get(g)
        if not r or not epsg:
            continue
        lon, lat = D.to_lonlat(r["x"], r["y"], epsg)
        fj = D.fname(r["layer"], "geojson")
        tag = (R.ev(S.sid(fj), f"features[id={r['layer']}.{g}].geometry.coordinates", f"{g}: [{r['x']}, {r['y']}]")
               if S.has(fj) else D.ev_rec(S, R, r, "gml:pos", f"{g}: E {r['x']}, N {r['y']}"))
        R.fact(f"Tree {g}: native coordinates E {r['x']}, N {r['y']} (EPSG:{epsg}) [{tag}] -> EPSG:4326 longitude "
               f"{lon:.6f}, latitude {lat:.6f} (longitude, latitude order: {lon:.6f}, {lat:.6f}).")
        crs = D.CRS.from_epsg(epsg)
        m = re.search(r"(\w+) decimal", norm(q.question))
        nd = (int(m.group(1)) if m.group(1).isdigit() else C_WORDS.get(m.group(1), 6)) if m else 6
        fj = D.fname(r["layer"], "geojson")
        name = (D.read_geojson(S.path(fj)).get("crs") or {}).get("properties", {}).get("name") if S.has(fj) else None
        if len(gids) == 1 and name and crs.is_projected:
            R.answer(f"The native GeoJSON coordinates use {name} ({D.crs_name(epsg)}), a projected CRS in "
                     f"{crs.axis_info[0].unit_name}s (easting, northing), not longitude and latitude. Transformed to "
                     f"WGS84 (EPSG:4326), {'park' if r['layer'] == 'anlagenbaeume' else 'street'} tree {g} should be "
                     f"plotted at longitude {lon:.{nd}f}, latitude {lat:.{nd}f}.")
    R.note(f"Transformed with pyproj from EPSG:{epsg} to EPSG:4326 (always_xy, i.e. lon/lat order). Note EPSG:4326's "
           "official axis order is latitude, longitude; web maps (GeoJSON, Leaflet) expect longitude, latitude.")


def _box(q):
    t = q.question.replace("≤", "<=").replace("≥", ">=")
    num = r"(\d[\d,]*(?:\.\d+)?)"
    e = re.search(num + r"\s*<=?\s*easting\s*<=?\s*" + num, t, re.I)
    n = re.search(num + r"\s*<=?\s*northing\s*<=?\s*" + num, t, re.I)
    if not (e and n):
        return None
    f = lambda s: float(s.replace(",", ""))  # noqa: E731
    return f(e.group(1)), f(e.group(2)), f(n.group(1)), f(n.group(2))


def box(q, S, R):
    bx = _box(q)
    if not bx:
        return
    x0, x1, y0, y1 = bx
    n = lambda v: f"{v:.10g}"  # noqa: E731
    ct = _crs_ev(S, R)
    removed_all, kept = [], {}
    for lay in D.LAYERS:
        L = D.layer_records(S, lay)
        out = [r for r in L if not (x0 <= r["x"] <= x1 and y0 <= r["y"] <= y1)]
        removed_all += out
        kept[lay] = len(L) - len(out)
        tag = D.ev_layer(S, R, lay, "gml:pos", f"{len(L) - len(out)} of {len(L)} points inside the box")
        R.fact(f"{D.LABEL[lay]} layer: {len(L)} returned, {len(L) - len(out)} remain inside the inclusive box "
               f"({n(x0)} <= easting <= {n(x1)}, {n(y0)} <= northing <= {n(y1)}), {len(out)} outside [{tag}].")
    total = sum(len(D.layer_records(S, lay)) for lay in D.LAYERS)
    R.fact(f"Total: {total - len(removed_all)} records remain, {len(removed_all)} removed (of {total}) [{ct}].")
    for r in removed_all:
        edges = [(f"west edge (easting {n(x0)})", x0 - r["x"]), (f"east edge (easting {n(x1)})", r["x"] - x1),
                 (f"south edge (northing {n(y0)})", y0 - r["y"]), (f"north edge (northing {n(y1)})", r["y"] - y1)]
        tag = D.ev_rec(S, R, r, "gml:pos", f"{r['gisid']}: E {r['x']}, N {r['y']}")
        R.fact(f"Outside point: gisid {r['gisid']} ({D.LABEL[r['layer']]}, {r.get('strname') or r.get('namenr')}) at "
               f"easting {r['x']}, northing {r['y']} [{tag}]: crosses the " + "; ".join(
                   f"{nm} by {v:.4f} m = {fmt(v)} m" for nm, v in edges if v > 0) + ".")
    t = norm(q.question)
    if re.search(r"remain|removed|keep|left", t):
        R.answer(f"Applying the inclusive box ({n(x0)} ≤ easting ≤ {n(x1)}, {n(y0)} ≤ northing ≤ {n(y1)}), "
                 f"{kept['anlagenbaeume']} park and {kept['strassenbaeume']} street records remain "
                 f"({total - len(removed_all)} in total), and {len(removed_all)} record"
                 f"{'' if len(removed_all) == 1 else 's'} {'is' if len(removed_all) == 1 else 'are'} removed"
                 + (f" (gisid {', '.join(r['gisid'] for r in removed_all)})." if 0 < len(removed_all) <= 3 else "."))
    elif re.search(r"outside|edge", t) and len(removed_all) == 1:
        r = removed_all[0]
        cross = [(nm, v) for nm, v in (("west", x0 - r["x"]), ("east", r["x"] - x1), ("south", y0 - r["y"]),
                                       ("north", r["y"] - y1)) if v > 0]
        bound = {"west": f"easting {n(x0)}", "east": f"easting {n(x1)}", "south": f"northing {n(y0)}",
                 "north": f"northing {n(y1)}"}
        coord = {"west": r["x"], "east": r["x"], "south": r["y"], "north": r["y"]}
        R.answer(f"Only {'park' if r['layer'] == 'anlagenbaeume' else 'street'} tree {r['gisid']}"
                 f"{' (' + r['strname'] + ')' if r.get('strname') else ''} lies outside the inclusive box: " + "; ".join(
                     f"at {bound[nm].split()[0]} {coord[nm]} it crosses the {nm} edge ({bound[nm]}) by {fmt(v)} m"
                     for nm, v in cross) + ".")
    elif re.search(r"outside|edge", t) and not removed_all:
        R.answer(f"No returned point lies outside the inclusive box ({n(x0)} ≤ easting ≤ {n(x1)}, {n(y0)} ≤ northing ≤ "
                 f"{n(y1)}).")
    g = D.guide(S, R, r"strict point-in-rectangle")
    if g:
        R.note(f"SourceGuide.txt: \"{g[0]}\" [{g[1]}] (a WFS bbox response can include points just outside the "
               f"strict rectangle).")
