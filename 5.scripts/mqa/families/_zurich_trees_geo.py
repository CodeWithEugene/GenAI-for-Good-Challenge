"""Spatial, drawing-view and 3D-view handlers for zurich_trees (EPSG:2056 planar measures)."""
from __future__ import annotations

import re

import numpy as np
from shapely import union_all
from shapely.validation import explain_validity

from ..core import fmt, has, norm
from ._zurich_trees_data import (CROWN, INV, INV_META, PARTS, POS, REG, REG_META, inputs_years, layer, layer_lv95,
                                 no, quote_guide, quote_meta, radius_m, raw_bbox, src, xml_attrs,
                                 year_threshold, z_span)


def _n(x) -> str:
    return f"{int(x):,}"


def _reg_key(tid: str) -> str:
    return re.sub(r"^BK_", "", tid)


def h_3d_parts(q, S, R, ctx):
    parts, inv = layer(S, PARTS), layer(S, INV)
    ps, is_ = src(S, PARTS)[0], src(S, INV)[0]
    vc = parts["baumteil"].value_counts()
    t = R.ev(ps, "properties.baumteil (value counts)", ", ".join(f"{k} {v}" for k, v in vc.items()))
    R.fact(f"Supplied 3D view tree-parts-view.geojson: {_n(len(parts))} features; baumteil values: "
           + "; ".join(f"'{k}': {_n(v)}" for k, v in vc.items())
           + f"; {_n(parts['baumnummer'].nunique())} distinct baumnummer [{t}].")
    xa = xml_attrs(S)
    if xa.get("numberOfFeatures"):
        nf = int(xa["numberOfFeatures"])
        tx = R.ev(src(S, "tree-parts-count.xml")[0], "wfs:FeatureCollection@numberOfFeatures",
                  f"service hits count numberOfFeatures={nf} ({xa.get('typename', '3D layer')})")
        ti = R.ev(is_, "FeatureCollection features (count)", f"{_n(len(inv))} inventory records")
        R.fact(f"Full 3D service ({xa.get('typename', '3D layer')}) hits count: numberOfFeatures = {_n(nf)} "
               f"(timeStamp {xa.get('timeStamp', '?')}) [{tx}]; inventory points: {_n(len(inv))} [{ti}]; "
               f"ratio {_n(nf)} / {_n(len(inv))} = {fmt(nf / len(inv))}"
               + (" (exactly two features per inventory record)." if nf == 2 * len(inv) else "."))
        if nf == 2 * len(inv):
            R.fact("Verdict: not twice as many trees. Each inventory tree is modelled as two 3D parts (Stamm = trunk and "
                   "Krone = crown), so the 3D feature count is double the tree count; count records, not trees.")
    if len(vc) == 1:
        R.fact(f"The supplied view holds only '{vc.index[0]}' because it is a bounded native request of {_n(len(parts))} "
               "features, not the full service; the absence of crown parts in this subset does not show that the full "
               "service has no crown (Krone) models.")
    split = quote_meta(S, R, INV_META, "3D processing splits a standard tree geometry into trunk (Stamm) and crown (Krone)",
                       r"Stamm und die Krone")
    bounded = quote_guide(S, R, "Supplied CAD and 3D views are bounded subsets; do not extrapolate a view to its full service",
                          r"Do not extrapolate")
    hits = quote_guide(S, R, "tree-parts-count.xml is a publisher hits response, not a computed tree census", r"hits response")
    nf = int(xa["numberOfFeatures"]) if xa.get("numberOfFeatures") else None
    double = nf is not None and nf == 2 * len(inv)
    if has(q.question, r"twice|double|300|as many trees") and double and split:
        R.answer(f"{no(q.question)}The full 3D service reports {_n(nf)} features (tree-parts-count.xml numberOfFeatures) against "
                 f"{_n(len(inv))} inventory points, exactly {fmt(nf / len(inv))} times as many, because the 3D processing "
                 "splits every tree model into two parts, a trunk (Stamm) and a crown (Krone).")
        R.answer("So the 3D count is two part records per tree, not twice as many trees"
                 + ("; the XML is a publisher hits count, not a tree census." if hits else "."))
    elif len(vc) == 1 and has(q.question, r"only|how many"):
        part = vc.index[0]
        R.answer(f"All {_n(vc.iloc[0])} of the {_n(len(parts))} features in the supplied 3D file tree-parts-view.geojson have "
                 f"baumteil = '{part}'.")
        if has(q.question, r"show|prove|mean|no crown|full service") and bounded:
            R.answer(f"{no(q.question)}That does not show the full service has no crown models: the supplied file is a bounded "
                     "native subset that must not be extrapolated to the full service"
                     + (", the 3D metadata says each tree model is split into trunk (Stamm) and crown (Krone)" if split else "")
                     + (f", and the service's hits count is {_n(nf)} features, exactly two per inventory point "
                        f"({_n(len(inv))})." if double else "."))


def h_3d_width(q, S, R, ctx):
    sc = quote_meta(S, R, INV_META, "Standard trunk and crown parts are scaled to the total-height attribute Hoehe",
                    r"Gesamthöhe")
    nm = quote_meta(S, R, INV_META, "The 3D object matches the height attribute and has a fitting width, which did not come "
                    "from measurements", r"nicht durch Messungen")
    yrs = inputs_years(S)
    lid = next((v for k, v in yrs.items() if "LiDAR" in k), None)
    if sc and nm:
        R.answer(f"{no(q.question)}The 3D crown width is not a measured canopy width: the 3D processing scales standard "
                 "trunk and crown parts to the tree's total-height attribute (Hoehe) and derives a matching width from that, "
                 "and the metadata says this width did not come from measurements.")
        R.answer("It must not be used for a clearance decision, which needs a field measurement"
                 + (f"; even the height input is LiDAR with Datenstand {lid}." if lid else "."))
    R.fact("Verdict: No. The 3D crown width is generated by scaling a standard tree model to the height attribute; it is "
           "not a measured canopy width, so it must not be used for a clearance decision"
           + (f" (the height input itself is LiDAR with Datenstand {lid})" if lid else "")
           + ". A clearance decision needs a field measurement.")
    quote_guide(S, R, "Model/drawing results are not verified present-day physical measurements", r"present-day")


def h_zspan(q, S, R, ctx):
    parts, inv = layer(S, PARTS), layer(S, INV)
    ps = src(S, PARTS)[0]
    m = re.search(r"\b(stamm|krone)\b", norm(q.question))
    part = next((p for p in parts["baumteil"].dropna().unique() if m and norm(p) == m.group(1)), m and m.group(1).title())
    for tid in ctx["ids"]:
        rows = parts[parts["baumnummer"].isin({tid, "BK_" + _reg_key(tid)})]
        if part:
            rows = rows[rows["baumteil"] == part]
        if rows.empty:
            R.fact(f"{tid}: no matching feature{' with baumteil ' + part if part else ''} in the supplied 3D view; it is a "
                   "bounded subset, so this does not show the part is missing from the full service.")
            continue
        for _, r in rows.iterrows():
            lo, hi = z_span(r.geometry)
            span, h = hi - lo, r.get("hoehe_baum_total")
            t = R.ev(ps, f"feature {r['id']} (baumnummer={r['baumnummer']}, baumteil={r['baumteil']})",
                     f"Z {fmt(lo, 3)} to {fmt(hi, 3)}; span {fmt(span)} m; hoehe_baum_total {h}")
            R.fact(f"{r['baumnummer']} {r['baumteil']} geometry: min Z = {lo!r}, max Z = {hi!r}; height span max(Z)-min(Z) = "
                   f"{fmt(span)} m [{t}]. Whole-tree height attribute hoehe_baum_total = {fmt(h)} m, so the "
                   f"{r['baumteil']} span is {fmt(h - span)} m shorter and equals {fmt(span / h * 100)}% of the whole-tree height.")
            if len(ctx["ids"]) == 1 and len(rows) == 1 and h and h == h:
                R.answer(f"The supplied {r['baumteil']} geometry of {r['baumnummer']} runs from Z = {fmt(lo, 4)} to Z = "
                         f"{fmt(hi, 4)}, a vertical extent of max(Z) - min(Z) = {fmt(span)} m.")
                R.answer(f"The whole-tree height attribute hoehe_baum_total is {fmt(h)} m, so the {r['baumteil']} part spans "
                         f"{fmt(h - span)} m less ({fmt(span / h * 100)}% of the tree height): it is only one scaled part of the "
                         "3D model, so its extent is not the tree height.")
        iv = inv[inv["baumnummer"] == rows.iloc[0]["baumnummer"]]
        if len(iv):
            ti = R.ev(src(S, INV)[0], f"properties.baumnummer={iv.iloc[0]['baumnummer']}",
                      f"hoehe {iv.iloc[0]['hoehe']} m")
            R.fact(f"Inventory record {iv.iloc[0]['baumnummer']}: hoehe = {fmt(iv.iloc[0]['hoehe'])} m [{ti}] (same attribute).")
    R.fact("The trunk part is only the lower part of the scaled model; its vertical extent is not the tree height, and the "
           "absolute Z values are model elevations, not a vertical-datum interpretation of the tree.")
    quote_guide(S, R, "Height extents are max(Z)-min(Z) within the named 3D part, not automatically whole-tree height",
                r"Height extents")
    quote_meta(S, R, INV_META, "Standard parts are scaled to the total-height attribute Hoehe", r"Gesamthöhe")


def h_xy(q, S, R, ctx):
    inv, inv2 = layer(S, INV), layer_lv95(S, INV)
    sid = src(S, INV)[0]
    dx = (inv2.geometry.x - inv["x"]).abs()
    dy = (inv2.geometry.y - inv["y"]).abs()
    r0 = inv.iloc[0]
    t = R.ev(sid, f"feature {r0['id']}: geometry.coordinates and properties.x / properties.y",
             f"lon/lat {r0.geometry.x}, {r0.geometry.y} vs x/y {r0['x']}, {r0['y']}")
    R.fact(f"Example {r0['baumnummer']}: GeoJSON coordinates (lon, lat) = ({r0.geometry.x}, {r0.geometry.y}) in degrees "
           f"(EPSG:4326); properties x = {r0['x']}, y = {r0['y']} [{t}].")
    R.fact(f"Transforming every inventory geometry from EPSG:4326 to EPSG:2056 (x/y order) reproduces properties x and y to "
           f"within {fmt(dx.max(), 3)} m (x) and {fmt(dy.max(), 3)} m (y), so x/y are Swiss LV95 (EPSG:2056) metres "
           "while the geometry is longitude/latitude degrees.")
    R.fact("Verdict: No. Degrees and metres cannot be mixed in one distance; transform the lon/lat geometry to EPSG:2056 "
           "first (or use x/y for every point) and then compute Euclidean metres for the distance test.")
    gq = quote_guide(S, R, "Transform native lon/lat from EPSG:4326 to EPSG:2056 with x/y order and use Euclidean metres",
                     r"x/y order")
    if max(dx.max(), dy.max()) < 1:
        rad = radius_m(q.question)
        R.answer(f"{no(q.question)}The inventory's x and y are Swiss LV95 (EPSG:2056) coordinates in metres, while the GeoJSON "
                 "coordinates are WGS84 longitude/latitude in degrees (EPSG:4326), so the two cannot be mixed in one distance "
                 "calculation.")
        R.answer("Transform the longitude/latitude geometry to EPSG:2056 with x/y order"
                 + (" as the reading guide specifies" if gq else "")
                 + f" (this reproduces x and y to within {fmt(max(dx.max(), dy.max()))} m) and then compute Euclidean metres"
                 + (f" for the {rad:g} m test." if rad else "."))


def _anchor(S, R, tid):
    reg, reg2 = layer(S, REG), layer_lv95(S, REG)
    hit = reg2.index[reg2["baumnummer"] == _reg_key(tid)]
    if not len(hit):
        R.fact(f"{tid}: not found in register.geojson baumnummer.")
        return None
    i = hit[0]
    p = reg2.geometry.loc[i]
    tag = R.ev(src(S, REG)[0], f"properties.baumnummer={_reg_key(tid)} (feature {reg.loc[i, 'id']})",
               f"anchor lon/lat {reg.geometry.loc[i].x}, {reg.geometry.loc[i].y}")
    R.fact(f"Anchor {_reg_key(tid)}: lon/lat ({reg.geometry.loc[i].x}, {reg.geometry.loc[i].y}) -> EPSG:2056 "
           f"E {fmt(p.x, 3)}, N {fmt(p.y, 3)} [{tag}].")
    return i, reg2.distance(p)


def h_radius(q, S, R, ctx):
    reg = layer(S, REG)
    rad = radius_m(q.question)
    a = _anchor(S, R, ctx["ids"][0])
    if a is None:
        return
    i, d = a
    sel = reg.loc[d <= rad + 1e-9].assign(dist=d[d <= rad + 1e-9]).sort_values("dist")
    out = d[d > rad + 1e-9].min()
    t = R.ev(src(S, REG)[0], f"all features within {fmt(rad, 0)} m of {_reg_key(ctx['ids'][0])} (EPSG:2056)",
             f"{len(sel)} records within {fmt(rad, 0)} m incl. anchor")
    R.fact(f"Register records within {fmt(rad, 2)} m (Euclidean, EPSG:2056, boundary included) of {_reg_key(ctx['ids'][0])}, "
           f"anchor included: {_n(len(sel))} [{t}]. Farthest selected record {fmt(sel['dist'].max())} m; nearest record "
           f"outside the circle {fmt(out)} m.")
    if len(sel) <= 30:
        R.fact("Selected records: " + "; ".join(
            f"{r.baumnummer} ({fmt(r.dist)} m, pflanzjahr {int(r.pflanzjahr) if r.pflanzjahr == r.pflanzjahr else 'null'})"
            for r in sel.itertuples()) + ".")
    y = year_threshold(q.question)
    if y:
        k = int((sel["pflanzjahr"] >= y).sum())
        nn = int(sel["pflanzjahr"].isna().sum())
        R.fact(f"Within the circle, planting year {y} or later: {_n(k)} of {_n(len(sel))} selected records = "
               f"{fmt(k / len(sel) * 100)}% (denominator = all selected records, anchor included; records with null "
               f"pflanzjahr in the circle: {nn}).")
        R.answer(f"Of the {_n(len(sel))} register records within {rad:g} m of {_reg_key(ctx['ids'][0])} (anchor included), "
                 f"{_n(k)} have a planting year of {y} or later, which is {fmt(k / len(sel) * 100)}% of all selected entries"
                 + (f" ({nn} selected records have no planting year and count in the denominator)." if nn else "."))
    else:
        R.answer(f"{_n(len(sel))} register records lie within {rad:g} m of {_reg_key(ctx['ids'][0])}, anchor included, "
                 "using Euclidean distance in EPSG:2056 with the boundary included (the farthest selected record is "
                 f"{fmt(sel['dist'].max())} m away and the nearest record outside the circle {fmt(out)} m).")
    quote_guide(S, R, "Euclidean metres in EPSG:2056, radius boundary included", r"include the radius boundary")
    quote_guide(S, R, "Hypothetical computations do not certify current ground conditions", r"Hypothetical computations")


def h_nearest(q, S, R, ctx):
    reg = layer(S, REG)
    a = _anchor(S, R, ctx["ids"][0])
    if a is None:
        return
    i, d = a
    d = d.drop(index=i).sort_values()
    j = d.index[0]
    t = R.ev(src(S, REG)[0], f"properties.baumnummer={reg.loc[j, 'baumnummer']} (feature {reg.loc[j, 'id']})",
             f"nearest other record, {fmt(d.iloc[0])} m away")
    R.fact(f"Nearest other register entry to {_reg_key(ctx['ids'][0])}: {reg.loc[j, 'baumnummer']} "
           f"({reg.loc[j, 'baumnamelat']}, strasse {reg.loc[j, 'strasse']}) at {fmt(d.iloc[0])} m "
           f"(unrounded {float(d.iloc[0])!r} m; Euclidean distance in EPSG:2056) [{t}]. Next: "
           + "; ".join(f"{reg.loc[k, 'baumnummer']} {fmt(v)} m" for k, v in d.iloc[1:3].items()) + ".")
    R.note("This is a straight-line planar distance between recorded points in the model, not a walking route or a "
           "verified ground measurement.")
    if d.iloc[1] > d.iloc[0]:
        R.answer(f"The nearest other register entry to {_reg_key(ctx['ids'][0])} is {reg.loc[j, 'baumnummer']} "
                 f"({reg.loc[j, 'baumnamelat']}" + (f", {reg.loc[j, 'strasse']}" if isinstance(reg.loc[j, 'strasse'], str) else "")
                 + f"), {fmt(d.iloc[0])} m away as a straight-line Euclidean distance in EPSG:2056.")
    quote_guide(S, R, "Transform lon/lat to EPSG:2056 with x/y order and use Euclidean metres", r"x/y order")


def h_objectid(q, S, R, ctx):
    m = re.search(r"objectid\s*(\d+)", norm(q.question))
    oid = int(m.group(1)) if m else 1
    reg, cr = layer(S, REG), layer(S, CROWN)
    rs, cs = src(S, REG)[0], src(S, CROWN)[0]
    rr, cc = reg[reg["objectid"] == oid], cr[cr["objectid"] == oid]
    if rr.empty or cc.empty:
        R.fact(f"objectid {oid} is missing from {'register' if rr.empty else 'crown drawing'}.")
        return
    tr = R.ev(rs, f"properties.objectid={oid}", f"objectid {oid} is baumnummer {rr.iloc[0]['baumnummer']}")
    tc = R.ev(cs, f"properties.objectid={oid}", f"objectid {oid} is baumnummer {cc.iloc[0]['baumnummer']}")
    R.fact(f"objectid {oid}: register baumnummer {rr.iloc[0]['baumnummer']} ({rr.iloc[0]['baumnamedeu']}) [{tr}]; crown drawing "
           f"baumnummer {cc.iloc[0]['baumnummer']} (objid {cc.iloc[0].get('objid')}) [{tc}].")
    same = rr.iloc[0]["baumnummer"] == cc.iloc[0]["baumnummer"]
    alt = reg[reg["baumnummer"] == cc.iloc[0]["baumnummer"]]
    if len(alt):
        ta = R.ev(rs, f"properties.baumnummer={cc.iloc[0]['baumnummer']}",
                  f"register objectid {alt.iloc[0]['objectid']} for {cc.iloc[0]['baumnummer']}")
        R.fact(f"The crown drawing's tree {cc.iloc[0]['baumnummer']} is register objectid {alt.iloc[0]['objectid']} "
               f"({alt.iloc[0]['baumnamedeu']}) [{ta}].")
    matched = int(cr["baumnummer"].isin(reg["baumnummer"]).sum())
    if not same and len(alt):
        R.answer(f"{no(q.question)}objectid {oid} is not a valid join: it is {rr.iloc[0]['baumnummer']} "
                 f"({rr.iloc[0]['baumnamedeu']}) in the register but {cc.iloc[0]['baumnummer']} in the crown drawing, and "
                 f"{cc.iloc[0]['baumnummer']} is register objectid {alt.iloc[0]['objectid']}.")
        R.answer(f"objectid is just each layer's own feature sequence, so inspect the shared tree number baumnummer instead "
                 f"({matched} of the {len(cr)} crown-drawing baumnummer values occur in the register).")
    R.fact(f"Verdict: {'valid' if same else 'not a valid match'}. objectid is a per-layer feature sequence (register "
           f"1 to {_n(reg['objectid'].max())}, crown drawing 1 to {_n(cr['objectid'].max())}), not a shared tree key. "
           f"Inspect baumnummer instead: {matched} of {len(cr)} crown-drawing baumnummer values occur in the register.")


def h_crown_valid(q, S, R, ctx):
    c2 = layer_lv95(S, CROWN)
    cs = src(S, CROWN)[0]
    bad = c2[~c2.is_valid]
    R.fact(f"Validity check of {len(c2)} crown-drawing polygons after transforming EPSG:4326 -> EPSG:2056 (geometry "
           f"otherwise unchanged): {len(bad)} invalid.")
    for _, r in bad.iterrows():
        t = R.ev(cs, f"feature {r['id']} (baumnummer={r['baumnummer']}, objectid={r['objectid']})",
                 f"invalid polygon: {explain_validity(r.geometry)[:60]}")
        R.fact(f"Invalid: baumnummer {r['baumnummer']} (objectid {r['objectid']}, objid {r.get('objid')}): "
               f"{explain_validity(r.geometry)} [{t}].")
    if len(bad):
        R.fact("Verdict: do not quietly drop it. Report the invalid row and either stop or give the area with the defect "
               "stated explicitly (e.g. 'area of the valid polygons, one invalid polygon excluded and named'); dropping it "
               "silently would under-report the union.")
    gq = quote_guide(S, R, "Do not repair invalid geometries or silently drop them", r"repair invalid")
    if len(bad) == 1 and gq:
        r = bad.iloc[0]
        why = re.sub(r"\[.*", "", explain_validity(r.geometry)).strip().lower()
        R.answer(f"Validating the {len(c2)} crown-drawing polygons in EPSG:2056, only tree {r['baumnummer']} (objectid "
                 f"{r['objectid']}) fails, with a {why}.")
        R.answer(f"{no(q.question)}Do not quietly drop it: the reading guide says not to repair invalid geometries or silently drop "
                 "them, so report the defect and either stop or state explicitly that this row is excluded from any area.")


def h_crown_area(q, S, R, ctx):
    c2 = layer_lv95(S, CROWN)
    cs = src(S, CROWN)[0]
    areas = {}
    for tid in ctx["ids"]:
        rows = c2[c2["baumnummer"] == _reg_key(tid)]
        if rows.empty:
            R.fact(f"{tid}: not in the supplied crown drawing view.")
            continue
        r = rows.iloc[0]
        areas[tid] = a = float(r.geometry.area)
        t = R.ev(cs, f"feature {r['id']} (baumnummer={r['baumnummer']})",
                 f"planar area {fmt(a)} m² in EPSG:2056")
        R.fact(f"{tid} crown footprint: planar area in EPSG:2056 = {fmt(a)} m² (unrounded {a!r}){'' if r.geometry.is_valid else ' INVALID geometry'} [{t}].")
    if len(areas) >= 2:
        big = max(areas, key=areas.get)
        R.fact(f"Largest: {big} with {fmt(areas[big])} m².")
        ids = list(areas)
        if len(ids) == 2 or has(q.question, r"larger is|than|differ"):
            a, b = ids[0], ids[1]
            R.fact(f"Difference {a} minus {b} from unrounded areas: {areas[a]!r} - {areas[b]!r} = {fmt(areas[a] - areas[b])} m².")
        else:
            R.fact("Differences from the largest (unrounded): " + "; ".join(
                f"{big} - {k} = {fmt(areas[big] - v)} m²" for k, v in areas.items() if k != big) + ".")
    quote_meta(S, R, REG_META, "Crown-diameter drawing for CAD export; register crown diameters are incomplete and only estimated",
               r"Kronendurchmesser im Baumkataster")
    if len(areas) == len(ctx["ids"]) >= 2:
        ids = list(areas)
        big = max(areas, key=areas.get)
        if has(q.question, r"larger is|how many square|differ|than") and len(ids) == 2:
            a, b = ids
            word = "larger" if areas[a] >= areas[b] else "smaller"
            R.answer(f"{a}'s supplied crown footprint is {fmt(abs(areas[a] - areas[b]))} m² {word} than {b}'s, calculated from "
                     f"the unrounded planar areas in EPSG:2056 ({fmt(areas[a], 4)} m² minus {fmt(areas[b], 4)} m²).")
        else:
            R.answer(f"{big} has the largest supplied crown footprint, with a planar area of {fmt(areas[big])} m² in EPSG:2056 ("
                     + ", ".join(f"{k} {fmt(v)} m²" for k, v in areas.items() if k != big) + ").")


def h_crown_total(q, S, R, ctx):
    c, c2, reg = layer(S, CROWN), layer_lv95(S, CROWN), layer(S, REG)
    cs = src(S, CROWN)[0]
    valid = c2[c2.is_valid]
    bb = raw_bbox(S, CROWN)
    fb = [round(float(v), 6) for v in c.total_bounds]
    t = R.ev(cs, "top-level bbox and features", f"bbox {bb}; {len(c)} features")
    R.fact(f"crown-drawing-view.geojson: top-level bbox {bb} (service-wide extent) but only {len(c)} features "
           f"(feature bounds {fb}) [{t}]; the register has {_n(len(reg))} records.")
    tag = R.ev(cs, "all features, planar area in EPSG:2056", f"summed area of {len(c2)} polygons {fmt(c2.area.sum())} m²")
    R.fact(f"Summed planar area of all {len(c2)} supplied polygons (EPSG:2056): {fmt(c2.area.sum())} m²; of the "
           f"{len(valid)} valid ones: {fmt(valid.area.sum())} m²; union of the valid ones (overlaps counted once): "
           f"{fmt(union_all(valid.geometry.values).area)} m²; invalid: "
           + (", ".join(c2.loc[~c2.is_valid, "baumnummer"]) or "none") + f" [{tag}].")
    R.fact("Verdict: No. The summed area covers only this bounded subset of drawn crowns, not the city; the circles are "
           "drawn from estimated (or default) crown diameters, not measured canopy; a plain sum would double count "
           f"overlapping crowns (overlap here {fmt(valid.area.sum() - union_all(valid.geometry.values).area)} m²); and the bbox describes the service extent, not the features supplied.")
    gb = quote_guide(S, R, "A service-wide bbox in a bounded response does not override its scope", r"bbox")
    est = quote_meta(S, R, REG_META, "Register crown diameters are incomplete, irregularly updated and only estimated",
                     r"Kronendurchmesser im Baumkataster")
    dft = quote_meta(S, R, REG_META, "Trees without a crown diameter are drawn with a default diameter", r"kein Kronendurchmesser")
    md = re.search(r"Durchmesser von (\d+(?:\.\d+)?)\s*m", dft or "")
    if gb and est:
        bad = list(c2.loc[~c2.is_valid, "baumnummer"])
        R.answer(f"{no(q.question)}The {len(c2)} supplied crown polygons sum to {fmt(c2.area.sum())} m² in EPSG:2056"
                 + (f" ({fmt(valid.area.sum())} m² for the {len(valid)} valid ones, with {', '.join(bad)} invalid)" if bad else "")
                 + ", but that is not the city's canopy cover: the file is a bounded subset, and its service-wide bbox does "
                 "not widen that scope.")
        R.answer("The polygons are also CAD circles drawn from estimated crown diameters"
                 + (f" (a default of {md.group(1)} m when none exists)" if md else "") + ", not measured canopy.")


def h_position(q, S, R, ctx):
    p2, reg = layer_lv95(S, POS), layer(S, REG)
    s = quote_meta(S, R, REG_META, "Position-symbol layer: the tree location drawn as a circle of fixed radius for CAD export",
                   r"Kreis", r"Radius")
    m = re.search(r"(\d+(?:\.\d+)?)\s*cm\s*Radius", s or "")
    rad = np.sqrt(p2.area / np.pi)
    t = R.ev(src(S, POS)[0], "all features, polygon area in EPSG:2056",
             f"equivalent radius {fmt(rad.min(), 3)} to {fmt(rad.max(), 3)} m")
    R.fact((f"The circles represent a symbol radius of {m.group(1)} cm ({fmt(float(m.group(1)) / 100)} m) per the register "
            "catalogue. " if m else "") + f"Measured from the {len(p2)} supplied polygons in EPSG:2056 the equivalent radius "
           f"sqrt(area/pi) is {fmt(rad.min(), 3)} to {fmt(rad.max(), 3)} m (median {fmt(rad.median(), 3)} m); the spread comes from "
           f"6-decimal lon/lat coordinate rounding of a tiny circle [{t}].")
    trunk = [c for c in reg.columns if re.search(r"stamm|umfang|trunk", c, re.I)]
    if m:
        R.answer(f"The circles in the position drawing are CAD symbols with a fixed radius of {m.group(1)} cm ({fmt(float(m.group(1)) / 100)} m), drawn at each tree "
                 f"position for CAD export, according to the register metadata; measured from the {len(p2)} supplied polygons "
                 f"in EPSG:2056 they come out at about {fmt(rad.min())} to {fmt(rad.max())} m because of coordinate rounding.")
        R.answer(f"{no(q.question)}It is not a measured trunk radius: the symbol is the same for every tree"
                 + ("" if trunk else ", and the register has no trunk-size field") + ".")
    R.fact("Verdict: No. It is a uniform CAD drawing symbol for the position, the same for every tree, not a measured "
           "trunk radius" + ("" if trunk else "; neither the register nor the symbol layer has a trunk diameter or "
                             "circumference field") + ".")
    quote_guide(S, R, "Model/drawing results are not verified present-day physical measurements", r"present-day")
