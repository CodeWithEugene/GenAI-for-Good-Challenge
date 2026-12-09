"""Inventory, units, storey and requirements-versus-export findings for the Esplanades family."""
from __future__ import annotations

import re
from collections import Counter

from ..core import fmt
from . import _ifc_esplanaad_model as M

IFC = "1807_EP_AR_v18.ifc"
XLSX = "Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx"
GUIDE = "SourceGuide.txt"
SHEET = "AR_Ruum"


def sloc(s: dict) -> str:
    return f"IfcSpace #{s['id']} Name='{s['name']}' (GlobalId {s['guid']})"


def ploc(s: dict, prop: str) -> str:
    return f"IfcPropertySet #{s['ar_id']} AR_Ruum of IfcSpace #{s['id']} '{s['name']}', property {prop}"


def prop_type(path: str, s: dict, code: str) -> str:
    """IFC value type of an AR_Ruum property, e.g. IfcLabel."""
    for p in M.model(path).by_id(s["ar_id"]).HasProperties:
        if p.Name.startswith(code + "_") and p.NominalValue is not None:
            return p.NominalValue.is_a()
    return "?"


def area_status(label) -> str:
    v = M.parse_area(label)
    return f"valid, {fmt(v)} m²" if v is not None else "INVALID (not a decimal-comma number; left unrepaired)"


# ---------------------------------------------------------------- schema, units, storeys

def units_schema(S, R, path):
    sid = S.sid(IFC)
    u = M.units(path)
    schema = M.header(path)["FILE_SCHEMA"].strip("()'")
    t1 = R.ev(sid, "header FILE_SCHEMA", f"schema {schema}")
    lid, ltxt = u.get("LENGTHUNIT", (None, "?"))
    aid, atxt = u.get("AREAUNIT", (None, "?"))
    vid, vtxt = u.get("VOLUMEUNIT", (None, "?"))
    t2 = R.ev(sid, f"IfcSIUnit #{lid} and #{aid} (IfcUnitAssignment)", f"length unit {ltxt}; area unit {atxt}")
    R.fact(f"The file declares schema {schema} [{t1}]. Project units: length = {ltxt} (#{lid}), area = {atxt} "
           f"(#{aid}), volume = {vtxt} (#{vid}) [{t2}].")
    R.fact(f"Area and length are declared by separate unit entries: lengths and coordinates are in {ltxt}, "
           f"but area measures are in {atxt}. So area values must NOT be converted from square millimetres just "
           f"because coordinates use millimetres; only length values (coordinates, storey elevations) need the "
           f"{ltxt} -> metre conversion (factor {M.length_scale(path)}).")


def storey_list(S, R, path, named=()):
    sid = S.sid(IFC)
    k = M.length_scale(path)
    sts = M.storeys(path)
    lines = [f"{s['name']} (#{s['id']}): elevation {s['elev_raw']:g} raw (project length unit) = "
             f"{fmt(s['elev_raw'] * k)} m; IfcSpace children via aggregation: {s['spaces']}" for s in sts]
    with_sp = [s for s in sts if s["spaces"]]
    t = R.ev(sid, "IfcBuildingStorey entities, Elevation attribute and IfcRelAggregates",
             f"{len(sts)} storeys, {len(with_sp)} with aggregated IfcSpace; raw elevations in mm")
    R.fact(f"The file contains {len(sts)} IfcBuildingStorey entities [{t}]:\n  " + "\n  ".join(lines))
    if len(named) == 1:
        st = next(s for s in sts if s["name"] == named[0])
        if st["spaces"]:
            R.ev(sid, f"IfcBuildingStorey #{st['id']} '{st['name']}', Elevation", f"Elevation {st['elev_raw']:g} (mm)")
    R.fact(f"{len(with_sp)} of {len(sts)} storeys have IfcSpace children through aggregation "
           f"({', '.join(s['name'] for s in with_sp)}); {len(sts) - len(with_sp)} have none "
           f"({', '.join(s['name'] for s in sts if not s['spaces'])}).")
    by = {s["name"]: s for s in sts}
    if len(named) >= 2:
        a, b = by[named[0]], by[named[1]]
        lo, hi = sorted((a, b), key=lambda s: s["elev_raw"])
        d = (hi["elev_raw"] - lo["elev_raw"]) * k
        t2 = R.ev(sid, f"IfcBuildingStorey #{lo['id']} and #{hi['id']}, Elevation",
                  f"{lo['name']} {lo['elev_raw']:g}, {hi['name']} {hi['elev_raw']:g} (mm)")
        R.fact(f"{hi['name']} is {fmt(d)} m above {lo['name']}: ({hi['elev_raw']:g} - {lo['elev_raw']:g}) mm x "
               f"{k} = {fmt(d)} m [{t2}]. The raw elevation {hi['elev_raw']:g} is in millimetres, not metres.")
    return by


def storey_contents(S, R, path, name):
    st = next((s for s in M.storeys(path) if s["name"] == name), None)
    if not st:
        return
    sid = S.sid(IFC)
    types = ", ".join(f"{n} {t}" for t, n in list(st["types"].items())[:6])
    t = R.ev(sid, f"IfcBuildingStorey #{st['id']} '{name}', IfcRelContainedInSpatialStructure",
             f"{st['contained']} contained elements, {st['spaces']} IfcSpace")
    roofs = st["types"].get("IfcRoof", 0)
    R.fact(f"Storey {name} has {st['spaces']} aggregated IfcSpace children but contains {st['contained']} building "
           f"elements ({types}) [{t}]" + (f", including {roofs} IfcRoof elements." if roofs else "."))
    if not st["spaces"]:
        R.fact(f"An empty space list for {name} does not prove there is no roof: spaces are rooms, while roof "
               f"elements are separate entities contained in the storey.")


def site_offset(S, R, path):
    sid = S.sid(IFC)
    si = M.site_info(path)
    k = M.length_scale(path)
    t = R.ev(sid, f"IfcSite #{si['id']} placement IfcCartesianPoint #{si['loc_id']}",
             f"site placement Z = {si['loc'][2]:g} mm = {fmt(si['loc'][2] * k)} m")
    R.fact(f"The IfcSite placement (#{si['loc_id']}) is offset to Z = {si['loc'][2]:g} mm = {fmt(si['loc'][2] * k)} m "
           f"in model-world coordinates (site RefElevation {si['ref_elev']:g} mm) [{t}]. Storey elevations are "
           f"relative to this placement, so a storey with elevation 0 has world Z = {fmt(si['loc'][2] * k)} m.")


# ---------------------------------------------------------------- space inventory

def category_counts(S, R, path):
    sp = M.spaces(path)
    c = Counter(s["category"] or "(missing)" for s in sp)
    t = R.ev(S.sid(IFC), "Pset_SpaceCommon.Category on every IfcSpace",
             f"{len(sp)} spaces: " + ", ".join(f"{v} {k}" for k, v in c.most_common()))
    R.fact(f"{len(sp)} IfcSpace entities by Pset_SpaceCommon.Category [{t}]: " +
           "; ".join(f"{k} = {v}" for k, v in c.most_common()) + f" (sum {sum(c.values())}).")
    R.note("These are counts of modelled spaces (rooms), not apartments: one apartment consists of several spaces.")


def heated_counts(S, R, path, wb):
    sp = M.spaces(path)
    key = M.ar_key(sp[0], "720")
    c = Counter(repr(M.ar(s, "720")) for s in sp)
    t = R.ev(S.sid(IFC), f"AR_Ruum.{key} on every IfcSpace", f"True {c.get('True', 0)}, False {c.get('False', 0)}")
    R.fact(f"AR_Ruum.{key} (heated-area flag, IfcBoolean): True (heated) = {c.get('True', 0)}, "
           f"False (explicitly unheated) = {c.get('False', 0)}, missing = "
           f"{len(sp) - c.get('True', 0) - c.get('False', 0)}, of {len(sp)} spaces [{t}].")
    if wb:
        rq = M.requirement(wb, SHEET, "720")
        if rq:
            tw = R.ev(S.sid(XLSX), f"sheet {SHEET}, row {rq[0]} (B{rq[0]}, L{rq[0]})", f"{rq[1].get('B')}: {rq[1].get('L')}")
            R.note(f"The workbook defines {rq[1].get('B')} as an IfcBoolean answering '{rq[1].get('L')}' "
                   f"(Is it a heated area?) [{tw}]: a design classification flag, not a meter reading.")
    R.note("The model holds no metered or billed heating data, so the flags are not evidence of heating use.")


def flat_labels(S, R, path, label=None, cats=(), wb=None):
    sid = S.sid(IFC)
    sp = M.spaces(path)
    key = M.ar_key(sp[0], "722")
    vals = [str(M.ar(s, "722") or "").strip() for s in sp]
    dash = sum(v == "-" for v in vals)
    blank = sum(v == "" for v in vals)
    distinct = sorted({v for v in vals if v not in ("", "-")}, key=lambda v: (len(v), v))
    t = R.ev(sid, f"AR_Ruum.{key} on every IfcSpace", f"{len(sp)} IfcSpace; {len(distinct)} distinct flat labels, {dash} '-'")
    if label is None:
        R.fact(f"IfcSpace count = {len(sp)}. Distinct nonblank AR_Ruum.{key} values excluding '-' = "
               f"{len(distinct)} ({distinct[0]} to {distinct[-1]}); {dash} spaces carry the '-' placeholder, "
               f"{blank} are blank [{t}].")
        R.note("Counting IfcSpace entities does not give the number of apartments: each space is a room, and "
               "an apartment is several spaces sharing one flat label. Distinct flat labels are an indicative "
               "count only: they are labels typed into the model, not verified dwellings, and a label can also "
               "be assigned to non-residential spaces (e.g. a corridor).")
        if wb and (rq := M.requirement(wb, SHEET, "722")):
            tw = R.ev(S.sid(XLSX), f"sheet {SHEET}, row {rq[0]} (L{rq[0]})", str(rq[1].get("L"))[:80])
            R.note(f"Workbook definition of {rq[1].get('B')}: {rq[1].get('L')} [{tw}].")
        return
    sel = [s for s in sp if str(M.ar(s, "722") or "").strip() == label]
    t = R.ev(sid, f"AR_Ruum.{key} = '{label}'", f"{len(sel)} spaces: " + ", ".join(s["name"] for s in sel))
    rows = [f"{s['name']} ({s['long']}, IfcSpace #{s['id']}, category {s['category']}, 120_Pindala "
            f"'{M.ar(s, '120')}')" for s in sel]
    for s in sel[:6]:
        R.ev(sid, ploc(s, "120_Pindala, 722"),
             f"{s['name']}: label '{M.ar(s, '120')}', flat '{label}', {s['category']}")
    R.fact(f"Spaces with AR_Ruum.{key} = '{label}' ({len(sel)}) [{t}]: " + "; ".join(rows) + ".")
    miss = [s["name"] for s in sel if not s["name"].startswith(f"{label}-")]
    if miss:
        R.fact(f"A room-name-prefix filter ('{label}-...') would miss {', '.join(miss)}, which carries flat label "
               f"'{label}' but a different name.")
    tot = [M.parse_area(M.ar(s, "120")) for s in sel]
    R.fact(f"Unfiltered flat-label selection: sum of valid 120_Pindala labels = "
           f"{fmt(sum(v for v in tot if v is not None))} m² over {sum(v is not None for v in tot)} valid entries"
           + (f" ({len(tot) - sum(v is not None for v in tot)} invalid)" if None in tot else "") + ".")
    for cat in cats:
        sub = [s for s in sel if s["category"] == cat]
        v = [M.parse_area(M.ar(s, "120")) for s in sub]
        R.fact(f"With Pset_SpaceCommon.Category = '{cat}' also required: {', '.join(s['name'] for s in sub)}; "
               f"sum = {' + '.join(fmt(x, 1) for x in v if x is not None)} = {fmt(sum(x for x in v if x is not None))} m². "
               f"Excluded by the category filter: " +
               (", ".join(f"{s['name']} ({s['long']}, {s['category']}, '{M.ar(s, '120')}')" for s in sel
                          if s not in sub) or "none") + ".")
    R.note("Area labels are custom AR_Ruum.120_Pindala strings; a sum of them is an indicative schedule, not a "
           "certified net floor area.")


def storey_area_sum(S, R, path, name):
    sid = S.sid(IFC)
    sel = [s for s in M.spaces(path) if s["storey"] == name]
    good = [(s, M.parse_area(M.ar(s, "120"))) for s in sel]
    ok = [(s, v) for s, v in good if v is not None]
    bad = [s for s, v in good if v is None]
    st = next(s for s in M.storeys(path) if s["name"] == name)
    t = R.ev(sid, f"IfcBuildingStorey #{st['id']} '{name}' aggregated IfcSpace, AR_Ruum.120_Pindala",
             f"{len(sel)} spaces, {len(ok)} valid labels, sum {fmt(sum(v for _, v in ok))} m²")
    R.fact(f"{name}: {len(sel)} spaces aggregated; {len(ok)} have valid decimal-comma 120_Pindala labels, "
           f"summing to {fmt(sum(v for _, v in ok))} m² [{t}].")
    if bad:
        tb = [R.ev(sid, ploc(s, "120_Pindala"), f"{s['name']} label '{M.ar(s, '120')}'") for s in bad[:3]]
        R.fact(f"Invalid labels on {name} ({len(bad)}), left unrepaired and excluded: " +
               "; ".join(f"{s['name']} ({s['long']}) = '{M.ar(s, '120')}'" for s in bad) +
               f" [{', '.join(tb)}]. " + ("A complete total is therefore not possible without repairing source values."
                                          if any(not re.fullmatch(r"0+([.,]0+)?", str(M.ar(s, '120')).strip())
                                                 for s in bad) else
                                          "These are zero placeholders written with a decimal point; they would add "
                                          "nothing to the sum either way."))
    else:
        R.fact(f"All {len(sel)} labels on {name} are valid, so the total is complete.")
    R.note("This is an indicative worksheet sum of custom area labels, not a certified net floor area: the export "
           "has no typed NetFloorArea quantity.")


# ---------------------------------------------------------------- requirements versus export

def name_mismatch(S, R, path, wb):
    s0 = M.spaces(path)[0]
    pairs = []
    for r, vals in M.workbook_rows(wb, SHEET):
        b = str(vals.get("B", ""))
        if re.match(r"\d{3}_", b) and not vals.get("D"):
            mk = M.ar_key(s0, b[:3])
            pairs.append((r, b, mk))
    focus = [p for p in pairs if p[1].startswith("720")] or pairs[:1]
    for r, b, mk in focus:
        tw = R.ev(S.sid(XLSX), f"sheet {SHEET}, cell B{r}", f"requirement name {b}")
        tm = R.ev(S.sid(IFC), ploc(s0, mk), f"model property name AR_Ruum.{mk}")
        R.fact(f"Heated-area requirement name in the workbook: '{b}' (property set AR_Ruum) [{tw}]; model property: "
               f"AR_Ruum.'{mk}' [{tm}]. They differ ({'hyphen vs underscore' if b.replace('-', '_') == mk else 'spelling'}),"
               f" so exact name matching would fail to join them.")
    others = [f"'{b}' vs '{mk}'" for _, b, mk in pairs if b != mk and not b.startswith("720")]
    if others:
        R.fact("Same pattern in other AR_Ruum fields: " + "; ".join(others) + ".")
    R.note("Handling: normalise names (hyphen/underscore, case) and join on the property set plus the numeric code "
           "(e.g. 720), then check the data type (IfcBoolean) and review the mapping, rather than relying on exact "
           "string equality.")


def netfloorarea(S, R, path, wb):
    sp = M.spaces(path)
    if wb and (rq := M.requirement(wb, SHEET, "120")):
        r, v = rq
        tw = R.ev(S.sid(XLSX), f"sheet {SHEET}, row {r} (B{r}:F{r})",
                  f"{v.get('B')}: {v.get('C')} / {v.get('D')} / {v.get('E')}, example {v.get('F')}")
        R.fact(f"Workbook requirement for room area: {v.get('B')} -> property set '{v.get('C')}', IFC reference "
               f"'{v.get('D')}', data type {v.get('E')}, example (column F 'Näide') {v.get('F')}, "
               f"explanation '{v.get('L')}' [{tw}].")
    n_q = sum(1 for s in sp if s["qtos"])
    opt = M.export_option(path, "IFC Base Quantities")
    th = R.ev(S.sid(IFC), "header FILE_DESCRIPTION, 'Option [IFC Base Quantities]'", f"IFC Base Quantities: {opt}")
    R.fact(f"In the model, {n_q} of {len(sp)} IfcSpace entities have an IfcElementQuantity (no typed NetFloorArea "
           f"quantity); the export header says 'IFC Base Quantities: {opt}' [{th}].")
    s = next((x for x in sp if M.ar(x, "120") is not None), None)
    if s:
        tm = R.ev(S.sid(IFC), ploc(s, "120_Pindala"), f"{s['name']} 120_Pindala = '{M.ar(s, '120')}' "
                  f"({prop_type(path, s, '120')})")
        R.fact(f"Room area is supplied only as a custom text property AR_Ruum.120_Pindala of type "
               f"{prop_type(path, s, '120')} with decimal commas (e.g. space {s['name']}: '{M.ar(s, '120')}') [{tm}], "
               f"not as an IfcAreaMeasure in Base Quantities.")


def requirement_example(S, R, wb, code="120"):
    rq = M.requirement(wb, SHEET, code)
    if not rq:
        return
    r, v = rq
    hdr = dict(next((vals for rr, vals in M.workbook_rows(wb, SHEET) if vals.get("F") == "Näide"), {}))
    tw = R.ev(S.sid(XLSX), f"sheet {SHEET}, cell F{r} (column F header '{hdr.get('F', 'Näide')}')",
              f"{v.get('B')} example value {v.get('F')}")
    R.fact(f"The workbook value {v.get('F')} in sheet {SHEET} cell F{r} is the example ('Näide') for requirement "
           f"{v.get('B')} ({v.get('D')}, {v.get('E')}) [{tw}]: a modelling-requirement illustration, not a recorded "
           f"room area. Room inventory values must come from the IFC model.")


def category_vs_custom(S, R, path, s, wb):
    tm = R.ev(S.sid(IFC), f"IfcPropertySet #{s['pset_common_id']} Pset_SpaceCommon and #{s['ar_id']} AR_Ruum of "
              f"IfcSpace #{s['id']}", f"Category '{s['category']}'; 115_Kategooria '{M.ar(s, '115')}'")
    R.fact(f"Space {s['name']}: Pset_SpaceCommon.Category = '{s['category']}'; AR_Ruum.{M.ar_key(s, '115')} = "
           f"'{M.ar(s, '115')}' [{tm}]. The values are different (a broad standard category versus a room-type label), "
           f"so they should not be merged as identical; keep both fields.")
    if wb and (rq := M.requirement(wb, SHEET, "115")):
        r, v = rq
        tw = R.ev(S.sid(XLSX), f"sheet {SHEET}, row {r} (C{r}, D{r}, L{r})", f"115_Kategooria -> {v.get('C')}.{v.get('D')}")
        R.note(f"The workbook maps {v.get('B')} to {v.get('C')}.{v.get('D')} and explains it as '{v.get('L')}' "
               f"[{tw}]; the export nevertheless stores two distinct values.")
