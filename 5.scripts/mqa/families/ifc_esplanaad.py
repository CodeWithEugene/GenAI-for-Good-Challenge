"""Esplanades / Maleva 18 IFC example building (1807_EP_AR_v18.ifc) plus the Estonian modelling-requirements
workbook. Space IDs are IfcSpace.Name, flat labels AR_Ruum.722_Eluruumi_number, area labels AR_Ruum.120_Pindala
(decimal-comma strings). Geometry is model-world, converted to metres.
"""
from __future__ import annotations

import re

from ..core import Question, Retrieval, Sources, fmt, norm
from . import _ifc_esplanaad_answers as A
from . import _ifc_esplanaad_model as M
from . import _ifc_esplanaad_topics as T
from ._ifc_esplanaad_topics import GUIDE, IFC, XLSX, area_status, ploc, sloc

SPACE_WORDS = r"(?:rooms?|spaces?|corridors?)"


def match(q: Question) -> bool:
    return Sources(q.source_ids).has(IFC)


def _spaces_in(text: str, path: str) -> list[str]:
    names = {s["name"] for s in M.spaces(path)}
    out = []
    for m in re.finditer(SPACE_WORDS + r"\s+((?:[\w-]+)(?:\s*(?:,|and|&)\s*[\w-]+)*)", text):
        for tok in re.split(r"\s*(?:,|and|&)\s*", m.group(1)):
            if tok in names and tok not in out:
                out.append(tok)
    return out


def _storeys_in(text: str, path: str) -> list[str]:
    hits = []
    for s in M.storeys(path):
        m = re.search(r"(?<![\w.])" + re.escape(s["name"].lower()) + r"(?![\w])", text)
        if m:
            hits.append((m.start(), s["name"]))
    return [n for _, n in sorted(hits)]


def _space_detail(S, R, path, s):
    t = R.ev(S.sid(IFC), ploc(s, "120_Pindala, 115_Kategooria, 125_Turvatsoon, 722"),
             f"{s['name']}: area label '{M.ar(s, '120')}', flat '{M.ar(s, '722')}'")
    R.fact(f"Space {s['name']} ({sloc(s)}, LongName {s['long']}) is aggregated by storey {s['storey']}; "
           f"Pset_SpaceCommon.Category = '{s['category']}'; AR_Ruum: 120_Pindala = '{M.ar(s, '120')}' "
           f"({area_status(M.ar(s, '120'))}), 115_Kategooria = '{M.ar(s, '115')}', 125_Turvatsoon = "
           f"'{M.ar(s, '125')}', 720 heated = {M.ar(s, '720')}, 722 flat label = '{M.ar(s, '722')}' [{t}].")


def _geometry(S, R, path, names, text):
    sid = S.sid(IFC)
    geo = {n: M.body(path, n) for n in names}
    for n, g in geo.items():
        s = M.space(path, n)
        b = g["bbox"]
        w, d = b[2] - b[0], b[3] - b[1]
        t = R.ev(sid, f"{sloc(s)}, Body representation (IfcFacetedBrep), world coordinates",
                 f"footprint {fmt(g['fp'].area)} m², Z {fmt(g['zmin'])}-{fmt(g['zmax'])} m")
        R.fact(f"Space {n} Body geometry (model-world, metres): horizontal footprint (union of XY-projected "
               f"triangles, {g['holes']} holes) = {fmt(g['fp'].area)} m² (unrounded {g['fp'].area:.4f}); world-XY "
               f"bounding rectangle = {fmt(w)} m x {fmt(d)} m = {fmt(M.bbox_area(b))} m² (unrounded "
               f"{M.bbox_area(b):.4f}); Z min = {fmt(g['zmin'])} m, Z max = {fmt(g['zmax'])} m, vertical span = "
               f"{fmt(g['zmax'] - g['zmin'])} m [{t}].")
        alt = M.footprint_curve_area(path, n)
        if alt is not None:
            R.fact(f"Cross-check for {n}: the separate FootPrint polyline placed in world coordinates gives "
                   f"{fmt(alt)} m² (same as the Body footprint to {abs(alt - g['fp'].area):.1e} m²).")
        if re.search(r"bounding|rectangle|overstat", text):
            over = M.bbox_area(b) - g["fp"].area
            R.fact(f"Using the bounding rectangle as floor area for {n} would overstate the footprint: "
                   f"{fmt(M.bbox_area(b))} - {fmt(g['fp'].area)} = {fmt(over)} m², i.e. "
                   f"{fmt(over / g['fp'].area * 100)}% of the footprint (the space is not rectangular).")
        lab = M.parse_area(M.ar(s, "120"))
        if re.search(r"label|reported|recorded|18-5|replace|correct", text):
            R.fact(f"Space {n}: geometric footprint {fmt(g['fp'].area)} m² versus source label 120_Pindala "
                   f"'{M.ar(s, '120')}' ({area_status(M.ar(s, '120'))})"
                   + (f"; difference {fmt(g['fp'].area - lab)} m²." if lab is not None else
                      ". The label stays invalid in the source; the geometry is a separate computed value."))
    if len(names) >= 2 and re.search(r"touch|separat|distance|apart|adjacent|walk", text):
        a, b = geo[names[0]]["fp"], geo[names[1]]["fp"]
        R.fact(f"Footprints of {names[0]} and {names[1]}: {'they touch or overlap' if a.intersects(b) else 'they do not touch'}"
               f" (intersection area {fmt(a.intersection(b).area)} m²); shortest planar separation = "
               f"{fmt(a.distance(b))} m (unrounded {a.distance(b):.4f} m).")
        R.note("A straight-line gap between two footprints is not a walking route: the model's space geometry says "
               "nothing about doors, openings or circulation between the rooms (the export has space boundaries "
               f"'{M.export_option(path, 'IFC Space boundaries')}'), and the gap is likely wall thickness.")
    rate = re.search(r"€\s*(\d+(?:\.\d+)?)\s*(?:per|/)\s*m", text)
    if rate and names:
        r = float(rate.group(1))
        area = geo[names[0]]["fp"].area
        cost = area * r
        R.fact(f"Charge at €{rate.group(1)} per m² of {names[0]}'s footprint: {area:.4f} m² x {rate.group(1)} = "
               f"€{fmt(cost)} (rounded at the end).")
        for bm in re.finditer(r"€\s*([\d,]+(?:\.\d+)?)(?![\d.,])(?!\s*(?:per|/)\s*m)", text):
            bud = float(bm.group(1).replace(",", ""))
            if bud != r:
                R.fact(f"A €{fmt(bud, 0)} budget is {'sufficient' if bud >= cost else 'NOT sufficient'}: "
                       f"{'margin' if bud >= cost else 'shortfall'} €{fmt(abs(bud - cost))}.")
        R.note("This is a hypothetical rule applied to modelled geometry, not a quote or a measured surface.")


def _phase(S, R, path, wb):
    p = M.project_info(path)
    t = R.ev(S.sid(IFC), f"IfcProject #{p['id']} '{p['name']}', attribute Phase", f"Phase = '{p['phase']}'")
    fn = M.header(path)["FILE_NAME"].split(",")
    t2 = R.ev(S.sid(IFC), "header FILE_NAME, timestamp field", f"export timestamp {fn[1].strip(chr(39) + ' ')}")
    R.fact(f"IfcProject.Phase = '{p['phase']}' (Estonian 'eelprojekt' = preliminary design) [{t}]; the export "
           f"header FILE_NAME timestamp is {fn[1].strip()} [{t2}]. The file does not label itself as as-built.")
    if wb:
        hdr = next(((r, v) for r, v in M.workbook_rows(wb, T.SHEET) if v.get("F") == "Näide"), None)
        if hdr:
            ph = [hdr[1][c] for c in "GHIJK" if c in hdr[1]]
            tw = R.ev(S.sid(XLSX), f"sheet {T.SHEET}, row {hdr[0]} (G{hdr[0]}:K{hdr[0]})", "phase columns " + ", ".join(ph))
            R.note(f"The workbook tracks requirements by design phase columns {', '.join(ph)} [{tw}]; "
                   f"'{p['phase']}' corresponds to the EP stage, an early design stage.")
    _guide(S, R)


def _guide(S, R):
    if S.has(GUIDE):
        g = S.text(GUIDE)
        m = re.search(r"The workbook describes[^.]*\.\s*Neither[^.]*\.", g)
        if m:
            t = R.ev(S.sid(GUIDE), "SourceGuide.txt, scope sentence", m.group(0)[:88])
            R.note(f"Source guide: \"{m.group(0)}\" [{t}].")


def _security(S, R, path, s, wb):
    vals = [M.ar(x, "125") for x in M.spaces(path)]
    n = sum(v == M.ar(s, "125") for v in vals)
    R.ev(S.sid(IFC), ploc(s, "125_Turvatsoon"), f"{s['name']} 125_Turvatsoon = '{M.ar(s, '125')}'; same on {n} of {len(vals)}")
    R.fact(f"{n} of {len(vals)} spaces have AR_Ruum.125_Turvatsoon = '{M.ar(s, '125')}', so the value is an unset "
           f"default, not a zone assignment; it does not state that access is unrestricted or public.")
    if wb and (rq := M.requirement(wb, T.SHEET, "125")):
        r, v = rq
        tw = R.ev(S.sid(XLSX), f"sheet {T.SHEET}, row {r} (F{r}, L{r})", f"125_Turvatsoon example '{v.get('F')}', set by security concept")
        R.note(f"The workbook says 125_Turvatsoon is the security zone assigned to the room, filled in according to "
               f"the building's security concept (example value '{v.get('F')}') [{tw}]. The sources contain no "
               f"security concept or access policy, so public access cannot be inferred.")


def _energy(S, R, path, wb):
    T.heated_counts(S, R, path, wb)
    R.fact("The sources contain only design-model flags (720 heated, 721 room-temperature) and area labels: no "
           "metered or billed energy, no kWh values, no heating system performance or climate data, and no "
           "energy-efficiency rating. Annual heating consumption in kWh or an energy class cannot be derived.")
    _guide(S, R)


def _overview(S, R, path, wb):
    p = M.project_info(path)
    R.fact(f"Model: project '{p['name']}', phase '{p['phase']}', {len(M.spaces(path))} IfcSpace entities.")
    T.units_schema(S, R, path)
    T.storey_list(S, R, path)
    T.category_counts(S, R, path)
    _guide(S, R)


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    path = str(S.path(IFC))
    wb = str(S.path(XLSX)) if S.has(XLSX) else None
    text = norm(q.question)
    names = _spaces_in(text, path)
    sts = _storeys_in(text, path)
    done = False
    if re.search(r"schema|unit", text) and not re.search(r"unit error", text):
        T.units_schema(S, R, path); done = True
    if re.search(r"unit error", text):
        T.site_offset(S, R, path)
        T.storey_list(S, R, path, sts)
        R.note("A non-zero world Z for a space on a storey with elevation 0 is explained by the site placement "
               "offset, not by a unit error: the length unit is declared explicitly and geometry is converted to metres.")
        done = True
    elif re.search(r"storey|elevation|level|aggregat", text) and sts and not re.search(r"\b(sum|total|subtotal)\b", text):
        T.storey_list(S, R, path, sts); done = True
        for n in sts:
            if not next(s for s in M.storeys(path) if s["name"] == n)["spaces"]:
                T.storey_contents(S, R, path, n)
    if re.search(r"categor", text) and re.search(r"divided|how many|count|across|distribut|inventory", text) \
            and not names:
        T.category_counts(S, R, path); done = True
    if re.search(r"kwh|energy|consumption|rating", text):
        _energy(S, R, path, wb); done = True
    elif re.search(r"heated|unheated", text):
        T.heated_counts(S, R, path, wb); done = True
    flat = re.search(r"flat[- ]label\s+[\"']?([\w-]*\d[\w-]*)", text)
    if flat or re.search(r"apartment|flat-label|flat label", text):
        cats = [c for c in {s["category"] for s in M.spaces(path) if s["category"]} if c.lower() in text]
        T.flat_labels(S, R, path, flat.group(1) if flat else None, cats, wb); done = True
    if wb and re.search(r"name matching|property-name|property name|join|mismatch", text):
        T.name_mismatch(S, R, path, wb); done = True
    if re.search(r"netfloorarea|typed|base quantit", text):
        T.netfloorarea(S, R, path, wb); done = True
    if wb and re.search(r"requirements? (sheet|workbook)|copied", text) and not re.search(r"typed", text):
        T.requirement_example(S, R, wb); done = True
    if re.search(r"as-built|phase", text):
        _phase(S, R, path, wb); done = True
    if re.search(r"\b(sum|total|subtotal)\b", text) and sts and not flat:
        for n in sts:
            T.storey_area_sum(S, R, path, n)
        done = True
    for n in names:
        s = M.space(path, n)
        _space_detail(S, R, path, s)
        if re.search(r"115_kategooria|merge|standard space category", text):
            T.category_vs_custom(S, R, path, s, wb)
        if re.search(r"security|turvatsoon|public access", text):
            _security(S, R, path, s, wb)
        done = True
    if names and re.search(r"footprint|bounding|rectangle|geometr|body|touch|separat|z coordinate|vertical|"
                           r"per m|area of corridor|recorded area", text):
        _geometry(S, R, path, names, text)
    if names and re.search(r"replace|correct|repair|authoris", text):
        R.note("The Context says invalid area labels remain invalid: a geometric footprint is a separately computed "
               "value and does not authorise rewriting the source label; report it alongside the unrepaired label.")
    if names and re.search(r"recorded area|inventory", text):
        R.note("The inventory question is answered by the IFC export (the space's own AR_Ruum.120_Pindala label, "
               "and its geometry), not by the requirements workbook, which only specifies what to model.")
    if not done:
        _overview(S, R, path, wb)
        return
    cats = [c for c in {s["category"] for s in M.spaces(path) if s["category"]} if c.lower() in text]
    try:
        A.compose(R, S, path, wb, text, names, sts, flat.group(1) if flat else None, cats)
    except Exception:  # noqa: BLE001 - a failed composition must fall back to the model, never crash retrieval
        R.answers.clear()
