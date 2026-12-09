"""USGS 3DEP King County 2021 LiDAR tile in US survey feet (Survey.laz) with organiser teaching rasters.

Record-level topics live here; grid, CRS, unit and date topics in _lidar_ftus_grid.
"""
import re
from dataclasses import dataclass

import numpy as np

from ..core import Question, Retrieval, Sources, fmt, has, norm
from . import _lidar_ftus_data as D
from . import _lidar_ftus_grid as G


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return S.has(D.LAZ) or S.has(D.MAXG) or S.has(D.MING)  # capital-S Survey.laz; sepa_lidar uses survey.laz


@dataclass
class Ctx:
    q: Question
    S: Sources
    R: Retrieval
    L: dict = None
    cp: dict = None
    m: float = 0.0  # metres per native unit

    def ok(self, name):
        return self.S.has(name)

    def sid(self, name):
        return self.S.sid(name)

    def path(self, name):
        return str(self.S.path(name))

    def ev(self, name, loc, claim):
        return self.R.ev(self.sid(name), loc, claim)

    def guide(self, pattern):
        """Quote a guide sentence as a note with its evidence tag; returns the tag or None."""
        if not self.ok(D.GUIDE):
            return None
        loc, s = D.guide_quote(self.path(D.GUIDE), pattern)
        if not s:
            return None
        t = self.ev(D.GUIDE, loc, s[:85])
        self.R.note(f"ReadingGuide.md: \"{s}\" [{t}]")
        return t


def n(x):
    return f"{int(x):,}"


def _vdatum(C):
    """Vertical datum name without a doubled 'datum' word, e.g. 'North American Vertical Datum 1988'."""
    d = C.cp.get("v_datum") or "vertical"
    return d if re.search(r"datum", d, re.I) else f"{d} datum"


def _unit_pl(C):
    return re.sub(r"\bfoot\b", "feet", C.cp.get("v_unit") or C.cp.get("h_unit") or "native units")


def ft_m(C, v):
    return f"{fmt(v)} ftUS = {fmt(v * C.m)} m"


def _cls_names(C) -> dict:
    return D.xml_classes(C.path(D.XML)) if C.ok(D.XML) else {}


def _cls_line(C, mask=None, tag=None):
    L = C.L
    sel = np.ones(L["n"], bool) if mask is None else mask
    names = _cls_names(C)
    k, cnt = np.unique(L["cls"][sel], return_counts=True)
    parts = []
    for c, v in zip(k, cnt):
        w = int((L["wh"] & sel & (L["cls"] == c)).sum())
        parts.append(f"class {c} ({names.get(int(c), 'not in XML class list')}): {n(v)}"
                     + (f" ({n(w)} withheld)" if w else ""))
    return "; ".join(parts) + (f" [{tag}]" if tag else "")


def total(C):
    L = C.L
    t = C.ev(D.LAZ, "public header block, number of point records", f"{n(L['count'])} point records")
    C.R.fact(f"Survey.laz contains {n(L['count'])} point records (LAS {L['version']} header count; the records read "
             f"from the file give the same {n(L['n'])}) [{t}].")
    tc = C.ev(D.LAZ, "point records, classification field and withheld flag", "records per ASPRS class code")
    C.R.fact("Records by classification: " + _cls_line(C, tag=tc) + ".")
    C.R.fact(f"Returns per pulse: {n(L['by_return'][0])} first-return records, {n((L['nr'] > 1).sum())} records "
             f"belong to pulses with 2 or more returns; one pulse can yield several records.")
    C.guide(r"not a current building or tree inventory")
    C.guide(r"not object identifiers")
    if C.ok(D.XML):
        names = _cls_names(C)
        t2 = C.ev(D.XML, "lidar/lasinfo/lasclass (clascode, clasitem)", "class list: " + ", ".join(map(str, names)))
        C.R.note("SurveyMetadata.xml class list: " + "; ".join(f"{k} {v}" for k, v in names.items())
                 + f". It has no building class, so no record count here is a building count [{t2}].")
    C.R.note("A point record is one laser return (an x/y/z sample), not an object: many records fall on one "
             "building, tree or water surface, and the total also includes withheld noise records.")
    if L["count"] != L["n"]:
        return
    names = _cls_names(C)
    no_bldg = bool(names) and not any(re.search(r"build", v, re.I) for v in names.values())
    inv = C.ok(D.GUIDE) and D.guide_quote(C.path(D.GUIDE), r"not a current building or tree inventory")[1]
    C.R.answer(f"The tile (Survey.laz) contains {n(L['count'])} point records.")
    C.R.answer("That is not a number of buildings: each record is one laser return, so a single building, tree or "
               f"water surface produces many records and one pulse can produce several, and the total includes "
               f"{n(L['wh'].sum())} withheld records.")
    if no_bldg or inv:
        C.R.answer(" ".join(filter(None, [
            "The metadata class list has no building class." if no_bldg else "",
            "The reading guide states that the data are not a current building or tree inventory." if inv else ""])))


def first_returns(C, union=False):
    L = C.L
    first = L["rn"] == 1
    last = L["rn"] == L["nr"]
    t = C.ev(D.LAZ, "point records, return number and number of returns fields",
             f"first returns {n(first.sum())}; last returns {n(last.sum())}"
             + (f"; both (return 1 of 1) {n((first & last).sum())}; first or last {n((first | last).sum())}"
                if union else f"; first returns are {fmt(first.mean() * 100)}% of {n(L['n'])} records"))
    th =C.ev(D.LAZ, "public header block, number of point records and points by return",
              f"{n(L['count'])} records; {n(L['by_return'][0])} with return number 1")
    if not union:
        C.R.fact(f"First-return records (return number = 1): {n(first.sum())} of {n(L['n'])} records = "
                 f"{fmt(first.mean() * 100)}% of all records in this tile [{t}][{th}].")
        C.R.fact(f"The remaining {n((~first).sum())} records ({fmt((~first).mean() * 100)}%) are second or later returns.")
        C.R.note("This is a share of point records (returns), not of pulses or ground objects; a first return is the "
                 "first echo of a pulse, so it says nothing about how many trees or buildings exist.")
        C.R.answer(f"{n(first.sum())} of the {n(L['n'])} point records in this tile (Survey.laz) are marked as first "
                   f"returns (return number 1), which is {fmt(first.mean() * 100)}% of all records.")
        C.R.answer("This is a statistic about laser return records, not a count of objects on the ground, because "
                   "many returns can come from one object and one object can produce several first returns.")
        return
    both = first & last
    C.R.fact(f"Records that are a first OR a last return, each record counted once: {n((first | last).sum())} of "
             f"{n(L['n'])} [{t}].")
    C.R.fact(f"First returns {n(first.sum())} + last returns (return number = number of returns) {n(last.sum())} = "
             f"{n(first.sum() + last.sum())}, which double counts {n(both.sum())} single-return records "
             f"(return 1 of 1, both first and last): {n(first.sum())} + {n(last.sum())} - {n(both.sum())} = "
             f"{n((first | last).sum())} [{t}][{th}].")
    C.R.fact(f"Records that are neither first nor last (intermediate returns): {n((~(first | last)).sum())}.")
    C.R.note("Adding the two totals is wrong because the categories overlap: a pulse with only one return produces a "
             "single record that is at once its first and its last return, so it would be counted twice.")
    u = int((first | last).sum())
    C.R.answer(f"Keeping every record that is a first or a last return, each counted once, leaves {n(u)} of the "
               f"{n(L['n'])} records in Survey.laz.")
    C.R.answer(f"Simply adding the {n(first.sum())} first returns and {n(last.sum())} last returns gives "
               f"{n(first.sum() + last.sum())}, which is wrong because the {n(both.sum())} single-return records "
               f"(return 1 of 1) are both first and last and would be counted twice: {n(first.sum())} + "
               f"{n(last.sum())} - {n(both.sum())} = {n(u)}.")


def density(C):
    L = C.L
    (x0, y0), (x1, y1) = L["mins"][:2], L["maxs"][:2]
    w, h = x1 - x0, y1 - y0
    a_ft = w * h
    a_m = a_ft * C.m ** 2
    t = C.ev(D.LAZ, "public header block, min X/max X/min Y/max Y",
             f"X {x0:.2f} to {x1:.2f}, Y {y0:.2f} to {y1:.2f} ftUS")
    tn = C.ev(D.LAZ, "public header block, number of point records", f"{n(L['count'])} point records")
    C.R.fact(f"Recorded extrema (header, US survey feet): X {x0:,.2f} to {x1:,.2f}, Y {y0:,.2f} to {y1:,.2f}; "
             f"rectangle {w:,.2f} ftUS x {h:,.2f} ftUS = {fmt(a_ft)} ftUS² [{t}].")
    C.R.fact(f"Rectangle area = {fmt(a_ft)} ftUS² x (1200/3937 m per ftUS)² = {fmt(a_m)} m² "
             f"({fmt(a_m / 1e4)} ha; {fmt(w * C.m)} m x {fmt(h * C.m)} m).")
    C.R.fact(f"Mean record density = {n(L['count'])} records / {fmt(a_m)} m² = {fmt(L['count'] / a_m)} records per m² "
             f"[{tn}].")
    wh = int(L["wh"].sum())
    C.R.fact(f"That count includes all returns of every pulse and {n(wh)} withheld records "
             f"(classes 7/18 noise and some class 1); {n(int((L['cls'] == 9).sum()))} records are class 9 water.")
    if C.ok(D.XML):
        p = C.path(D.XML)
        vals = {k: D.xml_text(p, f".//ldrinfo/{k}") for k in ("ldrnps", "ldrdens", "ldranps", "ldradens")}
        t2 = C.ev(D.XML, "lidar/ldrinfo (ldrnps, ldrdens, ldranps, ldradens)",
                  f"NPS {vals['ldrnps']}, {vals['ldrdens']}; ANPS {vals['ldranps']}, {vals['ldradens']}")
        C.R.note(f"SurveyMetadata.xml gives project-level design and aggregate figures, not this tile: nominal pulse "
                 f"spacing {vals['ldrnps']} / density {vals['ldrdens']}, aggregate {vals['ldranps']} / "
                 f"{vals['ldradens']}; abstract: \"{D.sentence(D.xml_text(p, './/abstract'), r'Aggregate Nominal')}\" [{t2}].")
    C.R.note("Caveat: this is a mean of point records (all returns, including withheld noise and water returns) over "
             "the bounding rectangle of the recorded x/y extrema. It is not a pulse density and points are not spread "
             "uniformly (returns cluster on surfaces, water returns are sparse), so it must not be presented as a "
             "uniform pulse density across the area.")
    C.R.answer(f"The rectangle between the file's recorded x/y extrema is {w:,.2f} by {h:,.2f} US survey feet, "
               f"which is {fmt(a_m)} m² ({fmt(a_m / 1e4)} ha, {fmt(a_ft)} square US survey feet at 1200/3937 m per foot), "
               f"and the {n(L['count'])} point records over it give a mean of {fmt(L['count'] / a_m)} records per m².")
    C.R.answer(f"This is only a mean record density over a bounding rectangle: it counts every return of every pulse, "
               f"including {n(wh)} withheld records and {n(int((L['cls'] == 9).sum()))} class 9 water records, and the "
               f"points are not spread evenly, so it should not be presented as a uniform pulse density across the area.")


def _class_list(text):
    """Class codes named in the question: 'class 7 or 18', 'class-2', 'classes 7 and 18'."""
    out = []
    for m in re.finditer(r"class(?:es|ification)?[- ]?((?:\d+(?:\s*(?:,|or|and|/)\s*)?)+)", norm(text)):
        out += [int(v) for v in re.findall(r"\d+", m.group(1))]
    return list(dict.fromkeys(out))


def excl_codes(C) -> list:
    """Classes the guide excludes from the teaching grids ('withheld flag or classification7 or18')."""
    if C.ok(D.GUIDE):
        _, s = D.guide_quote(C.path(D.GUIDE), r"withheld flag or classification")
        codes = [int(v) for v in re.findall(r"\d+", s.split("classification", 1)[-1])]
        if codes:
            return codes
    return [7, 18]  # shortcut: ASPRS low/high noise codes when no guide is supplied


def eligible(C):
    return ~C.L["wh"] & ~np.isin(C.L["cls"], excl_codes(C))


def screen(C):
    L = C.L
    codes = _class_list(C.q.question) or excl_codes(C)
    wh = L["wh"]
    inc = np.isin(L["cls"], codes)
    rem = wh | inc
    t = C.ev(D.LAZ, "point records, withheld flag and classification field",
             f"withheld {n(wh.sum())}; " + "; ".join(f"class {c} {n((L['cls'] == c).sum())}" for c in codes)
             + f"; union {n(rem.sum())}; kept {n((~rem).sum())}")
    C.R.fact(f"Dropping records that are withheld OR class {' or '.join(map(str, codes))}: {n(rem.sum())} records "
             f"removed, {n((~rem).sum())} remain, of {n(L['n'])} [{t}].")
    parts = [f"withheld flag {n(wh.sum())}"] + [f"class {c} {n((L['cls'] == c).sum())} (of which withheld "
                                                 f"{n((wh & (L['cls'] == c)).sum())})" for c in codes]
    naive = int(wh.sum() + inc.sum())
    C.R.fact(f"Separate counts: {'; '.join(parts)}. Adding them gives {n(naive)}, which overstates the removal by "
             f"{n(naive - rem.sum())} because those class records also carry the withheld flag and would be "
             f"counted twice; the correct removal is the union, {n(rem.sum())}.")
    C.R.fact(f"Withheld records by class: {_cls_line(C, wh)}. Remaining records by class: {_cls_line(C, ~rem)}.")
    C.guide(r"flags and classifications are separate")
    C.guide(r"exclude records with the withheld")
    if C.ok(D.XML):
        s = D.xml_text(C.path(D.XML), ".//laswheld")
        t2 = C.ev(D.XML, "lidar/lasinfo/laswheld", s[:85])
        C.R.note(f"SurveyMetadata.xml: \"{s}\" [{t2}]")
    if not codes:
        return
    sep = "; ".join([f"withheld {n(wh.sum())}"] + [f"class {c} {n((L['cls'] == c).sum())}" for c in codes])
    C.R.answer(f"Dropping every record that is withheld or class {' or '.join(map(str, codes))} removes "
               f"{n(rem.sum())} records and leaves {n((~rem).sum())} of the {n(L['n'])} in Survey.laz.")
    if naive > rem.sum():
        allwh = bool((wh | ~inc).all())  # every listed-class record also carries the withheld flag
        C.R.answer(f"Adding the separate counts ({sep}) gives {n(naive)}, which does not work: the withheld flag and "
                   f"the classification are separate fields, so the groups overlap"
                   + (" (every record of those classes also carries the withheld flag)" if allwh else "")
                   + f", and {n(naive - rem.sum())} records would be counted twice; the removal must count the "
                   f"union once.")
    else:
        C.R.answer(f"Here the separate counts ({sep}) do not overlap, so their sum, {n(naive)}, happens to equal "
                   f"the union; in general flags and classes are separate fields and overlaps must be removed.")


def class_stats(C, code, answer=False):
    L = C.L
    sel = L["cls"] == code
    name = _cls_names(C).get(code, "")
    if not sel.any():
        t = C.ev(D.LAZ, f"point records, classification = {code}, Z field", f"class {code}: 0 records")
        C.R.fact(f"Survey.laz has no class {code} records [{t}].")
        return sel
    z = L["z"][sel]
    t = C.ev(D.LAZ, f"point records, classification = {code}, Z field",
             f"class {code}: {n(sel.sum())} records ({n((L['wh'] & sel).sum())} withheld); "
             f"Z {fmt(z.min())} to {fmt(z.max())} ftUS")
    C.R.fact(f"Class {code} ({name}): {n(sel.sum())} records ({n((L['wh'] & sel).sum())} withheld); elevation "
             f"minimum {ft_m(C, z.min())}, maximum {ft_m(C, z.max())} (NAVD88, Geoid18) [{t}].")
    if name and C.ok(D.XML):
        t2 = C.ev(D.XML, f"lidar/lasinfo/lasclass (clascode {code})", f"class {code} = {name}")
        C.R.note(f"SurveyMetadata.xml defines class {code} as \"{name}\" [{t2}]. Elevations are NAVD88 (Geoid18) "
                 f"orthometric heights in US survey feet, converted at 1200/3937 m per ftUS.")
    if answer:
        label = f" ({name.lower()})" if name else ""
        C.R.answer(f"There are {n(sel.sum())} class-{code}{label} records in Survey.laz, with elevations from "
                   f"{fmt(z.min() * C.m)} m to {fmt(z.max() * C.m)} m ({fmt(z.min())} to {fmt(z.max())} "
                   f"{_unit_pl(C)} as recorded, "
                   + (f"{C.cp['v_name']} elevations above the {_vdatum(C)}, converted at 1200/3937 m per US survey foot)."
                      if C.cp.get("v_name") else "elevations above the vertical datum, converted at 1200/3937 m per US survey foot)."))
    return sel


def class1(C):
    sel = class_stats(C, 1)
    names = _cls_names(C)
    if names:
        C.R.note(f"The project class list in SurveyMetadata.xml ({', '.join(f'{k} {v}' for k, v in names.items())}) "
                 f"has no vegetation or tree class.")
    C.guide(r"1 processed but unclassified")
    C.guide(r"not object identifiers")
    C.R.note(f"So the {n(sel.sum())} class-1 records cannot be labelled trees: class 1 is a residual 'processed, "
             "but unclassified' bin that mixes whatever was not put in another class (vegetation, buildings, "
             "vehicles, structures), and records are returns, not individual trees.")
    name1 = names.get(1, "")
    if sel.any() and re.search(r"unclassified", name1, re.I) and not any(
            re.search(r"veget|tree", v, re.I) for v in names.values()):
        C.R.answer(f"That label covers {n(sel.sum())} class-1 records in Survey.laz ({n((C.L['wh'] & sel).sum())} of "
                   f"them withheld).")
        C.R.answer(f"No, the classification does not support calling them trees: SurveyMetadata.xml defines class 1 "
                   f"as \"{name1}\" and its class list has no vegetation or tree class, so these are returns that "
                   f"were not assigned to any specific class rather than identified vegetation, and a return is not "
                   f"an individual tree.")


def zmin(C):
    L = C.L
    i = int(np.argmin(L["z"]))
    c = int(L["cls"][i])
    names = _cls_names(C)
    t = C.ev(D.LAZ, "public header block min Z; point record with min Z (classification, withheld)",
             f"min Z {L['z'][i]:.2f} ftUS, class {c}, withheld {bool(L['wh'][i])}")
    C.R.fact(f"Minimum Z in Survey.laz = {ft_m(C, L['z'][i])} (header min Z {L['mins'][2]:.2f}); that record is "
             f"class {c} ({names.get(c, '')}) and {'carries' if L['wh'][i] else 'does not carry'} the withheld flag [{t}].")
    sel = L["cls"] == c
    C.R.fact(f"Class {c} holds {n(sel.sum())} records, Z {ft_m(C, L['z'][sel].min())} to {ft_m(C, L['z'][sel].max())}; "
             f"{n((L['wh'] & sel).sum())} of them are withheld.")
    g = L["cls"] == 2
    if g.any():
        tg = C.ev(D.LAZ, "point records, classification = 2, Z field",
                  f"class 2 Z {fmt(L['z'][g].min())} to {fmt(L['z'][g].max())} ftUS")
        C.R.fact(f"For comparison, class 2 bare-earth ground in this tile ranges {ft_m(C, L['z'][g].min())} to "
                 f"{ft_m(C, L['z'][g].max())}; non-withheld, non-noise records have minimum Z "
                 f"{ft_m(C, L['z'][eligible(C)].min())} [{tg}].")
    C.guide(r"7 low noise")
    if C.ok(D.XML):
        s = D.xml_text(C.path(D.XML), ".//laswheld")
        t2 = C.ev(D.XML, "lidar/lasinfo/laswheld and lasclass 7", f"class 7 = {names.get(7)}; withheld bit used")
        C.R.note(f"SurveyMetadata.xml: class 7 = \"{names.get(7)}\"; \"{s}\" [{t2}]")
    C.R.note("Not evidence of an underground structure: the minimum is a low-noise, withheld record (a spurious "
             "return far below the ground surface), so it should be excluded and not put on a planning map.")
    cname = names.get(c, "")
    if (L["wh"][i] or c in excl_codes(C)) and re.search(r"noise", cname, re.I) and g.any():
        C.R.answer(f"The minimum elevation, {fmt(L['z'][i])} US survey feet ({fmt(L['z'][i] * C.m)} m), belongs to a "
                   f"class {c} ({cname}) record" + (" that carries the withheld flag." if L["wh"][i] else "."))
        C.R.answer(f"No, it is not evidence of an underground structure: it is a {cname.lower()} return"
                   + (" flagged as withheld (to be ignored)" if L["wh"][i] else "")
                   + f", far below the class-2 ground range of {fmt(L['z'][g].min())} to {fmt(L['z'][g].max())} US "
                   f"survey feet, so it should be excluded rather than put on the planning map.")


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    C = Ctx(q, S, R)
    if C.ok(D.LAZ):
        C.L = D.las(C.path(D.LAZ))
        C.cp = D.crs_parts(C.L["crs"])
        C.m = D.unit_m(C.cp["h_unit"], C.cp["h_factor"])
    else:
        C.m = float(D.US_FT)
    t = q.question
    hit = 0
    if C.L:
        if has(t, r"first") and has(t, r"last"):
            first_returns(C, union=True); hit += 1
        elif has(t, r"first[- ]return"):
            first_returns(C); hit += 1
        if has(t, r"density|per square met"):
            density(C); hit += 1
        if has(t, r"withheld") and has(t, r"drop|remov|exclud|filter|remain|screen"):
            screen(C); hit += 1
        if has(t, r"class[- ]?1\b|as a tree|label\w* .*trees?\b") and not has(t, r"grid"):
            class1(C); hit += 1
        if has(t, r"bare[- ]earth|class[- ]?2 record") and not has(t, r"grid"):
            class_stats(C, 2, answer=True); hit += 1
        if has(t, r"minimum elevation|lowest|negative"):
            zmin(C); hit += 1
        if not hit and has(t, r"how many (point )?records|number of (point )?records|records are in"):
            total(C); hit += 1
    hit += G.dispatch(C)
    if hit > 1:
        R.answers.clear()  # several topics fired: a stitched draft may misorder or miss parts, let the model compose
    if not hit:
        G.overview(C)
