"""Attribute, count and catalogue-metadata handlers for zurich_trees. Each handler is (trigger, function)."""
from __future__ import annotations

import re

import pandas as pd

from ..core import fmt, has
from ._zurich_trees_data import (INV, INV_META, REG, REG_META, inputs_years, layer, meta, namespace,
                                 quote_guide, quote_meta, src, stamp, values_in_text, year_threshold)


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
    quote_guide(S, R, "Keep native nulls; do not fill or treat them as errors", r"native nulls")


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
    quote_guide(S, R, "Use native nulls without filling them", r"native nulls")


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


def h_scope(q, S, R, ctx):
    reg = layer(S, REG)
    sid = src(S, REG)[0]
    quote_meta(S, R, REG_META, "Register scope: all city trees in street space managed or maintained by Grün Stadt Zürich",
               r"alle städtischen Bäume", fields=("notes",))
    quote_meta(S, R, REG_META, "Supplemented by the fruit-tree inventory, trees of selected public green spaces and private trees",
               r"^Ergänzt wird", fields=("notes",))
    quote_meta(S, R, REG_META, "Complete coverage of trees in green spaces is planned but only being implemented step by step",
               r"flächendeckende Erfassung")
    quote_meta(S, R, INV_META, "The register is limited to city-maintained trees; there is no information on trees on private land",
               r"limitiert auf die städtisch")
    quote_meta(S, R, INV_META, "Even the city-wide inventory covers the city area excluding forest (Wald)", r"excl\. Wald")
    tab = reg["status"].value_counts()
    t = R.ev(sid, "properties.status (value counts)", ", ".join(f"{k} {v}" for k, v in tab.head(4).items()))
    R.fact(f"Register: {_n(len(reg))} records; status breakdown " + "; ".join(f"{k}: {_n(v)}" for k, v in tab.items()) + f" [{t}].")
    R.fact("Verdict: No. The register is a management register of city-maintained trees (street trees, fruit trees, "
           "selected public green spaces, some private trees); it is not a census of every tree, private gardens are "
           "covered only selectively and woodland/forest is not included.")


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
        quote_meta(S, R, INV_META, "Tree heights come from cantonal LiDAR data", r"LIDAR-Daten")
        R.fact("Input years to mention: " + "; ".join(f"{k}: Datenstand {v}" for k, v in yrs.items())
               + f"; inventory catalogue dateLastUpdated {meta(S, INV_META).get('dateLastUpdated')}.")
    R.fact("Verdict: No. Downloading a frozen file today does not make its positions or heights 2026 observations; they "
           "reflect the input datasets' own Datenstand years (positions from the register and swissTLM3D, heights from LiDAR). "
           f"The catalogue metadata_modified {meta(S, INV_META).get('metadata_modified', '')[:10]} is a catalogue edit, not an observation date.")
    quote_guide(S, R, "Model/drawing results are not verified present-day physical measurements", r"present-day")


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
    quote_meta(S, R, INV_META, "Register information is given more weight because of its capture accuracy", r"grössere Bedeutung")


def h_cohort(q, S, R, ctx):
    reg = layer(S, REG)
    sid = src(S, REG)[0]
    street, how = ctx["street"]
    sub = reg[reg["strasse"] == street]
    null = sub["pflanzjahr"].isna()
    loc = f"register.geojson, properties.strasse='{street}'"
    t = R.ev(sid, loc, f"{_n(len(sub))} records; {_n(null.sum())} with null pflanzjahr")
    R.fact(f"Register records with strasse exactly '{street}'{how}: {_n(len(sub))}; with no planting year (pflanzjahr null): "
           f"{_n(null.sum())}; with a known planting year: {_n((~null).sum())} [{t}].")
    if has(q.question, r"genus|genera|gattung|species|most common"):
        vc = sub["baumgattunglat"].value_counts()
        tg = R.ev(sid, f"{loc}, properties.baumgattunglat (value counts)", f"most common genus {vc.index[0]}: {vc.iloc[0]} records")
        top = vc[vc == vc.iloc[0]]
        R.fact(f"Most common genus (native baumgattunglat value): {', '.join(top.index)} with {_n(vc.iloc[0])} records"
               f"{' (tie)' if len(top) > 1 else ''} [{tg}]. Next: " + "; ".join(f"{k} {_n(v)}" for k, v in vc.iloc[len(top):len(top) + 4].items()) + ".")
    y = year_threshold(q.question)
    if y:
        k = int((sub["pflanzjahr"] >= y).sum())
        d = int((~null).sum())
        ty = R.ev(sid, f"{loc}, properties.pflanzjahr >= {y} (non-null denominator)", f"{k} of {d} known-year records planted {y}+")
        R.fact(f"Planted in {y} or later: {_n(k)} of {_n(d)} records with a known planting year = {fmt(k / d * 100)}% "
               f"(numerator {_n(k)}, denominator {_n(d)}; the {_n(null.sum())} records without a year are excluded) [{ty}].")
    if has(q.question, r"\bage\b|biological|old"):
        known = sub["pflanzjahr"].dropna()
        dec = int((known % 10 == 0).sum())
        R.fact(f"pflanzjahr is a planting year, not a germination date: biological age = years since planting plus the "
               f"unknown nursery age at planting, so it cannot be reported as biological age. Among the {_n(len(known))} known "
               f"years, {_n(dec)} ({fmt(dec / len(known) * 100)}%) are round decades, suggesting many are approximate. "
               f"The {_n(null.sum())} missing years must stay missing: filling them with zero would invent values.")
        quote_guide(S, R, "Use native nulls without filling them; do not invent missing field values", r"native nulls")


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
    quote_guide(S, R, "Count records, not inferred physical trees", r"Count records")


def h_gdo(q, S, R, ctx):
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
        if name == REG and not has(q.question, r"inventor"):
            break
    R.fact("Verdict: No locations are lost. The tree positions are stored in each feature's GeoJSON geometry; "
           "geometrie_gdo is an empty attribute column, not the location field.")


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
    quote_meta(S, R, REG_META, "Since 2001 tree positions are surveyed tachymetrically", r"tachymetrisch", r"2001")
    quote_meta(S, R, REG_META, "Positional accuracy of the trunk centre for tachymetric points", r"Standortgenauigkeit")
    quote_meta(S, R, REG_META, "Private trees and trees in green spaces are mostly captured less precisely", r"Private Bäume", r"Genauigkeit")


def h_crown_diam(q, S, R, ctx):
    reg = layer(S, REG)
    sid = src(S, REG)[0]
    quote_meta(S, R, REG_META, "Crown diameters in the register are incomplete, irregularly updated and only estimated",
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
