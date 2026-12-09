"""Dún Laoghaire-Rathdown (DLR.json) calculators and DCC-vs-DLR comparisons."""
from __future__ import annotations

import re
from collections import Counter

from ..core import fmt, has
from ._dublin_trees_data import ANALYSIS, DCC, DCC_META, DLR, DLR_META, GUIDE, and_join, blank, mean, pct
from ._dublin_trees_data import n_ as num

Q = '"'
TEXT_FIELDS = ("Location", "Site_name")


def _num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _notes(c, tail: str = "") -> None:
    """Quote the DLR portal notes (2019, partial representation, information purposes only) in full."""
    if c.meta(DLR_META) and c.S.has(DLR_META):
        t = c.ev(DLR_META, "result.notes", c.meta_notes(DLR_META))
        c.R.note(f"DLR_metadata.json notes: \"{c.meta_notes(DLR_META)}\" [{t}]{tail}")


def _codes_note(c) -> None:
    _notes(c, ". It gives no code list for the integer Height, Spread, Trunk or Age fields.")
    c.guide_note(ANALYSIS, r"undocumented class-code")


def _dlr_year(c) -> str | None:
    """Inventory year stated in the DLR portal metadata title or notes (e.g. 'Trees DLR <year>')."""
    md = c.meta(DLR_META)
    m = re.search(r"\b(19|20)\d\d\b", f"{md.get('title', '')} {md.get('notes', '')}") if md else None
    return m.group(0) if m else None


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
            if vals:
                c.R.answer(f"For {v}, the raw mean Act_height over all {num(len(vals))} records is {fmt(m)}; keeping "
                           f"only strictly positive values leaves {num(len(p))} records with a mean of "
                           f"{fmt(mean(p))}, so {num(len(vals) - len(p))} values are removed.")
                if has(c.text, r"bad|identify|error|wrong|invalid"):
                    ex = [f"{Q}{k}{Q}" for k, _ in zc.most_common() if k.strip()][:2]
                    c.R.answer("No, the filter only shows that those values are zero, not that they are bad "
                               "measurements: the export has no quality flag"
                               + (", and the removed records include entries such as " + and_join(ex)
                                  + ", where a zero height can be a genuine record" if ex else "") + ".")
        res.append((v, n, m))
    if not pos and len(res) == 1 and res[0][1]:
        v, n, m = res[0]
        c.R.answer(f"{v} has {num(n)} DLR records ({found[0][0]} field), and the mean of their recorded Act_height "
                   f"values, using every matching record, is {fmt(m)}.")
    if not pos and len(res) == 2 and res[0][1] != res[1][1] and fmt(res[0][2]) != fmt(res[1][2]):
        (a, na, ma), (b, nb, mb) = res
        c.R.answer(f"{a} has {num(na)} DLR records with a raw mean Act_height of {fmt(ma)}, while {b} has {num(nb)} "
                   f"records with a raw mean of {fmt(mb)}.")
        c.R.answer(f"{a if na > nb else b} has more records, and {a if ma > mb else b} has the higher mean.")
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
        flds = "; ".join(f"{k} {Q}{v}{Q}" if isinstance(v, str) else f"{k} {v}" for k, v in x.items() if k != "_id")
        tag = c.ev(DLR, f"Tree_code = {code} (_id {x['_id']})", flds)
        c.R.fact(f"DLR Tree_code {code}: {flds} [{tag}].")
        if x["Age"] == 0:
            same = [y["Act_height"] for y in c.dlr if y["Age"] == 0 and _num(y["Act_height"])]
            c.R.fact(f"Age=0 does not establish new planting: Age is an undocumented integer code, this record has "
                     f"Act_height {x['Act_height']} (a tall tree), and across all {len(same)} Age-0 records "
                     f"{sum(a >= 10 for a in same)} have Act_height >= 10."
                     + (f" The dataset is a {_dlr_year(c)} inventory, so it says nothing about this year."
                        if _dlr_year(c) else ""))
        if has(c.text, r"act_height") and has(c.text, r"\bage\b"):
            c.R.answer(f"Tree_code {code} has Act_height {num(x['Act_height'])}, Height {num(x['Height'])} and Age "
                       f"{num(x['Age'])}.")
            if x["Age"] == 0 and has(c.text, r"newly|planted"):
                c.R.answer("No, Age=0 does not establish that the tree was newly planted this year: Age is an integer "
                           "code whose meaning the supplied metadata does not document, the record has Act_height "
                           f"{num(x['Act_height'])}"
                           + (f", and the data is a {_dlr_year(c)} inventory rather than a current record"
                              if _dlr_year(c) else "") + ".")
    owner = has(c.text, r"garden|owner|public|access|council")
    if owner:
        fields = list(c.dlr[0].keys())
        c.ev(DLR, "record keys (all records)", "fields: " + ", ".join(fields) + "; no ownership or access field")
        c.R.fact(f"No: inclusion does not establish council ownership or current public access. The record's own "
                 f"Tree_locn text is {Q}{rows[0]['Tree_locn']}{Q}, and the export has no ownership, land-status or "
                 f"access field (fields: {', '.join(fields)}).")
        c.guide_note(ANALYSIS, r"not an asserted current census")
        if len(rows) == 1 and has(c.text, r"owner|access"):
            c.R.answer(f"No, its inclusion does not establish council ownership or current public access: record "
                       f"{code}'s own location text reads {Q}{rows[0]['Tree_locn'].strip()}{Q}, the export has no "
                       "ownership or access field, and the DLR metadata describes the dataset as only a partial "
                       "representation for information purposes, not a current census.")
    if owner and not has(c.text, r"\bage\b|height"):
        _notes(c)  # the class-code convention is irrelevant to an ownership question
    else:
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
    codes = and_join(str(x["Tree_code"]) for x in rows)
    if has(c.text, r"which|stored"):
        c.R.answer(f"The stored maximum Act_height is {num(mx)}, attained by Tree_code {codes}.")
    top = sorted(set(vals), reverse=True)[:6]
    c.R.fact("Highest distinct Act_height values: " + ", ".join(f"{v:g}" for v in top) + ".")
    if has(c.text, r"map|place|locat|where"):
        fields = list(c.dlr[0].keys())
        c.R.fact("Not reliably mappable from this export alone: their Location and Site_name are blank, Tree_locn "
                 f"holds only a fragment, and the export has no coordinate fields ({', '.join(fields)}).")
        c.guide_note(GUIDE, r"no coordinates")
        for x in rows:
            c.ev(DLR, f"Tree_code = {x['Tree_code']} (_id {x['_id']})", "; ".join(
                f"{k} {Q}{x[k]}{Q}" for k in ("Tree_locn", "Site_name", "Location")) + f"; Act_height {x['Act_height']:g}")
        c.ev(DLR, "record keys (all records)", "fields: " + ", ".join(fields) + "; no coordinate field")
        if all(blank(x["Location"]) and blank(x["Site_name"]) for x in rows):
            c.R.answer(f"The records at the maximum Act_height ({num(mx)}; Tree_code {codes}) have blank Location and "
                       "Site_name; the only location text is Tree_locn "
                       + and_join(f"{Q}{x['Tree_locn'].strip()}{Q} (Tree_code {x['Tree_code']})" for x in rows) + ".")
            c.R.answer("No, they cannot be placed reliably on a map from this export alone: it has no coordinates "
                       "and the remaining Tree_locn text is only a short fragment with no street or site name.")
    m = re.search(r"\b(\d+\.\d+)\b", c.text)
    if m:
        c.R.fact(f"Not justified to silently change {mx:g} to {m.group(1)}: no source documents a decimal-place error "
                 "or unit conversion; the value can be flagged as a suspected outlier and handled transparently "
                 "(reported as stored, with any exclusion or correction stated as an assumption).")
        c.guide_note(ANALYSIS, r"without inventing unit conversions")
        c.R.answer(f"No, silently changing it to {m.group(1)} is not justified: no source documents a decimal or unit "
                   "error, and Analysis.md says to report the recorded statistic without inventing conversions, so the "
                   "value should be kept as stored and openly flagged as a suspected outlier.")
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
    c.R.answer("Removing exact Common_nam values excludes " + and_join(f"{num(names[lab])} {Q}{lab}{Q}" for lab in labs)
               + f" records ({num(sum(names[lab] for lab in labs))} in total), leaving {num(rem)} of the "
               f"{num(len(c.dlr))} DLR records.")
    left = [(k, v) for k, v in names.most_common() if k not in labs
            and re.search(r"unknown|suitable|vacant|stump|dead|mixed", k, re.I)]
    if left:
        c.R.fact("Not a verified living-tree census: the remainder still includes " +
                 "; ".join(f"{Q}{k}{Q} {v}" for k, v in left[:5]) + ", and the records are a partial historic "
                 "inventory without condition verification.")
    c.guide_note(ANALYSIS, r"does not certify")
    if has(c.text, r"census|living|verified"):
        c.R.answer("No, the remainder is not a verified living-tree census: Analysis.md says the screen does not "
                   "certify the remaining records as living trees, the DLR metadata calls the data a partial "
                   "representation" + (f", and it still includes entries such as {Q}{left[0][0]}{Q} ({num(left[0][1])})"
                                       if left else "") + ".")
    _notes(c)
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
    top = Counter(x["Common_nam"] for x in ns).most_common(2)
    c.R.answer(("Yes, a DLR record not labelled Stump can have Act_height=0. " if ns else
                "No, every DLR record with Act_height=0 is labelled Stump. ")
               + f"{num(len(z))} DLR records have Act_height 0 in total, and {num(len(ns))} of them are not Stump"
               + (" (for example " + and_join(f"{Q}{k}{Q} {num(v)}" for k, v in top) + ")." if top else "."))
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
    c.R.answer(("Yes, they retain different numbers of rows: " if h != a else "No, they retain the same number: ")
               + f"Height>0 keeps {num(h)} DLR rows and Act_height>0 keeps {num(a)}"
               + (f", a difference of {num(abs(h - a))}." if h != a else "."))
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
    if vals:
        c.R.answer(f"There are {num(n)} DLR rows with Height code {code}, and their raw Act_height ranges from "
                   f"{num(min(vals))} to {num(max(vals))}.")
        if not (min(vals) <= code <= max(vals)) and has(c.text, r"metre|meter|measurement"):
            c.R.answer(f"No, that does not support reading the code as a {code}-metre measurement: the recorded "
                       "heights lie well away from that value, so Height is a class code whose meaning the supplied "
                       "sources do not document.")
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
        if not site or has(c.text, r"share|cover|percent"):
            c.R.answer(f"After trimming spaces, {num(loc_nb)} of the {num(n)} DLR records have nonblank Location text, "
                       f"which is {fmt(pct(loc_nb, n))}% of the full export.")
    if loc and site:
        t2 = c.ev(DLR, "Location blank AND Site_name trimmed nonblank", f"{site_in_bl} records")
        c.R.fact(f"Among the {len(bl)} rows with blank Location, {site_in_bl} still have nonblank Site_name and "
                 f"{len(bl) - site_in_bl} have both fields blank [{t2}], so the two are "
                 f"{'not always' if site_in_bl else 'always'} missing together.")
        c.R.answer((f"Yes, among the {num(len(bl))} DLR rows with blank Location, {num(site_in_bl)} still have a "
                    f"nonblank Site_name, while {num(len(bl) - site_in_bl)} have both fields blank, so the two are not "
                    "always missing together.") if site_in_bl else
                   (f"No, all {num(len(bl))} DLR rows with blank Location also have blank Site_name, so the two are "
                    "always missing together."))
    if site:
        t3 = c.ev(DLR, "Site_name: IS NULL vs trimmed empty", f"null {s_null}; blank after trim {s_blank}")
        c.R.fact(f"Site_name: JSON null (what an SQL IS NULL check counts) = {s_null}; blank after trimming spaces "
                 f"(trim-aware check) = {s_blank} [{t3}]"
                 + (f"; so yes, {s_blank - s_null} missing names are space-only strings, not nulls." if s_blank > s_null
                    else "."))
        if has(c.text, r"sql|null|trim-aware"):
            c.R.answer((f"Yes, a trim-aware check finds missing Site_name text: an SQL-style null check finds "
                        f"{num(s_null)} nulls, but {num(s_blank)} Site_name values are blank after trimming spaces "
                        "(space-only strings).") if s_blank > s_null else
                       (f"No, the trim-aware check finds no extra missing Site_name text: {num(s_null)} nulls and "
                        f"{num(s_blank)} blank values."))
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
        if lab:
            c.R.answer(f"{num(len(z))} DLR entries have Age code 0, compared with {num(k)} DCC records labelled "
                       f"{Q}{lab}{Q}.")
            c.R.answer("No, they cannot be counted as the same age group: DLR Age is an integer code whose meaning the "
                       "supplied metadata does not document, unlike DCC's explicit text label"
                       + (f", and {num(tall)} of the DLR Age-0 records have Act_height of 10 or more" if tall else "")
                       + ".")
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
    if c.dcc and has(c.text, r"biodiversity|rank"):
        c.ev(DLR, "Common_nam labels naming a genus group (spp), Mixed, Unknown, Stump, Vacant or Suitable location",
             f"{len(odd)} labels, e.g. " + "; ".join(sorted(odd, key=lambda s: -cn[s])[:6]))
    c.R.fact(f"DLR labels include {len(odd)} genus-level, mixed, unknown or non-tree entries, e.g. "
             + "; ".join(sorted(odd, key=lambda s: -cn[s])[:6]) + ".")
    c.R.answer(f"DLR has {num(len(cn))} distinct non-null Common_nam labels"
               + (f" (one of them is a blank, space-only label, so {num(len(cn) - len(blanks))} are nonblank)"
                  if len(blanks) == 1 else "") + ".")
    if c.dcc and has(c.text, r"biodiversity|rank"):
        nd = len({x["Species"] for x in c.dcc if x["Species"] is not None})
        big = "DCC" if nd > len(cn) else "DLR"
        c.R.answer(f"No, {big}'s larger label count is not enough to rank the two areas' biodiversity: the exports "
                   "use different naming schemes, many labels are genus-level, mixed, unknown or non-tree entries "
                   "rather than species, the DLR metadata describes its dataset as only a partial representation, "
                   "and a label count ignores abundance.")
    if c.dcc:
        c.R.fact("Not enough to rank biodiversity: the two label systems differ (DCC mostly scientific names, DLR "
                 "common names), labels are not all species, the DLR metadata calls its dataset a partial "
                 "representation, and a label count ignores abundance and evenness.")
        _notes(c)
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
    top = max(c.rules["bands"], key=c.rules["bands"].get)
    c.R.answer("No, the inputs are not already comparable: DCC Height holds text bands whose midpoints would have to "
               f"be imputed, and the open-ended top band {Q}{top}{Q} has no midpoint, while DLR Height is an "
               "undocumented integer class code with no documented meaning (DLR's numeric height field is "
               "Act_height, and the guide gives no code list for Height, Spread, Trunk or Age).")
    if md1 and md2:
        c.R.answer(f"The two inventories also differ in council, period (DCC Date Range {md1.get('Date Range')}, DLR "
                   f"{Q}{md2.get('title')}{Q}) and partial coverage, so a single combined mean would mix incompatible "
                   "definitions.")
    return True


HANDLERS = [places, tree_code, max_height, exclusion, zeros, positive_counts, height_code, text_fields,
            age_zero, labels_cross, combined_height]
