"""Dún Laoghaire-Rathdown (DLR.json) calculators and DCC-vs-DLR comparisons."""
from __future__ import annotations

import re
from collections import Counter

from ..core import fmt, has
from ._dublin_trees_data import ANALYSIS, DCC, DCC_META, DLR, DLR_META, GUIDE, blank, mean, pct

Q = '"'
TEXT_FIELDS = ("Location", "Site_name")


def _num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _codes_note(c) -> None:
    md = c.meta(DLR_META)
    if md and c.S.has(DLR_META):
        t = c.ev(DLR_META, "result.notes", c.meta_notes(DLR_META)[:85])
        c.R.note(f"DLR_metadata.json notes: \"{c.meta_notes(DLR_META)}\" [{t}]. It gives no code list for the "
                 "integer Height, Spread, Trunk or Age fields.")
    c.guide_note(ANALYSIS, r"undocumented class-code")


def places(c) -> bool:
    if not c.dlr:
        return False
    low = c.text
    found = []
    for f in TEXT_FIELDS:
        for v in sorted({x[f].strip() for x in c.dlr if not blank(x[f])}, key=len, reverse=True):
            if len(v) >= 6 and re.search(rf"(?<![a-z]){re.escape(v.lower())}(?![a-z])", low) \
                    and not any(v.lower() in g[1].lower() for g in found):
                found.append((f, v))
    found.sort(key=lambda fv: low.find(fv[1].lower()))
    if not found:
        return False
    pos = has(c.text, r"positive|strictly|> ?0|greater than (0|zero)|non-?zero")
    res = []
    for f, v in found:
        vals = [x["Act_height"] for x in c.dlr if not blank(x[f]) and x[f].strip() == v and _num(x["Act_height"])]
        n = sum(1 for x in c.dlr if not blank(x[f]) and x[f].strip() == v)
        m = mean(vals)
        zeros = sum(1 for a in vals if a == 0)
        tag = c.ev(DLR, f"{f} = {Q}{v}{Q}, Act_height", f"{n} records; raw mean Act_height {fmt(m)}")
        c.R.fact(f"{v} ({f} field): {n} DLR records; raw mean Act_height over all {len(vals)} numeric values "
                 f"(zeros included) = {fmt(m)} ({m:.4f}) [{tag}]; range {min(vals):g} to {max(vals):g}; "
                 f"{zeros} values are 0.")
        if pos:
            p = [a for a in vals if a > 0]
            zc = Counter(x["Common_nam"] for x in c.dlr if not blank(x[f]) and x[f].strip() == v
                         and x["Act_height"] is not None and x["Act_height"] <= 0)
            t2 = c.ev(DLR, f"{f} = {Q}{v}{Q}, Act_height > 0", f"{len(p)} records; mean {fmt(mean(p))}")
            c.R.fact(f"{v}, strictly positive Act_height only: {len(p)} values, mean {fmt(mean(p))} "
                     f"({mean(p):.4f}) [{t2}]; removed {len(vals) - len(p)} values (all <= 0). Common_nam of the "
                     "removed records: " + "; ".join(f"{k if k.strip() else '(blank)'} {n_}" for k, n_ in zc.most_common(6)) + ".")
            c.R.fact("The filter only shows the removed values are zero, not that they are bad measurements: the "
                     "export has no quality flag, and zeros include stumps and vacant/suitable planting positions "
                     "where zero height can be a true record.")
        res.append((v, n, m))
    if len(res) == 2:
        (a, na, ma), (b, nb, mb) = res
        c.R.fact(f"Comparison: {a if na > nb else b} has more records ({max(na, nb)} vs {min(na, nb)}); "
                 f"{a if ma > mb else b} has the higher raw mean Act_height ({fmt(max(ma, mb))} vs {fmt(min(ma, mb))}).")
    c.guide_note(ANALYSIS, r"raw Act_height summaries use every")
    return True


def tree_code(c) -> bool:
    m = re.search(r"(?:tree_code|record)\s*(\d+)", c.text)
    if not c.dlr or not m:
        return False
    code = int(m.group(1))
    rows = [x for x in c.dlr if x["Tree_code"] == code]
    if not rows:
        c.R.fact(f"No DLR record has Tree_code {code}.")
        return True
    for x in rows:
        tag = c.ev(DLR, f"Tree_code = {code} (_id {x['_id']})",
                   f"Act_height {x['Act_height']}, Height {x['Height']}, Age {x['Age']}")
        flds = "; ".join(f"{k} {Q}{v}{Q}" if isinstance(v, str) else f"{k} {v}" for k, v in x.items() if k != "_id")
        c.R.fact(f"DLR Tree_code {code}: {flds} [{tag}].")
        if x["Age"] == 0:
            same = [y["Act_height"] for y in c.dlr if y["Age"] == 0 and _num(y["Act_height"])]
            c.R.fact(f"Age=0 does not establish new planting: Age is an undocumented integer code, this record has "
                     f"Act_height {x['Act_height']} (a tall tree), and across all {len(same)} Age-0 records "
                     f"{sum(a >= 10 for a in same)} have Act_height >= 10. The dataset is a 2019 inventory, so it "
                     "says nothing about this year.")
    if has(c.text, r"garden|owner|public|access|council"):
        fields = list(c.dlr[0].keys())
        c.R.fact(f"No: inclusion does not establish council ownership or current public access. The record's own "
                 f"Tree_locn text is {Q}{rows[0]['Tree_locn']}{Q}, and the export has no ownership, land-status or "
                 f"access field (fields: {', '.join(fields)}).")
        c.guide_note(ANALYSIS, r"not an asserted current census")
    _codes_note(c)
    return True


def max_height(c) -> bool:
    if not c.dlr or not (has(c.text, r"max") and has(c.text, r"act_height")):
        return False
    vals = [x["Act_height"] for x in c.dlr if _num(x["Act_height"])]
    mx = max(vals)
    rows = [x for x in c.dlr if x["Act_height"] == mx]
    tag = c.ev(DLR, f"Act_height = {mx:g} (max)", "Tree_code " + ", ".join(str(x["Tree_code"]) for x in rows))
    c.R.fact(f"Stored maximum Act_height = {mx:g}, attained by {len(rows)} records: Tree_code "
             + ", ".join(str(x["Tree_code"]) for x in rows) + f" [{tag}].")
    for x in rows:
        c.R.fact(f"Tree_code {x['Tree_code']}: Common_nam {Q}{x['Common_nam']}{Q}; Tree_locn {Q}{x['Tree_locn']}{Q}; "
                 f"Site_name {Q}{x['Site_name']}{Q} ({'blank' if blank(x['Site_name']) else 'present'}); Location "
                 f"{Q}{x['Location']}{Q} ({'blank' if blank(x['Location']) else 'present'}); Height code "
                 f"{x['Height']}; Act_spread {x['Act_spread']}.")
    top = sorted(set(vals), reverse=True)[:6]
    c.R.fact("Highest distinct Act_height values: " + ", ".join(f"{v:g}" for v in top) + ".")
    if has(c.text, r"map|place|locat|where"):
        fields = list(c.dlr[0].keys())
        c.R.fact("Not reliably mappable from this export alone: their Location and Site_name are blank, Tree_locn "
                 f"holds only a fragment, and the export has no coordinate fields ({', '.join(fields)}).")
        c.guide_note(GUIDE, r"no coordinates")
    m = re.search(r"\b(\d+\.\d+)\b", c.text)
    if m:
        c.R.fact(f"Not justified to silently change {mx:g} to {m.group(1)}: no source documents a decimal-place error "
                 "or unit conversion; the value can be flagged as a suspected outlier and handled transparently "
                 "(reported as stored, with any exclusion or correction stated as an assumption).")
        c.guide_note(ANALYSIS, r"without inventing unit conversions")
    return True


def exclusion(c) -> bool:
    if not c.dlr or not has(c.text, r"remov|exclud"):
        return False
    names = Counter(x["Common_nam"] for x in c.dlr)
    labs = [lab for lab in sorted(names, key=len, reverse=True) if len(lab) > 3 and lab in c.raw]
    labs = [lab for i, lab in enumerate(labs) if not any(lab in o for o in labs[:i])]
    if not labs and not has(c.text, r"common_nam|exclusion screen"):
        return False
    labs = labs or c.rules["dlr_excl"]
    labs.sort(key=lambda s: c.raw.find(s))
    rem = len(c.dlr) - sum(names[lab] for lab in labs)
    tag = c.ev(DLR, "Common_nam in (" + ", ".join(labs) + ")", "; ".join(f"{lab} {names[lab]}" for lab in labs))
    c.R.fact("Excluded by exact Common_nam: " + "; ".join(f"{Q}{lab}{Q} {names[lab]}" for lab in labs)
             + f" (total {sum(names[lab] for lab in labs)}) [{tag}]. Records left: {len(c.dlr)} - "
             f"{sum(names[lab] for lab in labs)} = {rem}.")
    left = [(k, v) for k, v in names.most_common() if k not in labs
            and re.search(r"unknown|suitable|vacant|stump|dead|mixed", k, re.I)]
    if left:
        c.R.fact("Not a verified living-tree census: the remainder still includes " +
                 "; ".join(f"{Q}{k}{Q} {v}" for k, v in left[:5]) + ", and the records are a partial historic "
                 "inventory without condition verification.")
    c.guide_note(ANALYSIS, r"does not certify")
    md = c.meta(DLR_META)
    if md and c.S.has(DLR_META):
        t = c.ev(DLR_META, "result.notes", "partial representation of the actual tree count")
        c.R.note(f"DLR_metadata.json notes: \"{c.meta_notes(DLR_META)}\" [{t}]")
    return True


def zeros(c) -> bool:
    if not c.dlr or not has(c.text, r"act_height ?= ?0|zero"):
        return False
    z = [x for x in c.dlr if x["Act_height"] == 0]
    ns = [x for x in z if x["Common_nam"] != "Stump"]
    tag = c.ev(DLR, "Act_height = 0", f"{len(z)} records; {len(ns)} not Common_nam Stump")
    c.R.fact(f"Yes. DLR records with Act_height = 0: {len(z)} in total; {len(z) - len(ns)} are Common_nam "
             f"{Q}Stump{Q} and {len(ns)} are not Stump [{tag}]. Most common non-Stump labels among them: "
             + "; ".join(f"{k} {v}" for k, v in Counter(x["Common_nam"] for x in ns).most_common(5)) + ".")
    return True


def positive_counts(c) -> bool:
    if not c.dlr or not has(c.text, r"height ?> ?0") or not has(c.text, r"act_height ?> ?0"):
        return False
    h = sum(1 for x in c.dlr if _num(x["Height"]) and x["Height"] > 0)
    a = sum(1 for x in c.dlr if _num(x["Act_height"]) and x["Act_height"] > 0)
    tag = c.ev(DLR, "Height > 0; Act_height > 0", f"Height>0 {h}; Act_height>0 {a}")
    c.R.fact(f"{'Yes, different' if h != a else 'Same'}: Height > 0 keeps {h} of {len(c.dlr)} rows; Act_height > 0 "
             f"keeps {a} rows (difference {abs(h - a)}) [{tag}]. Height is an integer code, Act_height a recorded "
             "numeric height, so the fields are not interchangeable.")
    return True


def height_code(c) -> bool:
    m = re.search(r"height code\s*(\d+)|(?<!act_)height\s*=\s*(\d+)\b", c.text)
    if not c.dlr or not m:
        return False
    code = int(m.group(1) or m.group(2))
    vals = [x["Act_height"] for x in c.dlr if x["Height"] == code and _num(x["Act_height"])]
    n = sum(1 for x in c.dlr if x["Height"] == code)
    tag = c.ev(DLR, f"Height = {code}, Act_height", f"{n} records; Act_height {min(vals):g} to {max(vals):g}")
    c.R.fact(f"DLR rows with Height code {code}: {n}; raw Act_height range {min(vals):g} to {max(vals):g} [{tag}].")
    rng = []
    for k in sorted({x["Height"] for x in c.dlr}):
        v = [x["Act_height"] for x in c.dlr if x["Height"] == k and _num(x["Act_height"])]
        rng.append(f"code {k}: {len(v)} rows, {min(v):g}-{max(v):g}")
    c.R.fact("Act_height range by Height code: " + "; ".join(rng) + ".")
    c.R.fact(f"No support for reading code {code} as a {code}-metre measurement: the recorded Act_height values "
             f"for this code are {min(vals):g} to {max(vals):g}, so Height is a class code whose meaning is not "
             "documented in the supplied sources.")
    _codes_note(c)
    return True


def text_fields(c) -> bool:
    if not c.dlr or not has(c.text, r"location text|site_name|nonblank|blank|trim|sql|missing") \
            or has(c.text, r"maximum"):
        return False
    n = len(c.dlr)
    loc_nb = sum(not blank(x["Location"]) for x in c.dlr)
    bl = [x for x in c.dlr if blank(x["Location"])]
    site_in_bl = sum(not blank(x["Site_name"]) for x in bl)
    s_null = sum(x["Site_name"] is None for x in c.dlr)
    s_blank = sum(blank(x["Site_name"]) for x in c.dlr)
    l_null = sum(x["Location"] is None for x in c.dlr)
    loc, site = has(c.text, r"location"), has(c.text, r"site_name")
    if loc:
        t1 = c.ev(DLR, "Location, trimmed nonblank", f"{loc_nb} of {n} records")
        c.R.fact(f"Location nonblank after trimming spaces: {loc_nb} of {n} records = {fmt(pct(loc_nb, n))}% of the "
                 f"full export [{t1}]; blank Location: {len(bl)} (JSON null Location: {l_null}).")
    if loc and site:
        t2 = c.ev(DLR, "Location blank AND Site_name trimmed nonblank", f"{site_in_bl} records")
        c.R.fact(f"Among the {len(bl)} rows with blank Location, {site_in_bl} still have nonblank Site_name and "
                 f"{len(bl) - site_in_bl} have both fields blank [{t2}], so the two are "
                 f"{'not always' if site_in_bl else 'always'} missing together.")
    if site:
        t3 = c.ev(DLR, "Site_name: IS NULL vs trimmed empty", f"null {s_null}; blank after trim {s_blank}")
        c.R.fact(f"Site_name: JSON null (what an SQL IS NULL check counts) = {s_null}; blank after trimming spaces "
                 f"(trim-aware check) = {s_blank} [{t3}]"
                 + (f"; so yes, {s_blank - s_null} missing names are space-only strings, not nulls." if s_blank > s_null
                    else "."))
    c.guide_note(ANALYSIS, r"null-only check differs")
    return True


def age_zero(c) -> bool:
    if not c.dlr or not has(c.text, r"age code 0|age ?= ?0|age 0"):
        return False
    if has(c.text, r"record\s*\d|tree_code"):
        return False
    z = [x for x in c.dlr if x["Age"] == 0]
    tag = c.ev(DLR, "Age = 0", f"{len(z)} records")
    tall = sum(1 for x in z if _num(x["Act_height"]) and x["Act_height"] >= 10)
    c.R.fact(f"DLR records with Age code 0: {len(z)} [{tag}] (of these, {tall} have Act_height >= 10 and "
             f"{sum(1 for x in z if x['Common_nam'] == 'Stump')} are Stump).")
    if c.dcc:
        lab = next((k for k in {x["Age"] for x in c.dcc if x["Age"]} if k.lower().startswith("newly")), None)
        k = sum(x["Age"] == lab for x in c.dcc)
        t = c.ev(DCC, f"Age = {Q}{lab}{Q}", f"{k} records")
        c.R.fact(f"DCC records with Age {Q}{lab}{Q}: {k} [{t}].")
        c.R.fact("Not the same age group: DCC's label is explicit text, while DLR Age is an integer code with no "
                 "documented meaning in the supplied metadata, so Age 0 cannot be equated with newly planted.")
    _codes_note(c)
    return True


def labels_cross(c) -> bool:
    if not (c.dlr and has(c.text, r"common_nam") and has(c.text, r"distinct|unique")):
        return False
    cn = Counter(x["Common_nam"] for x in c.dlr if x["Common_nam"] is not None)
    blanks = [k for k in cn if blank(k)]
    tag = c.ev(DLR, "Common_nam (distinct non-null values)", f"{len(cn)} distinct non-null strings")
    c.R.fact(f"DLR distinct non-null Common_nam labels: {len(cn)} [{tag}]"
             + (f"; this includes {len(blanks)} blank/space-only label used by {sum(cn[b] for b in blanks)} records, "
                f"so {len(cn) - len(blanks)} nonblank labels" if blanks else "") + ".")
    odd = [k for k in cn if re.search(r"spp|unknown|mixed|stump|vacant|suitable", k, re.I)]
    c.R.fact(f"DLR labels include {len(odd)} genus-level, mixed, unknown or non-tree entries, e.g. "
             + "; ".join(sorted(odd, key=lambda s: -cn[s])[:6]) + ".")
    if c.dcc:
        c.R.fact("Not enough to rank biodiversity: the two label systems differ (DCC mostly scientific names, DLR "
                 "common names), labels are not all species, both exports are partial inventories of different "
                 "years and areas, and a label count ignores abundance and evenness.")
        md = c.meta(DLR_META)
        if md and c.S.has(DLR_META):
            t = c.ev(DLR_META, "result.notes", "partial representation of the actual tree count")
            c.R.note(f"DLR_metadata.json notes: \"{c.meta_notes(DLR_META)}\" [{t}]")
    return True


def combined_height(c) -> bool:
    if not (c.dlr and c.dcc and has(c.text, r"combined|together|averag") and has(c.text, r"height")):
        return False
    bands = Counter(x["Height"] for x in c.dcc)
    t1 = c.ev(DCC, "Height (value counts)", "text bands incl. open-ended top band; nulls")
    c.R.fact("DCC Height is a text band: " + "; ".join(f"{Q}{k}{Q} {v}" for k, v in bands.most_common() if k)
             + f"; null {bands[None]} [{t1}]. Midpoints are imputed, and the top band is open-ended (no midpoint).")
    rng = []
    for k in sorted({x["Height"] for x in c.dlr}):
        v = [x["Act_height"] for x in c.dlr if x["Height"] == k and _num(x["Act_height"])]
        rng.append(f"{k}: {min(v):g}-{max(v):g}")
    t2 = c.ev(DLR, "Height vs Act_height by code", "Height is integer code 0-5; Act_height numeric")
    c.R.fact("DLR Height is an integer class code (observed Act_height range per code: " + "; ".join(rng)
             + f") [{t2}]; its meaning is undocumented, and the numeric field is Act_height.")
    md1, md2 = c.meta(DCC_META), c.meta(DLR_META)
    if md1 and md2:
        t3 = c.ev(DCC_META, "result['Date Range']", f"Date Range {md1.get('Date Range')}")
        t4 = c.ev(DLR_META, "result.title / notes", md2.get("title", ""))
        c.R.fact(f"Different reference periods/scopes: DCC metadata Date Range {md1.get('Date Range')} [{t3}]; "
                 f"DLR dataset titled {Q}{md2.get('title')}{Q} and described as partial [{t4}].")
    c.R.fact("No: the inputs are not comparable (imputed band midpoints vs undocumented integer codes, different "
             "councils, years and coverage), so one combined mean would mix incompatible units/definitions.")
    c.guide_note(ANALYSIS, r"not midpoint imputation")
    return True


HANDLERS = [places, tree_code, max_height, exclusion, zeros, positive_counts, height_code, text_fields,
            age_zero, labels_cross, combined_height]
