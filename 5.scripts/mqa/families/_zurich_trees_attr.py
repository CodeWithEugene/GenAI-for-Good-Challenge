"""Attribute, count and catalogue-metadata handlers for zurich_trees. Each handler is (trigger, function)."""
from __future__ import annotations

import re

import pandas as pd

from ..core import fmt, has, numbers
from ._zurich_trees_data import (INV, INV_META, REG, REG_META, inputs_years, interval_en, layer, meta, namespace, no,
                                 quote_guide, quote_meta, src, stamp, values_in_text, year_threshold)

NUMWORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
            "ten": 10, "eleven": 11, "twelve": 12, "fifteen": 15, "twenty": 20}


def _years_text(yrs: dict) -> str:
    items = [f"{k} Datenstand {v}" for k, v in yrs.items()]
    return ", ".join(items[:-1]) + (" and " if len(items) > 1 else "") + items[-1] if items else ""


def _year_of(date_text) -> int | None:
    m = re.search(r"(19|20)\d\d", str(date_text or ""))
    return int(m.group()) if m else None


def _n(x) -> str:
    return f"{int(x):,}"


def _ns_counts(inv) -> pd.Series:
    return namespace(inv["baumnummer"]).value_counts()


def h_uuid(q, S, R, ctx):
    inv = layer(S, INV)
    sid = src(S, INV)[0]
    null = inv["uuid_tlm3d"].isna()
    ns = namespace(inv["baumnummer"])
    tab = pd.crosstab(ns, null)
    only_bk = set(ns[null].dropna().unique()) == {"BK"}
    t = R.ev(sid, "properties.uuid_tlm3d is null, grouped by baumnummer prefix",
             f"{_n(null.sum())} null uuid_tlm3d" + (", all with BK_ IDs" if only_bk else ""))
    parts = "; ".join(f"{k}_: {_n(tab.loc[k].get(True, 0))} null, {_n(tab.loc[k].get(False, 0))} filled" for k in tab.index)
    R.fact(f"Inventory: {_n(null.sum())} of {_n(len(inv))} rows have an empty (null) uuid_tlm3d. By ID namespace: {parts} [{t}].")
    if only_bk:
        R.fact("Verdict: not invalid trees. Every empty uuid_tlm3d belongs to a BK_ record (taken from the city tree register, "
               "Baumkataster); uuid_tlm3d is only filled for TLM3D_ records that come from the swisstopo landscape model. "
               "The null simply means 'no swissTLM3D source object', so the rows must stay in the inventory.")
    quote_meta(S, R, INV_META, "The inventory combines the GSZ tree register (Baumkataster) with swisstopo TLM3D points",
               r"basierend auf dem Baumkataster", "TLM3D", fields=("notes",))
    g = quote_guide(S, R, "Keep native nulls; do not fill or treat them as errors", r"native nulls")
    n_tlm = int((ns == "TLM3D").sum())
    if only_bk and n_tlm and int(inv.loc[ns == "TLM3D", "uuid_tlm3d"].notna().sum()) == n_tlm:
        R.answer(f"{no(q.question)}They are not invalid trees: {_n(null.sum())} of the {_n(len(inv))} inventory rows have an "
                 f"empty uuid_tlm3d, and every one of them is a BK_ record taken from the city tree register (Baumkataster), while all {_n(n_tlm)} TLM3D_ rows "
                 "have a uuid.")
        R.answer("uuid_tlm3d only links a record to its swisstopo swissTLM3D source object, so an empty value is a native null "
                 "meaning the record did not come from swissTLM3D, not an invalid tree, and these rows must stay in the inventory"
                 + (" (the reading guide says to use native nulls without filling them)." if g else "."))


def h_quartier(q, S, R, ctx):
    reg = layer(S, REG)
    sid = src(S, REG)[0]
    labels = values_in_text(reg["quartier"], q.question) or ["ausserhalb Stadtgebiet"]
    lab = labels[0]
    n = int((reg["quartier"] == lab).sum())
    t = R.ev(sid, f"properties.quartier='{lab}'", f"{_n(n)} records labelled {lab}")
    R.fact(f"Register: {_n(len(reg))} records in total; quartier = '{lab}': {_n(n)} records excluded; "
           f"{_n(len(reg) - n)} records remain [{t}].")
    R.fact("Not a substitute for a boundary overlay: this is an attribute filter on the quartier label. None of the supplied "
           "files contains a city-boundary polygon, so no point-in-polygon test against the municipal boundary was done; "
           "the label reflects how the register codes the record, not a geometric check.")
    rel = meta(S, REG_META).get("spatialRelationship")
    if rel:
        t2 = R.ev(src(S, REG_META)[0], "result.spatialRelationship", f"spatial scope: {rel}")
        R.note(f"Register catalogue spatial scope: '{rel}' (city of Zürich and neighbouring municipalities), so the "
               f"register deliberately holds some records outside the city [{t2}].")
    if n and values_in_text(reg["quartier"], q.question):
        R.answer(f"Excluding the {_n(n)} register records whose quartier is '{lab}' leaves {_n(len(reg) - n)} of the "
                 f"{_n(len(reg))} records.")
        if has(q.question, r"overlay|boundary|substitut|replace"):
            R.answer(f"{no(q.question)}This does not substitute for a boundary overlay: it is only an attribute filter on how the "
                     "register codes the quartier field, the supplied files contain no city-boundary polygon to test the points "
                     "against" + (f", and the register catalogue's spatial scope is '{rel}' (the city and neighbouring "
                                  "municipalities)." if rel else "."))


def h_kat_status(q, S, R, ctx):
    reg = layer(S, REG)
    sid = src(S, REG)[0]
    val = "Strassenbaum"
    nk = int((reg["kategorie"] == val).sum())
    ns_ = int((reg["status"] == val).sum())
    tk = R.ev(sid, f"properties.kategorie='{val}'", f"{_n(nk)} records with kategorie {val}")
    ts = R.ev(sid, f"properties.status='{val}'", f"{_n(ns_)} records with status exactly {val}")
    R.fact(f"Register street-tree counts: kategorie = '{val}': {_n(nk)} records [{tk}]; status = '{val}' (exact): "
           f"{_n(ns_)} records [{ts}]; difference {_n(nk - ns_)}.")
    sub = reg.loc[reg["kategorie"] == val, "status"].value_counts()
    other = reg.loc[(reg["status"].fillna("").str.startswith(val)) & (reg["kategorie"] != val), "kategorie"].value_counts()
    tx = R.ev(sid, f"properties.kategorie='{val}' cross-tabulated with properties.status",
              "status values inside kategorie Strassenbaum: " + ", ".join(f"{k} {v}" for k, v in sub.items()))
    R.fact(f"Within kategorie = '{val}' the status values are: " + "; ".join(f"'{k}': {_n(v)}" for k, v in sub.items())
           + f" [{tx}]. " + (f"No record with another kategorie has a status starting '{val}'. " if other.empty else "")
           + "So the difference is the " + " and ".join(f"{_n(v)} records with status '{k}'" for k, v in sub.items() if k != val)
           + ": they count under kategorie but not under an exact status match. The two fields are separate codings, "
           "so state which field and which exact values define 'street tree'.")
    extra = {k: v for k, v in sub.items() if k != val}
    if other.empty and extra and sum(extra.values()) == nk - ns_ and nk > ns_:
        R.answer(f"In the register, kategorie = '{val}' gives {_n(nk)} records, while an exact status = '{val}' match gives "
                 f"{_n(ns_)} records, a difference of {_n(nk - ns_)}.")
        R.answer("The difference is the " + " and ".join(f"{_n(v)} records whose status is '{k}'" for k, v in extra.items())
                 + f": they sit inside kategorie '{val}' but fail an exact status match, because kategorie and status are "
                 "separate codings, so you must state which field and which exact values define a street tree.")


def h_missing_year(q, S, R, ctx):
    name = INV if has(q.question, r"inventor") else REG
    g = layer(S, name)
    sid = src(S, name)[0]
    null = g["pflanzjahr"].isna()
    t = R.ev(sid, "properties.pflanzjahr is null", f"{_n(null.sum())} of {_n(len(g))} records lack pflanzjahr")
    R.fact(f"{name}: {_n(null.sum())} of {_n(len(g))} records have no planting year (pflanzjahr null) "
           f"({fmt(null.mean() * 100)}%); {_n((~null).sum())} have one [{t}].")
    if name == INV:
        tab = pd.crosstab(namespace(g["baumnummer"]), null)
        tb = R.ev(sid, "properties.pflanzjahr null, grouped by baumnummer prefix (BK_ / TLM3D_)",
                  "missing planting years split by ID namespace")
        R.fact("Split by ID namespace: " + "; ".join(
            f"{k}_: {_n(tab.loc[k].get(True, 0))} missing of {_n(tab.loc[k].sum())}" for k in tab.index) + f" [{tb}].")
        quote_meta(S, R, INV_META, "TLM3D points are derived automatically from laser and aerial imagery, so they carry "
                   "no planting record", r"automatisch abgeleitete")
    known = g["pflanzjahr"].dropna()
    if len(known):
        R.fact(f"Among the known planting years the range is {int(known.min())} to {int(known.max())}. A missing value "
               "means the year is not recorded (unknown); it does not mean a new or young tree, and nothing in the "
               "sources codes new planting as a null.")
    gq = quote_guide(S, R, "Use native nulls without filling them", r"native nulls")
    label = "inventory" if name == INV else "register"
    R.answer(f"{_n(null.sum())} of the {_n(len(g))} {label} records ({fmt(null.mean() * 100)}%) have no planting year "
             "(pflanzjahr is null).")
    if name == INV:
        ns = namespace(g["baumnummer"])
        tl = int((ns == "TLM3D").sum())
        bk = int(null[ns == "BK"].sum())
        if tl and int(null[ns == "TLM3D"].sum()) == tl and bk + tl == int(null.sum()):
            R.answer(f"They are all {_n(tl)} TLM3D_ points, which are derived automatically from laser and aerial data and "
                     f"carry no planting record, plus {_n(bk)} BK_ records from the tree register whose year is not recorded.")
    if has(q.question, r"new|young|recent|mean") and len(known):
        R.answer(f"{no(q.question)}An unknown planting year does not mean a newly planted tree: the null only says the year was "
                 f"not recorded (known years run from {int(known.min())} to {int(known.max())}), and it must be kept as a native "
                 "null" + (" without filling it, as the reading guide says." if gq else "."))


def h_totals(q, S, R, ctx):
    reg, inv = layer(S, REG), layer(S, INV)
    rs, is_ = src(S, REG)[0], src(S, INV)[0]
    ns = _ns_counts(inv)
    tr = R.ev(rs, "FeatureCollection features (count)", f"{_n(len(reg))} register records")
    ti = R.ev(is_, "FeatureCollection features (count)", f"{_n(len(inv))} inventory records")
    tn = R.ev(is_, "properties.baumnummer prefixes BK_ and TLM3D_",
              ", ".join(f"{k}_ {_n(v)}" for k, v in ns.items()))
    R.fact(f"Totals: register.geojson {_n(len(reg))} records [{tr}]; inventory.geojson {_n(len(inv))} records [{ti}]; "
           f"difference {_n(len(inv) - len(reg))} records.")
    R.fact("Inventory composition by ID namespace: " + "; ".join(f"{k}_: {_n(v)}" for k, v in ns.items())
           + f" [{tn}]. The extra records are mainly TLM3D_ points from the swisstopo landscape model, not new plantings.")
    if has(q.question, r"planted since|describe the difference|new(ly)? planted"):
        R.fact("Verdict: No. The bigger file (inventory) is the older, derived one, so the gap cannot be trees planted since "
               "it; it reflects different scope and inputs (register BK_ records plus TLM3D_ points), and the record counts "
               "are not physical-tree counts.")
    ds = inv["datenstand"].dropna().astype(str)
    yrs = inputs_years(S)
    im, rm = meta(S, INV_META), meta(S, REG_META)
    td = R.ev(is_, "properties.datenstand (min and max)", f"datenstand {stamp(ds.min())} to {stamp(ds.max())}")
    R.fact(f"The inventory is a derived, older snapshot: its datenstand values run from {stamp(ds.min())} to "
           f"{stamp(ds.max())} [{td}]; catalogue dateLastUpdated {im.get('dateLastUpdated')}, update interval "
           f"{', '.join(im.get('updateInterval', []))}; inputs: " + ", ".join(f"{k} Datenstand {v}" for k, v in yrs.items()) + ".")
    tm = R.ev(src(S, REG_META)[0], "result.dateLastUpdated / updateInterval / timeRange",
              f"register updated {rm.get('dateLastUpdated')}, {', '.join(rm.get('updateInterval', []))}")
    R.fact(f"The register is the current source: catalogue dateLastUpdated {rm.get('dateLastUpdated')}, update interval "
           f"{', '.join(rm.get('updateInterval', []))} (weekly), timeRange '{rm.get('timeRange')}' (continuous maintenance) [{tm}].")
    if has(q.question, r"recent|planting|planted|newer|new tree"):
        y0 = int(ds.max()[:4])
        nr, ni = int((reg["pflanzjahr"] >= y0).sum()), int((inv["pflanzjahr"] >= y0).sum())
        tp = R.ev(rs, f"properties.pflanzjahr >= {y0}", f"{_n(nr)} register records planted {y0} or later")
        R.fact(f"Planting years {y0} or later (from the inventory's latest datenstand year onward): register {_n(nr)} records "
               f"[{tp}], inventory {_n(ni)}; latest pflanzjahr register {int(reg['pflanzjahr'].max())}, inventory "
               f"{int(inv['pflanzjahr'].max())}. For recent planting start with the register; size does not make the inventory newer.")
    quote_meta(S, R, INV_META, "Inventory goal: not to replace the register but a further-developed dataset based on it",
               r"Ablösung", fields=("notes",))
    quote_guide(S, R, "Count records, not inferred physical trees", r"Count records")
    n_bk, n_tl = int(ns.get("BK", 0)), int(ns.get("TLM3D", 0))
    reg_year, inv_year = _year_of(rm.get("dateLastUpdated")), int(ds.max()[:4])
    bky = next((v for k, v in yrs.items() if k.startswith("Baumkataster")), None)
    inv_older = len(inv) > len(reg) and reg_year is not None and inv_year < reg_year and n_bk and n_tl
    if not inv_older:
        return
    basis = f", built on the Baumkataster Datenstand {bky}" if bky else ""
    if has(q.question, r"planted since|describe the difference|totals"):
        R.answer(f"register.geojson has {_n(len(reg))} records and inventory.geojson has {_n(len(inv))}, a difference of "
                 f"{_n(len(inv) - len(reg))} records.")
        if has(q.question, r"planted|planting|new"):
            R.answer(f"{no(q.question)}The difference cannot be described as trees planted since the older dataset: the bigger "
                     f"inventory is itself the older, derived product (datenstand {stamp(ds.min())[:10]} to "
                     f"{stamp(ds.max())[:10]}{basis}), and its surplus comes from adding {_n(n_tl)} TLM3D_ points from "
                     f"swisstopo's landscape model to {_n(n_bk)} BK_ register records.")
            R.answer("The gap therefore reflects different scope and inputs, and the counts are records, not physical trees.")
    elif has(q.question, r"recent|newer|start with|which source"):
        y0 = inv_year
        nr, ni = int((reg["pflanzjahr"] >= y0).sum()), int((inv["pflanzjahr"] >= y0).sum())
        R.answer(f"Start with the current register: it is continuously maintained with {interval_en(rm)} updates (catalogue "
                 f"dateLastUpdated {rm.get('dateLastUpdated')}), whereas the inventory is a derived product last updated "
                 f"{im.get('dateLastUpdated')} (datenstand up to {stamp(ds.max())[:10]}{basis}).")
        R.answer(f"The inventory is bigger ({_n(len(inv))} versus {_n(len(reg))} records) only because it adds {_n(n_tl)} TLM3D_ "
                 f"points from swisstopo, not because it is newer; the register holds {_n(nr)} records planted in {y0} or "
                 f"later, against {_n(ni)} in the inventory.")


def h_scope(q, S, R, ctx):
    reg = layer(S, REG)
    sid = src(S, REG)[0]
    s1 = quote_meta(S, R, REG_META, "Register scope: all city trees in street space managed or maintained by Grün Stadt Zürich",
                    r"alle städtischen Bäume", fields=("notes",))
    s2 = quote_meta(S, R, REG_META, "Supplemented by the fruit-tree inventory, trees of selected public green spaces and private trees",
                    r"^Ergänzt wird", fields=("notes",))
    s3 = quote_meta(S, R, REG_META, "Complete coverage of trees in green spaces is planned but only being implemented step by step",
                    r"flächendeckende Erfassung")
    s4 = quote_meta(S, R, INV_META, "The register is limited to city-maintained trees; there is no information on trees on private land",
                    r"limitiert auf die städtisch")
    s5 = quote_meta(S, R, INV_META, "Even the city-wide inventory covers the city area excluding forest (Wald)", r"excl\. Wald")
    tab = reg["status"].value_counts()
    t = R.ev(sid, "properties.status (value counts)", ", ".join(f"{k} {v}" for k, v in tab.head(4).items()))
    R.fact(f"Register: {_n(len(reg))} records; status breakdown " + "; ".join(f"{k}: {_n(v)}" for k, v in tab.items()) + f" [{t}].")
    R.fact("Verdict: No. The register is a management register of city-maintained trees (street trees, fruit trees, "
           "selected public green spaces, some private trees); it is not a census of every tree, private gardens are "
           "covered only selectively and woodland/forest is not included.")
    if s1 and s2:
        R.answer(f"{no(q.question)}The register (Baumkataster) is meant to record the city's street-space trees that Grün Stadt "
                 "Zürich manages or maintains, supplemented by the fruit-tree inventory, trees of selected public green spaces "
                 "and private trees" + ("; complete coverage of green-space trees is only being implemented step by step." if s3 else "."))
        R.answer(f"It is therefore a management register of {_n(len(reg))} records, not a census of every tree: private gardens "
                 "are covered only selectively" + (" (it is limited to city-maintained trees)" if s4 else "")
                 + (", and woodland is not covered, since even the derived inventory covers the city area excluding forest (Wald)."
                    if s5 else "."))


def h_dates(q, S, R, ctx):
    inv = layer(S, INV)
    sid = src(S, INV)[0]
    ds = inv["datenstand"].dropna().astype(str)
    years = ds.str[:4].value_counts().sort_index()
    t = R.ev(sid, "properties.datenstand", f"datenstand {stamp(ds.min())} to {stamp(ds.max())}")
    R.fact(f"Inventory datenstand (processing timestamp) runs from {stamp(ds.min())} to {stamp(ds.max())}; by year: "
           + ", ".join(f"{y}: {_n(n)}" for y, n in years.items()) + f" [{t}]. No record is dated in the download year.")
    yrs = inputs_years(S)
    if yrs:
        quote_meta(S, R, INV_META, "Data basis (Datengrundlage) of positions and heights", r"Baumkataster von Grün Stadt Zürich; Datenstand")
        quote_meta(S, R, INV_META, "Tree positions also come from the swissTLM3D landscape model (swisstopo)", r"swissTLM3D", r"Datenstand")
        quote_meta(S, R, INV_META, "Tree heights come from cantonal LiDAR data", r"LIDAR-Daten")
        R.fact("Input years to mention: " + "; ".join(f"{k}: Datenstand {v}" for k, v in yrs.items())
               + f"; inventory catalogue dateLastUpdated {meta(S, INV_META).get('dateLastUpdated')}.")
    R.fact("Verdict: No. Downloading a frozen file today does not make its positions or heights 2026 observations; they "
           "reflect the input datasets' own Datenstand years (positions from the register and swissTLM3D, heights from LiDAR). "
           f"The catalogue metadata_modified {meta(S, INV_META).get('metadata_modified', '')[:10]} is a catalogue edit, not an observation date.")
    quote_guide(S, R, "Model/drawing results are not verified present-day physical measurements", r"present-day")
    qy = re.search(r"\b(19|20)\d\d\b", q.question)
    later = qy is None or int(ds.max()[:4]) < int(qy.group())
    if yrs and later and any("LiDAR" in k for k in yrs):
        when = f"{qy.group()} observations" if qy else "observations from the download date"
        R.answer(f"{no(q.question)}Downloading the frozen files today does not turn the inventory's positions and heights into "
                 f"{when}: the inventory's datenstand values run from {stamp(ds.min())[:10]} to {stamp(ds.max())[:10]}, and "
                 f"its catalogue was last updated {meta(S, INV_META).get('dateLastUpdated')}.")
        R.answer(f"The input years to mention are {_years_text(yrs)}: positions come from the tree register and swissTLM3D, "
                 "and heights from the LiDAR data.")


def h_namespaces(q, S, R, ctx):
    inv = layer(S, INV)
    sid = src(S, INV)[0]
    ns = _ns_counts(inv)
    sub = inv["baumnummer"].str.extract(r"^([A-Za-z0-9]+_[A-Za-z]+)")[0]
    t = R.ev(sid, "properties.baumnummer prefix (BK_ / TLM3D_)", ", ".join(f"{k}_ {_n(v)}" for k, v in ns.items()))
    R.fact("Inventory IDs by namespace: " + "; ".join(f"{k}_: {_n(v)}" for k, v in ns.items()) + f" (total {_n(len(inv))}) [{t}].")
    tl = sub[sub.str.startswith("TLM3D", na=False)].value_counts()
    gen = pd.crosstab(namespace(inv["baumnummer"]), inv["genauigkeit"])
    tg = R.ev(sid, "properties.genauigkeit by baumnummer prefix", "TLM3D_ rows carry 'TLM3D - ...' genauigkeit values")
    R.fact("TLM3D_ sub-prefixes: " + "; ".join(f"{k}: {_n(v)}" for k, v in tl.items()) + ". genauigkeit values per namespace: "
           + " | ".join(f"{k}_: " + ", ".join(f"{c} {_n(v)}" for c, v in gen.loc[k].items() if v) for k in gen.index) + f" [{tg}].")
    R.fact("Verdict: not interchangeable. BK_ marks records taken from the GSZ Baumkataster (tree register), TLM3D_ marks "
           "points from swisstopo's swissTLM3D landscape model (Einzelbäume / Gehölzflächen); they are different input "
           "sources with different capture methods and accuracy.")
    w = quote_meta(S, R, INV_META, "Register information is given more weight because of its capture accuracy", r"grössere Bedeutung")
    if "BK" in ns and "TLM3D" in ns:
        R.answer(f"The inventory has {_n(ns['BK'])} IDs in the BK_ namespace and {_n(ns['TLM3D'])} in the TLM3D_ namespace ("
                 + " and ".join(f"{k} {_n(v)}" for k, v in tl.items()) + f"), {_n(len(inv))} in total.")
        disjoint = not (set(gen.columns[gen.loc["BK"] > 0]) & set(gen.columns[gen.loc["TLM3D"] > 0]))
        R.answer(f"{no(q.question)}They are not interchangeable labels for one source: BK_ records come from the Grün Stadt Zürich "
                 "tree register (Baumkataster) and TLM3D_ records from swisstopo's swissTLM3D landscape model"
                 + (", with completely separate genauigkeit codings" if disjoint else "")
                 + (", and the metadata gives the register information more weight because of its capture accuracy." if w else "."))


def h_cohort(q, S, R, ctx):
    reg = layer(S, REG)
    sid = src(S, REG)[0]
    street, how = ctx["street"]
    sub = reg[reg["strasse"] == street]
    null = sub["pflanzjahr"].isna()
    loc = f"properties.strasse='{street}'"
    t = R.ev(sid, loc, f"{_n(len(sub))} records; {_n(null.sum())} with null pflanzjahr")
    R.fact(f"Register records with strasse exactly '{street}'{how}: {_n(len(sub))}; with no planting year (pflanzjahr null): "
           f"{_n(null.sum())}; with a known planting year: {_n((~null).sum())} [{t}].")
    said, complete = [], True
    if has(q.question, r"genus|genera|gattung|species|most common"):
        vc = sub["baumgattunglat"].value_counts()
        tg = R.ev(sid, f"{loc}, properties.baumgattunglat (value counts)", f"most common genus {vc.index[0]}: {vc.iloc[0]} records")
        top = vc[vc == vc.iloc[0]]
        R.fact(f"Most common genus (native baumgattunglat value): {', '.join(top.index)} with {_n(vc.iloc[0])} records"
               f"{' (tie)' if len(top) > 1 else ''} [{tg}]. Next: " + "; ".join(f"{k} {_n(v)}" for k, v in vc.iloc[len(top):len(top) + 4].items()) + ".")
        if len(top) == 1 and len(vc) > 1:
            said.append(f"Among the {_n(len(sub))} register records whose strasse is exactly '{street}', the most common genus "
                        f"(baumgattunglat) is {vc.index[0]} with {_n(vc.iloc[0])} records, ahead of {vc.index[1]} with "
                        f"{_n(vc.iloc[1])}.")
        else:
            complete = False
    y = year_threshold(q.question)
    if y:
        k = int((sub["pflanzjahr"] >= y).sum())
        d = int((~null).sum())
        ty = R.ev(sid, f"{loc}, properties.pflanzjahr >= {y} (non-null denominator)", f"{k} of {d} known-year records planted {y}+")
        R.fact(f"Planted in {y} or later: {_n(k)} of {_n(d)} records with a known planting year = {fmt(k / d * 100)}% "
               f"(numerator {_n(k)}, denominator {_n(d)}; the {_n(null.sum())} records without a year are excluded) [{ty}].")
        if d:
            said.append(f"Of the {_n(d)} register records with strasse exactly '{street}' and a known planting year, {_n(k)} "
                        f"were planted in {y} or later, a share of {fmt(k / d * 100)}% (numerator {_n(k)}, denominator "
                        f"{_n(d)}; the {_n(null.sum())} records without a planting year are excluded).")
    if has(q.question, r"\bage\b|biological|old"):
        known = sub["pflanzjahr"].dropna()
        dec = int((known % 10 == 0).sum())
        R.fact(f"pflanzjahr is a planting year, not a germination date: biological age = years since planting plus the "
               f"unknown nursery age at planting, so it cannot be reported as biological age. Among the {_n(len(known))} known "
               f"years, {_n(dec)} ({fmt(dec / len(known) * 100)}%) are round decades, suggesting many are approximate. "
               f"The {_n(null.sum())} missing years must stay missing: filling them with zero would invent values.")
        gq = quote_guide(S, R, "Use native nulls without filling them; do not invent missing field values", r"native nulls")
        if len(known):
            qy = re.search(r"\b(?:19|20)\d\d\b", q.question)
            said.append(f"{no(q.question)}pflanzjahr is the planting year, not a germination date, so it gives at most years "
                        f"since planting ({qy.group() + ' minus pflanzjahr' if qy else 'reference year minus pflanzjahr'}, for the "
                        f"{_n(len(known))} records of '{street}' with a year), which understates biological age by the "
                        "unknown age of the tree when it was planted.")
            said.append(f"The {_n(null.sum())} missing planting years must stay null"
                        + (", as the reading guide says to use native nulls without filling them" if gq else "")
                        + "; filling them with zero would invent values.")
    if not said or has(q.question, r"how many (register )?(records|entries) (are|do|exist)"):
        said.insert(0, f"For strasse '{street}' the register has {_n(len(sub))} records, of which {_n(null.sum())} have no "
                       "planting year (pflanzjahr is null).")
    for s_ in said if complete else []:
        R.answer(s_)


def h_keys(q, S, R, ctx):
    reg, inv = layer(S, REG), layer(S, INV)
    rs, is_ = src(S, REG)[0], src(S, INV)[0]
    bk = inv.loc[inv["baumnummer"].str.startswith("BK_"), ["baumnummer", "pflanzjahr"]]
    keys = set(bk["baumnummer"].str[3:])
    rk = set(reg["baumnummer"].dropna())
    both, ronly, ionly = keys & rk, rk - keys, keys - rk
    t1 = R.ev(is_, "properties.baumnummer starting 'BK_' (prefix removed)", f"{_n(len(keys))} distinct BK_ keys")
    t2 = R.ev(rs, "properties.baumnummer", f"{_n(len(rk))} distinct register baumnummer values")
    R.fact(f"String audit (exact match after removing only the leading 'BK_'): inventory BK_ keys {_n(len(keys))} [{t1}], "
           f"register baumnummer values {_n(len(rk))} [{t2}]. Keys in both: {_n(len(both))}; only in the register: "
           f"{_n(len(ronly))}; only in the inventory BK_ group: {_n(len(ionly))}.")
    if has(q.question, r"plant|fell|label|removed|new"):
        y0 = int(inv["datenstand"].astype(str).max()[:4])
        rsub = reg[reg["baumnummer"].isin(ronly)]
        recent = int((rsub["pflanzjahr"] >= y0).sum())
        R.fact(f"Of the {_n(len(ronly))} register-only keys, {_n(recent)} have pflanzjahr {y0} or later, but "
               f"{_n(len(ronly) - recent)} are older or have no year; so 'planted' would be wrong for many. Inventory-only keys "
               "are simply absent from today's register string list: removal, renumbering or recoding are all possible, and the "
               "sources record no felling event. Verdict: they cannot be labelled planted and felled trees; they are unmatched keys.")
    gq = quote_guide(S, R, "Count records, not inferred physical trees", r"Count records")
    if has(q.question, r"only in"):
        R.answer(f"After removing only the leading 'BK_' from the inventory IDs, {_n(len(ronly))} keys occur only in the register "
                 f"and {_n(len(ionly))} only in the inventory BK_ group ({_n(len(both))} occur in both).")
    elif has(q.question, r"both|common|match"):
        R.answer(f"After removing only the leading 'BK_' from the inventory IDs, {_n(len(both))} keys occur in both the inventory "
                 f"BK_ group ({_n(len(keys))} keys) and the register baumnummer values ({_n(len(rk))} keys).")
    if has(q.question, r"plant|fell|label|removed|new") and ronly:
        y0 = int(inv["datenstand"].astype(str).max()[:4])
        old = len(ronly) - int((reg.loc[reg["baumnummer"].isin(ronly), "pflanzjahr"] >= y0).sum())
        if old > 0:
            R.answer(f"{no(q.question)}They cannot be labelled planted and felled trees: {_n(old)} of the {_n(len(ronly))} "
                     f"register-only keys have a planting year before {y0} or none, and an inventory-only key may have been "
                     "removed, renumbered or recoded, since the sources record no felling event.")
            R.answer("They are unmatched string keys" + (", and the reading guide says to count records, not inferred physical "
                                                          "trees." if gq else "."))


def h_gdo(q, S, R, ctx):
    got = {}
    for name in (REG, INV):
        g = layer(S, name)
        sid = src(S, name)[0]
        if "geometrie_gdo" not in g:
            continue
        n_null = int(g["geometrie_gdo"].isna().sum())
        ok = int((g.geometry.notna() & ~g.geometry.is_empty).sum())
        types = ", ".join(f"{k} {_n(v)}" for k, v in g.geometry.geom_type.value_counts().items())
        t = R.ev(sid, "properties.geometrie_gdo and feature geometry",
                 f"geometrie_gdo null in {_n(n_null)}; {_n(ok)} non-empty geometries")
        R.fact(f"{name}: geometrie_gdo is null in {_n(n_null)} of {_n(len(g))} features, but {_n(ok)} features carry a "
               f"non-empty GeoJSON geometry ({types}, EPSG:4326 lon/lat) [{t}].")
        got[name] = (n_null, ok, len(g), types)
        if name == REG and not has(q.question, r"inventor"):
            break
    R.fact("Verdict: No locations are lost. The tree positions are stored in each feature's GeoJSON geometry; "
           "geometrie_gdo is an empty attribute column, not the location field.")
    for name, (n_null, ok, tot, types) in got.items():
        label = "register" if name == REG else "inventory"
        if ok == tot:
            R.answer(f"{no(q.question)}geometrie_gdo is null in {'all ' if n_null == tot else ''}{_n(n_null)} of the {_n(tot)} "
                     f"{label} features, but every feature still carries its tree location in the GeoJSON geometry member "
                     f"({types}, EPSG:4326 longitude/latitude), so no locations are lost; geometrie_gdo is just an empty "
                     "attribute column, not the location field.")


def h_accuracy(q, S, R, ctx):
    reg = layer(S, REG)
    sid = src(S, REG)[0]
    vals = values_in_text(reg["genauigkeit"], q.question)
    vc = reg["genauigkeit"].value_counts()
    for v in vals[:1]:
        t = R.ev(sid, f"properties.genauigkeit='{v}'", f"{_n(vc[v])} records '{v}'")
        R.fact(f"Register: genauigkeit = '{v}': {_n(vc[v])} of {_n(len(reg))} records ({fmt(vc[v] / len(reg) * 100)}%) [{t}].")
    ta = R.ev(sid, "properties.genauigkeit (value counts)", ", ".join(f"{k} {v}" for k, v in vc.head(3).items()))
    R.fact("All genauigkeit values: " + "; ".join(f"{k}: {_n(v)}" for k, v in vc.items()) + f" [{ta}].")
    for v in [v for v in vals if "unbekannt" in v.lower()][:1]:
        R.fact(f"Verdict: No. '{v}' means unknown quality: the positional accuracy of those points is not known, so they "
               "cannot be treated as accurately surveyed (only the 'Eingemessen' values mark surveyed positions).")
    s1 = quote_meta(S, R, REG_META, "Since 2001 tree positions are surveyed tachymetrically", r"tachymetrisch", r"2001")
    s2 = quote_meta(S, R, REG_META, "Positional accuracy of the trunk centre for tachymetric points", r"Standortgenauigkeit")
    s3 = quote_meta(S, R, REG_META, "Private trees and trees in green spaces are mostly captured less precisely", r"Private Bäume", r"Genauigkeit")
    if not vals:
        return
    v = vals[0]
    R.answer(f"{_n(vc[v])} of the {_n(len(reg))} register locations ({fmt(vc[v] / len(reg) * 100)}%) have genauigkeit = '{v}'.")
    if "unbekannt" in v.lower() and has(q.question, r"accura|survey|justify|treat|trust"):
        m2 = re.search(r"beträgt (.+?) für", s2 or "")
        m3 = re.search(r"Genauigkeit von (.+?) erfasst", s3 or "")
        sy = re.search(r"Seit (\d{4})", s1 or "")
        detail = ""
        if m2:
            detail = (f"; the register metadata gives {m2.group(1).replace(' bis ', ' to ')} only for tachymetrically surveyed "
                      "positions" + (f" (surveyed this way since {sy.group(1)})" if sy else ""))
            if m3:
                detail += f", and mostly {m3.group(1).replace(' bis ', ' to ')} for private and green-space trees"
        R.answer(f"{no(q.question)}That label does not justify treating them as accurately surveyed: it means their positional "
                 f"quality is unknown{detail}.")


def h_crown_diam(q, S, R, ctx):
    reg = layer(S, REG)
    sid = src(S, REG)[0]
    est = quote_meta(S, R, REG_META, "Crown diameters in the register are incomplete, irregularly updated and only estimated",
                     r"Kronendurchmesser im Baumkataster")
    d = quote_meta(S, R, REG_META, "Trees without a crown diameter are drawn with a default diameter", r"kein Kronendurchmesser")
    m = re.search(r"Durchmesser von (\d+(?:\.\d+)?)\s*m", d or "")
    if m:
        v = float(m.group(1))
        n = int((reg["kronendurchmesser"] == v).sum())
        t = R.ev(sid, f"properties.kronendurchmesser={m.group(1)}", f"{_n(n)} records with crown diameter {m.group(1)} m")
        R.fact(f"Register: {_n(n)} of {_n(len(reg))} records ({fmt(n / len(reg) * 100)}%) have kronendurchmesser = {m.group(1)} "
               f"(the default value) [{t}]; a diameter of {m.group(1)} m in an export may be this placeholder, and the data do "
               "not flag which values are defaults.")
        R.fact(f"Verdict: No. A crown diameter of {m.group(1)} m cannot be presented as a measured crown: register crown diameters "
               f"are estimates, and {m.group(1)} m is also the default used for the CAD crown drawing when no diameter exists.")
        asked = numbers(q.question) + [w for k, w in NUMWORDS.items() if re.search(rf"\b{k}\b", q.question.lower())]
        if est and (not asked or v in asked):
            R.answer(f"{no(q.question)}The register metadata says crown diameters are incomplete, irregularly updated and only "
                     f"estimated, and when a tree has no crown diameter the CAD crown drawing uses a default of {m.group(1)} m, "
                     f"so {'an' if m.group(1).startswith('8') else 'a'} {m.group(1)} m value may be that placeholder rather than a measurement.")
            R.answer(f"{_n(n)} of the {_n(len(reg))} register records ({fmt(n / len(reg) * 100)}%) carry kronendurchmesser = "
                     f"{m.group(1)}, and the data do not flag which of them are defaults.")
