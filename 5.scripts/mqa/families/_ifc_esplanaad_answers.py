"""Composed final answers for the Esplanades family. Each intent returns True when it wrote a full answer;
when nothing matches or a value cannot be computed, no draft is written and the model fallback answers."""
from __future__ import annotations

import re
from collections import Counter

from ..core import fmt, numbers
from . import _ifc_esplanaad_model as M
from ._ifc_esplanaad_topics import SHEET

# Estonian design-stage names (eehitus.ee workbook phase columns ES, EP, PP, TP, TJ)
PHASES = {"eskiis": ("ES", "sketch design"), "eelprojekt": ("EP", "preliminary design"),
          "põhiprojekt": ("PP", "main design"), "tööprojekt": ("TP", "working design"),
          "teostus": ("TJ", "as-built")}
UNSET = {"undefined", "", "-", "none", "n/a"}


def _a(x) -> str:
    """Area label as m² text, e.g. '25,2' -> '25.20 m²'."""
    v = M.parse_area(x)
    return f"{fmt(v)} m²" if v is not None else f"invalid '{x}'"


def _noun(text: str, n: str, cap: bool = True) -> str:
    """How the question names a space, e.g. 'corridor 119' -> 'Corridor 119'; default 'Space <n>'."""
    m = re.search(r"\b(room|corridor|space)s?\s+(?:[\w-]+\s*(?:,|and)\s*)*" + re.escape(n) + r"(?![\w-])", text)
    word = m.group(1) if m else "space"
    return f"{word.capitalize() if cap else word} {n}"


def _join(items) -> str:
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def _guide_sentence(S) -> str:
    if not S.has("SourceGuide.txt"):
        return ""
    t = S.text("SourceGuide.txt")
    m = re.search(r"The workbook describes[^.]*\.\s*Neither[^.]*\.", t) or re.search(r"Neither[^.]*\.", t)
    return m.group(0) if m else ""


# ---------------------------------------------------------------- geometry intents

def rate_budget(R, path, names, text):
    rate = re.search(r"€\s*(\d+(?:\.\d+)?)\s*(?:per|/)\s*m", text)
    buds = [float(b.group(1).replace(",", "")) for b in
            re.finditer(r"€\s*([\d,]+(?:\.\d+)?)(?![\d.,])(?!\s*(?:per|/)\s*m)", text)]
    if not (rate and names and buds):
        return False
    n, r, bud = names[0], float(rate.group(1)), buds[0]
    area = M.body(path, n)["fp"].area
    cost = area * r
    R.answer(f"{_noun(text, n)}'s modelled horizontal footprint is {fmt(area)} m², so at €{rate.group(1)} per m² the "
             f"estimated charge is €{fmt(cost)}.")
    if bud >= cost:
        R.answer(f"Yes, a €{fmt(bud, 0)} budget is sufficient under that rule, leaving €{fmt(bud - cost)}.")
    else:
        R.answer(f"No, a €{fmt(bud, 0)} budget is not sufficient under that rule; it falls short by €{fmt(cost - bud)}.")
    return True


def bbox_overstate(R, path, names, text=""):
    n = names[0]
    g = M.body(path, n)
    fa, ba = g["fp"].area, M.bbox_area(g["bbox"])
    if fa <= 0:
        return False
    over = ba - fa
    if over > 0.005:
        R.answer(f"Yes. {_noun(text, n)}'s model-world axis-aligned bounding rectangle is {fmt(ba)} m², while its modelled "
                 f"horizontal footprint is {fmt(fa)} m², so using the rectangle would overstate the floor area by "
                 f"{fmt(over)} m², or {fmt(over / fa * 100)}% of the footprint.")
    else:
        R.answer(f"No. {_noun(text, n)}'s bounding rectangle ({fmt(ba)} m²) matches its modelled horizontal footprint "
                 f"({fmt(fa)} m²), an overstatement of {fmt(over / fa * 100)}%.")
    return True


def separation(R, path, names, text):
    a, b = M.body(path, names[0])["fp"], M.body(path, names[1])["fp"]
    d = a.distance(b)
    if a.intersects(b):
        R.answer(f"Yes, the horizontal body footprints of {names[0]} and {names[1]} touch, so their shortest planar "
                 f"separation is {fmt(d)} m.")
    else:
        R.answer(f"No, the horizontal body footprints of {names[0]} and {names[1]} do not touch; their shortest "
                 f"planar separation is {fmt(d)} m.")
    if re.search(r"walk|route|path", text):
        R.answer("No, that geometric distance does not establish a usable walking route: it is a straight-line gap "
                 "between room footprints (typically wall thickness), and the space geometry contains no doors, "
                 "openings or space boundaries that show a connection between the rooms.")
    return True


def unit_error(R, path, names, sts):
    if not names or not sts:
        return False
    st = next(s for s in M.storeys(path) if s["name"] == sts[0])
    k = M.length_scale(path)
    site = M.site_info(path)
    g = M.body(path, names[0])
    world = (site["loc"][2] + st["elev_raw"]) * k
    lunit = M.units(path).get("LENGTHUNIT", (None, "?"))[1]
    sp = M.space(path, names[0])
    if abs(world - g["zmin"]) > 0.01 or sp["storey"] != st["name"]:
        return False
    R.answer(f"No. Room {names[0]} belongs to {st['name']}, whose declared elevation is {st['elev_raw']:g} "
             f"{lunit}s, but the IfcSite placement is offset to Z = {site['loc'][2]:g} {lunit}s "
             f"({fmt(site['loc'][2] * k)} m) in model-world coordinates, so that storey lies at world Z = "
             f"{fmt(world)} m, matching the body's minimum Z of {fmt(g['zmin'])} m.")
    R.answer(f"The file explicitly declares {lunit} as its length unit and the metre conversion is consistent, so "
             f"the offset reflects the site placement, not a unit error.")
    return True


def z_range(R, path, names):
    n = names[0]
    g = M.body(path, n)
    R.answer(f"Room {n}'s body has a minimum model-world Z of {fmt(g['zmin'])} m and a maximum of {fmt(g['zmax'])} m, "
             f"a vertical span of {fmt(g['zmax'] - g['zmin'])} m.")
    return True


def replace_label(R, path, names):
    n = names[0]
    s = M.space(path, n)
    lab = M.ar(s, "120")
    if M.parse_area(lab) is not None:
        return False
    fa = M.body(path, n)["fp"].area
    R.answer(f"No. Room {n}'s modelled horizontal footprint is {fmt(fa)} m², but its AR_Ruum.120_Pindala label "
             f"'{lab}' is not a valid decimal-comma value and must remain invalid; the geometric area is a separately "
             f"computed value that can be reported alongside the label, not presented as corrected source data.")
    return True


def footprint_vs_label(R, path, names):
    n = names[0]
    s = M.space(path, n)
    lab = M.ar(s, "120")
    fa = M.body(path, n)["fp"].area
    v = M.parse_area(lab)
    if v is None:
        R.answer(f"Room {n}'s modelled horizontal body footprint is {fmt(fa)} m²; its reported custom-area label "
                 f"AR_Ruum.120_Pindala is '{lab}', which is not a valid decimal-comma value and is retained as is.")
    else:
        R.answer(f"Room {n}'s modelled horizontal body footprint is {fmt(fa)} m², while its reported custom-area "
                 f"label AR_Ruum.120_Pindala is '{lab}' ({fmt(v)} m²), a difference of {fmt(fa - v)} m²; the label is "
                 f"kept as the separate source value.")
    return True


# ---------------------------------------------------------------- requirements versus export

def copied_example(R, path, names, wb, text):
    rq = M.requirement(wb, SHEET, "120") if wb else None
    if not (rq and names):
        return False
    r, v = rq
    ex = v.get("F")
    if not isinstance(ex, (int, float)) or float(ex) not in numbers(text):
        return False
    n = names[0]
    s = M.space(path, n)
    lab = M.ar(s, "120")
    if M.parse_area(lab) == float(ex):
        return False
    fa = M.body(path, n)["fp"].area
    R.answer(f"No. The {ex:g} is the example ('Näide') value for requirement {v.get('B')} in the workbook's {SHEET} "
             f"sheet (cell F{r}), not a recorded area; {_noun(text, n, cap=False)}'s recorded AR_Ruum.120_Pindala label in the IFC is "
             f"'{lab}' ({_a(lab)}), and its modelled horizontal footprint is {fmt(fa)} m².")
    R.answer("The IFC export should answer this inventory question; the requirements workbook only specifies what "
             "the model must contain.")
    return True


def netfloorarea(R, path, wb):
    sp = M.spaces(path)
    rq = M.requirement(wb, SHEET, "120") if wb else None
    if not rq:
        return False
    r, v = rq
    nq = sum(1 for s in sp if s["qtos"])
    if nq:
        return False
    s = next(x for x in sp if M.ar(x, "120") is not None)
    from ._ifc_esplanaad_topics import prop_type
    R.answer(f"No. The workbook ({SHEET} sheet, row {r}) requires the room area {v.get('B')} as {v.get('C')} "
             f"{v.get('D')} of type {v.get('E')}, but none of the model's {len(sp)} IfcSpace entities has an "
             f"IfcElementQuantity, and the export header shows 'IFC Base Quantities: "
             f"{M.export_option(path, 'IFC Base Quantities')}'.")
    R.answer(f"The area is supplied only as the custom property AR_Ruum.120_Pindala, an {prop_type(path, s, '120')} "
             f"text value with a decimal comma (for example '{M.ar(s, '120')}' on space {s['name']}).")
    return True


def name_mismatch(R, path, wb):
    s0 = M.spaces(path)[0]
    row = next(((r, str(v.get("B"))) for r, v in M.workbook_rows(wb, SHEET) if str(v.get("B", "")).startswith("720_")), None)
    if not row:
        return False
    req, mk = row[1], M.ar_key(s0, "720")
    if req == mk:
        R.answer(f"Yes. The workbook requirement '{req}' and the model property AR_Ruum.{mk} have the same name.")
        return True
    how = "a hyphen versus an underscore" if req.replace("-", "_") == mk else "their spelling"
    R.answer(f"No. The workbook's heated-area requirement is named '{req}' ({SHEET} sheet, cell B{row[0]}), while the "
             f"model exports AR_Ruum.{mk}; they differ by {how}, so exact property-name matching would fail to join them.")
    R.answer("Handle it by normalising separators and case and joining on the AR_Ruum property set plus the numeric "
             "code (720), then checking the boolean data type and reviewing the mapping.")
    return True


def category_vs_custom(R, path, names, wb):
    s = M.space(path, names[0])
    a, b = s["category"], M.ar(s, "115")
    if a is None or b is None:
        return False
    R.answer(f"For space {s['name']}, the standard Pset_SpaceCommon.Category is '{a}', while the custom "
             f"AR_Ruum.115_Kategooria field is '{b}'.")
    if str(a).strip().lower() != str(b).strip().lower():
        R.answer("No, an importer should not merge them as identical: they hold different values (a broad standard "
                 "category versus a room-type label), even though the requirements workbook maps 115_Kategooria to "
                 "Pset_SpaceCommon.Category, so both should be kept separately.")
    else:
        R.answer("They hold the same value, so merging would not lose information.")
    return True


def security(R, path, names, wb):
    s = M.space(path, names[0])
    v = M.ar(s, "125")
    if str(v).strip().lower() not in UNSET:
        return False
    n = sum(M.ar(x, "125") == v for x in M.spaces(path))
    rq = M.requirement(wb, SHEET, "125") if wb else None
    R.answer(f"No. Room {s['name']}'s AR_Ruum.125_Turvatsoon value is '{v}', the same as on {n} of "
             f"{len(M.spaces(path))} spaces, which means no security zone has been assigned, not that access is "
             f"unrestricted or public.")
    if rq:
        R.answer("The requirements workbook says the zone is assigned according to the building's security concept, "
                 "and no security concept or access policy is supplied, so public access cannot be inferred.")
    return True


def phase(R, S, path):
    p = M.project_info(path)
    key = next((k for k in PHASES if str(p["phase"]).lower().startswith(k)), None)
    if key is None:
        return False
    code, meaning = PHASES[key]
    date = M.header(path)["FILE_NAME"].split(",")[1].strip(" '")[:10]
    if code == "TJ":
        return False
    R.answer(f"No. The IFC's IfcProject.Phase is '{p['phase']}' ({meaning}, the {code} stage in the workbook's phase "
             f"columns), and the file was exported on {date}, so it is a design-stage model, not an as-built record "
             f"of the current layout.")
    g = _guide_sentence(S)
    if g:
        R.answer(f"The source guide also states: \"{g}\"")
    return True


# ---------------------------------------------------------------- storeys, units, inventory

def storey_aggregation(R, path, sts):
    all_st = M.storeys(path)
    w = [s["name"] for s in all_st if s["spaces"]]
    wo = [s["name"] for s in all_st if not s["spaces"]]
    R.answer(f"Of the {len(all_st)} storey entities, {len(w)} have IfcSpace children through aggregation "
             f"({_join(w)})" + (f"; {_join(wo)} have none." if wo else "."))
    for n in sts:
        st = next(s for s in all_st if s["name"] == n)
        if st["spaces"]:
            continue
        roofs = st["types"].get("IfcRoof", 0)
        R.answer(f"No, an empty space list for {n} would not prove there is no roof: spaces model rooms, and {n} still "
                 f"contains {st['contained']} building elements" + (f", including {roofs} IfcRoof elements." if roofs
                                                                    else "."))
    return True


def storey_diff(R, path, sts):
    by = {s["name"]: s for s in M.storeys(path)}
    a, b = by[sts[0]], by[sts[1]]
    lo, hi = sorted((a, b), key=lambda s: s["elev_raw"])
    k = M.length_scale(path)
    lunit = M.units(path).get("LENGTHUNIT", (None, "?"))[1]
    R.answer(f"The declared {hi['name']} elevation is {hi['elev_raw']:g} and {lo['name']} is {lo['elev_raw']:g} in the "
             f"project length unit ({lunit}s), so {hi['name']} is {fmt((hi['elev_raw'] - lo['elev_raw']) * k)} m "
             f"above {lo['name']}.")
    return True


def units_schema(R, path, text):
    u = M.units(path)
    schema = M.header(path)["FILE_SCHEMA"].strip("()' ")
    lt, at = u.get("LENGTHUNIT", (0, "?"))[1], u.get("AREAUNIT", (0, "?"))[1]
    asks_conv = re.search(r"square millimet|convert", text) is not None
    if asks_conv and at != "square metre":
        return False
    R.answer(f"The file declares schema {schema}, with {lt} as the project length unit and {at} as the area unit.")
    if asks_conv:
        R.answer(f"No, area values should not be converted from square millimetres just because coordinates use "
                 f"{lt}s: the area unit is declared separately as square metres, and only lengths and coordinates "
                 f"need the {lt}-to-metre conversion.")
    return True


def flat_label(R, path, label, cats, text):
    sp = M.spaces(path)
    sel = [s for s in sp if str(M.ar(s, "722") or "").strip() == label]
    if not sel:
        return False
    if cats:
        cat = cats[0]
        sub = [s for s in sel if s["category"] == cat]
        vals = [M.parse_area(M.ar(s, "120")) for s in sel]
        if None in vals or not sub:
            return False
        tot_sub = sum(M.parse_area(M.ar(s, "120")) for s in sub)
        R.answer(f"For flat label {label} with Pset_SpaceCommon.Category '{cat}' also required, the AR_Ruum.120_Pindala "
                 f"labels sum to {fmt(tot_sub)} m² (" + ", ".join(f"{s['name']} {_a(M.ar(s, '120'))}" for s in sub) + ").")
        rest = [s for s in sel if s not in sub]
        if rest:
            R.answer("The unfiltered flat-label selection would also include " +
                     _join([f"{s['name']} ({s['long']}, category {s['category']}, {_a(M.ar(s, '120'))})" for s in rest])
                     + f", giving {fmt(sum(vals))} m².")
        return True
    miss = [s for s in sel if not s["name"].startswith(f"{label}-")]
    R.answer(f"Flat label {label} in AR_Ruum.722_Eluruumi_number selects {len(sel)} spaces: "
             f"{_join([s['name'] + ' (' + s['long'] + ')' for s in sel])}.")
    if miss:
        R.answer(f"{_join([s['name'] for s in miss])} carries flat label {label} but its name lacks the '{label}-' "
                 f"prefix, so a room-name-prefix filter would miss it.")
    return True


def apartments(R, path):
    sp = M.spaces(path)
    vals = [str(M.ar(s, "722") or "").strip() for s in sp]
    distinct = {v for v in vals if v not in ("", "-")}
    dash = sum(v == "-" for v in vals)
    R.answer(f"No. The model has {len(sp)} IfcSpace entities but {len(distinct)} distinct nonblank flat-label values "
             f"(AR_Ruum.722_Eluruumi_number, excluding the '-' placeholder carried by {dash} spaces).")
    R.answer("Spaces are individual rooms, several of which share one flat label, and the distinct-label count is "
             "only indicative because labels are model entries, not verified dwellings, and can also be attached to "
             "non-residential spaces such as corridors.")
    return True


def storey_sum(R, path, name, text):
    sel = [s for s in M.spaces(path) if s["storey"] == name]
    if not sel:
        return False
    ok = [(s, M.parse_area(M.ar(s, "120"))) for s in sel]
    good = [(s, v) for s, v in ok if v is not None]
    bad = [s for s, v in ok if v is None]
    sub = fmt(sum(v for _, v in good))
    badtxt = _join([f"{s['name']} ({s['long']}) with '{M.ar(s, '120')}'" for s in bad]) if bad else ""
    zero = bad and all(re.fullmatch(r"0+([.,]0+)?", str(M.ar(s, "120")).strip()) for s in bad)
    if re.search(r"complete", text):
        if not bad:
            R.answer(f"Yes. All {len(sel)} spaces on {name} have valid AR_Ruum.120_Pindala labels, totalling {sub} m².")
        elif zero:
            return False
        else:
            R.answer(f"No. On {name}, {len(good)} of {len(sel)} spaces have valid decimal-comma AR_Ruum.120_Pindala "
                     f"labels, giving a valid-entry subtotal of {sub} m².")
            R.answer(f"A complete total is prevented by {badtxt}, which is not a valid decimal-comma value and cannot "
                     f"be used without repairing source data.")
        return True
    R.answer(f"For the {len(sel)} spaces aggregated by {name}, the valid decimal-comma AR_Ruum.120_Pindala labels "
             f"({len(good)} entries) sum to {sub} m²" +
             (f"; {badtxt} {'are' if len(bad) > 1 else 'is'} not valid and excluded"
              + (", adding nothing either way." if zero else ".") if bad else "."))
    R.answer("This is an indicative worksheet figure from custom area labels, not a certified net floor area, since "
             "the export has no typed NetFloorArea quantity.")
    return True


def heated(R, path):
    sp = M.spaces(path)
    c = Counter(repr(M.ar(s, "720")) for s in sp)
    key = M.ar_key(sp[0], "720")
    lead = f"All {len(sp)}" if c.get("True", 0) == len(sp) else f"{c.get('True', 0)} of the {len(sp)}"
    R.answer(f"{lead} spaces are marked heated (AR_Ruum.{key} = True) and "
             f"{c.get('False', 0)} are explicitly unheated (False).")
    R.answer("No, this is not evidence of metered heating use: the field is a design flag stating whether a space is "
             "a heated area, and the files contain no meter or consumption data.")
    return True


def energy(R, S, path):
    sp = M.spaces(path)
    c = Counter(repr(M.ar(s, "720")) for s in sp)
    R.answer(f"No. The model only holds design flags ({c.get('True', 0)} of {len(sp)} spaces marked heated in "
             f"AR_Ruum.720, plus the 721 room-temperature flag) and custom area labels, with no metered or billed "
             f"energy, kWh values, heating-system or climate data, or energy rating, so annual heating consumption "
             f"or an energy-efficiency rating cannot be derived.")
    g = _guide_sentence(S)
    if g:
        R.answer(f"The source guide also states: \"{g}\"")
    return True


def categories(R, path):
    sp = M.spaces(path)
    c = Counter(s["category"] or "(missing)" for s in sp)
    R.answer(f"The model's {len(sp)} IfcSpace entities divide by Pset_SpaceCommon.Category as " +
             _join([f"{k} {v}" for k, v in c.most_common()]) + ".")
    R.answer("These are counts of modelled spaces (rooms), not apartments.")
    return True


# ---------------------------------------------------------------- dispatcher

def compose(R, S, path, wb, text, names, sts, flat, cats):
    """Pick the one intent the question asks and write its answer; return True if a draft was written."""
    has = lambda p: re.search(p, text) is not None  # noqa: E731
    if has(r"kwh|consumption|energy-efficiency|energy rating"):
        return energy(R, S, path)
    if names and has(r"€"):
        return rate_budget(R, path, names, text)
    if names and has(r"bounding|rectangle"):
        return bbox_overstate(R, path, names, text)
    if len(names) >= 2 and has(r"touch|separat|distance"):
        return separation(R, path, names, text)
    if has(r"unit error"):
        return unit_error(R, path, names, sts)
    if names and has(r"z coordinate|minimum and maximum"):
        return z_range(R, path, names)
    if names and has(r"replace|corrected|authoris"):
        return replace_label(R, path, names)
    if names and has(r"footprint") and has(r"label"):
        return footprint_vs_label(R, path, names)
    if names and has(r"copied|requirements? sheet"):
        return copied_example(R, path, names, wb, text)
    if has(r"netfloorarea|typed"):
        return netfloorarea(R, path, wb)
    if wb and has(r"name matching|property-name|property name"):
        return name_mismatch(R, path, wb)
    if names and has(r"115_kategooria|merge"):
        return category_vs_custom(R, path, names, wb)
    if names and has(r"security|public access"):
        return security(R, path, names, wb)
    if has(r"as-built|phase"):
        return phase(R, S, path)
    if has(r"aggregation|children") and has(r"storey") and not has(r"\b(sum|total)\b"):
        return storey_aggregation(R, path, sts)
    if len(sts) >= 2 and has(r"above|below|difference|how far"):
        return storey_diff(R, path, sts)
    if has(r"schema|units?\b"):
        return units_schema(R, path, text)
    if has(r"categor") and has(r"divided|how many|count|across|distribut") and not flat:
        return categories(R, path)
    if flat:
        return flat_label(R, path, flat, cats, text)
    if has(r"apartment"):
        return apartments(R, path)
    if len(sts) == 1 and has(r"\b(sum|total|subtotal)\b"):
        return storey_sum(R, path, sts[0], text)
    if has(r"heated|unheated"):
        return heated(R, path)
    return False
