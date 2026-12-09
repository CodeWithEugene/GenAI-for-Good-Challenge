"""GRDF open data: monthly climate-correction indicators on the GRDF network, annual gas consumption by
region and NAF code, their DatasetMetadata.json files, the definitions PDF and the SourceGuide.

Datasets are told apart by content (column names), never by question ID; files are addressed by
Source_ID because both datasets ship files named records.csv, records.json and DatasetMetadata.json.
"""
from __future__ import annotations

import re

from ..core import DATA, Question, Retrieval, Sources, fmt, has, manifest, norm
from . import _grdf_climate_data as D

MONTHS = {m: i + 1 for i, m in enumerate(("january", "february", "march", "april", "may", "june", "july", "august",
                                           "september", "october", "november", "december"))}
MONTHS_FR = {m: i + 1 for i, m in enumerate(("janvier", "fevrier", "mars", "avril", "mai", "juin", "juillet", "aout",
                                              "septembre", "octobre", "novembre", "decembre"))}
COLS = ("consommation_brute_grdf", "consommation_corrigee_grdf", "correction_climatique_grdf")
SECTOR_EN = {"Résidentiel": "residential", "Tertiaire": "tertiary", "Industrie": "industrial", "Agriculture": "agricultural",
             "Non Affecté": "unassigned"}
UNITS = {"kwh": "kWh", "mwh": "MWh", "gwh": "GWh"}


def _reg(lab):
    """'ILE-DE-FRANCE' -> 'Ile-de-France' for answer text."""
    return re.sub(r"[^\W\d_]+", lambda m: m.group(0) if m.group(0) in ("de", "la", "du", "des", "et") else m.group(0).capitalize(),
                  lab.lower())


def _chg(x):
    return f"{'fell' if x < 0 else 'rose'} by {fmt(abs(x), 2)}%"


def match(q: Question) -> bool:
    m = manifest()
    return any(m[s]["Publisher"] == "GRDF" for s in q.source_ids)


class Ctx:
    def __init__(self, q, S, R):
        self.q, self.S, self.R, self.t = q, S, R, norm(q.question)
        self.role = D.roles(q.source_ids)
        self.years = [int(y) for y in re.findall(r"\b(20[0-3]\d)\b", q.question)]
        pt = D.plain(q.question)
        self.months = []  # [(year, month)] named as 'Month YYYY'
        for m in re.finditer(r"\b(" + "|".join(list(MONTHS) + list(MONTHS_FR)) + r")\s+(?:of\s+)?(20\d\d)\b", pt):
            self.months.append((int(m.group(2)), MONTHS.get(m.group(1)) or MONTHS_FR[m.group(1)]))

    def path(self, *key):
        sid = self.role.get(key)
        return str(DATA / manifest()[sid]["File"]) if sid else None

    def sid(self, *key):
        return self.role.get(key)


# ---------------------------------------------------------------- climate-correction table
def _month_row(c, ym):
    return D.months(c.path("climate", "csv")).get(ym)


def _mlabel(ym):
    return f"{list(MONTHS)[ym[1] - 1].title()} {ym[0]}"


def _ev_month(c, ym, cols, claim):
    return c.R.ev(c.sid("climate", "csv"), f"{_ds(c, 'climate')}, mois_annee={ym[0]}-{ym[1]:02d}-01, "
                  f"columns {', '.join(cols)}", claim)


def sk_month(c: Ctx):
    for ym in c.months:
        r = _month_row(c, ym)
        if not r:
            c.R.fact(f"{_mlabel(ym)}: no row in the climate-correction table (it runs from "
                     f"{min(D.months(c.path('climate', 'csv')))} to {max(D.months(c.path('climate', 'csv')))} as (year, month)).")
            continue
        raw, cor, corr = (r[k] for k in COLS)
        tag = _ev_month(c, ym, COLS + ("version",), f"{_mlabel(ym)}: raw {raw:.0f}, corrected {cor:.0f}, correction {corr:.0f} GWh")
        diff = cor - raw
        c.R.fact(f"{_mlabel(ym)}, GRDF-France perimeter (columns *_grdf, GWh): raw (brute) consumption = {raw:,.0f} GWh; "
                 f"climate-corrected = {cor:,.0f} GWh; published correction_climatique_grdf = {corr:+,.0f} GWh "
                 f"[{tag}]. Version: {r['version']}, integrated {r['date_d_integration']}.")
        line = (f"Reconciliation: corrected minus raw = {cor:,.0f} - {raw:,.0f} = {diff:+,.0f} GWh, versus published correction "
                f"{corr:+,.0f} GWh: ")
        line += ("they agree." if diff == corr else
                 f"mismatch of {diff - corr:+,.0f} GWh (computed minus published); the files give no reason for it.")
        c.R.fact(line)
        c.R.fact(f"Adjustment as % of raw: published correction {corr:+,.0f} / {raw:,.0f} = {fmt(corr / raw * 100, 2)}%"
                 + ("" if diff == corr else f"; using corrected minus raw ({diff:+,.0f}) = {fmt(diff / raw * 100, 2)}%")
                 + f". Corrected/raw = {fmt(cor / raw * 100, 2)}%.")
        if len(c.months) != 1:
            continue
        ml = _mlabel(ym)
        if has(c.t, r"reconcil|subtract|mismatch"):
            verdict = ("which matches the separately published correction exactly" if diff == corr else
                       f"while the separately published correction is {corr:+,.0f} GWh, a mismatch of {abs(diff - corr):,.0f} GWh "
                       f"(the computed difference is {'larger' if diff > corr else 'smaller'})")
            c.R.answer(f"For {ml} ({r['version']} version), corrected consumption of {cor:,.0f} GWh minus raw consumption of "
                       f"{raw:,.0f} GWh gives {diff:+,.0f} GWh, {verdict}.")
            if diff != corr:
                c.R.answer("The source files do not state a reason for the difference.")
        else:
            c.R.answer(f"For {ml}, GRDF gives raw network consumption of {raw:,.0f} GWh and climate-corrected consumption of "
                       f"{cor:,.0f} GWh on the GRDF-France perimeter.")
            extra = "" if diff == corr else f" (corrected minus raw is {diff:+,.0f} GWh, {fmt(diff / raw * 100, 2)}%)"
            c.R.answer(f"The published climate correction is {corr:+,.0f} GWh, i.e. {fmt(corr / raw * 100, 2)}% of the raw figure{extra}.")
    _def_note(c, r"correction climatique \(gwh\)|consommation corrigee .{0,5}consommation brute\)", "definition of the correction column")


def _year_rows(c, y):
    ms = D.months(c.path("climate", "csv"))
    return [(k, ms[k]) for k in sorted(ms) if k[0] == y]


def sk_year(c: Ctx):
    for y in sorted(set(c.years)) or [max(D.months(c.path("climate", "csv")))[0]]:
        rows = _year_rows(c, y)
        if not rows:
            continue
        rm = dict(rows)
        raw = sum(r[COLS[0]] for _, r in rows)
        cor = sum(r[COLS[1]] for _, r in rows)
        corr = sum(r[COLS[2]] for _, r in rows)
        vers = sorted({r["version"] for _, r in rows})
        tag = c.R.ev(c.sid("climate", "csv"), f"{_ds(c, 'climate')}, annee={y} (mois 1-{rows[-1][0][1]}), "
                     f"columns {', '.join(COLS)}", f"{y}: raw {raw:,.0f}, corrected {cor:,.0f}, correction {corr:+,.0f} GWh")
        c.R.fact(f"{y} roll-up of {len(rows)} monthly rows (GRDF-France perimeter): raw = {raw:,.0f} GWh = {fmt(raw / 1000, 2)} TWh; "
                 f"climate-corrected = {cor:,.0f} GWh = {fmt(cor / 1000, 2)} TWh [{tag}].")
        bad = [(k, r[COLS[1]] - r[COLS[0]] - r[COLS[2]]) for k, r in rows if r[COLS[1]] - r[COLS[0]] != r[COLS[2]]]
        gap = ", ".join(f"{_mlabel(k)} (by {d:+,.0f} GWh)" for k, d in bad)
        c.R.fact(f"{y}: corrected minus raw = {cor - raw:+,.0f} GWh; sum of the published monthly corrections = {corr:+,.0f} GWh"
                 + ("" if cor - raw == corr else f" (the two differ by {cor - raw - corr:+,.0f} GWh; the gap comes from {gap})") + ".")
        c.R.fact(f"{y}: corrected total as % of raw total (annual totals, consumption-weighted) = {cor:,.0f} / {raw:,.0f} = "
                 f"{fmt(cor / raw * 100, 2)}%; for contrast the unweighted mean of the 12 monthly corrected/raw ratios is "
                 f"{fmt(sum(r[COLS[1]] / r[COLS[0]] for _, r in rows) / len(rows) * 100, 2)}%.")
        if len(rows) == 12 and len(set(c.years)) == 1:
            if has(c.t, r"percent|%|share|proportion"):
                c.R.answer(f"Over {y} as a whole, the climate-corrected GRDF total of {cor:,.0f} GWh is {fmt(cor / raw * 100, 2)}% "
                           f"of the raw total of {raw:,.0f} GWh.")
                c.R.answer("This uses the annual sums of the twelve monthly GRDF-France values, so each month counts in "
                           "proportion to its consumption rather than equally.")
            if has(c.t, r"twh|roll|differen"):
                c.R.answer(f"Rolling up the twelve months of {y}, raw GRDF consumption was {fmt(raw / 1000, 2)} TWh ({raw:,.0f} GWh) "
                           f"and climate-corrected consumption was {fmt(cor / 1000, 2)} TWh ({cor:,.0f} GWh).")
                if bad:
                    for k, _ in bad:
                        _ev_month(c, k, COLS, f"{_mlabel(k)}: raw {rm[k][COLS[0]]:,.0f}, corrected {rm[k][COLS[1]]:,.0f}, "
                                  f"correction {rm[k][COLS[2]]:+,.0f} GWh")
                c.R.answer(f"The difference, corrected minus raw, is {cor - raw:+,.0f} GWh" + ("." if cor - raw == corr else
                           f"; the published monthly corrections sum to {corr:+,.0f} GWh, the gap coming from monthly rows where "
                           f"corrected minus raw differs from the published correction: {gap}."))
        if len(rows) < 12:
            c.R.note(f"{y} has only {len(rows)} monthly rows in this snapshot.")
        c.R.note(f"Versions of the {y} rows: {', '.join(vers)}.")
        if bad and has(c.t, r"differen|reconcil|mismatch|biggest|largest"):
            c.R.note("Months where corrected minus raw differs from the published correction: "
                     + ", ".join(f"{_mlabel(k)} ({d:+.0f} GWh)" for k, d in bad) + ".")


def sk_biggest(c: Ctx):
    for y in sorted(set(c.years)):
        rows = _year_rows(c, y)
        if not rows:
            continue
        rank = sorted(rows, key=lambda kr: -abs(kr[1][COLS[2]]))
        (k, r) = rank[0]
        tag = _ev_month(c, k, COLS, f"{_mlabel(k)}: correction {r[COLS[2]]:+,.0f} GWh (raw {r[COLS[0]]:,.0f}, corrected {r[COLS[1]]:,.0f})")
        direction = "upward (corrected above raw: the month was milder than the reference climate)" if r[COLS[2]] > 0 else \
            "downward (corrected below raw: the month was colder than the reference climate)"
        c.R.fact(f"Largest {y} correction in magnitude: {_mlabel(k)}, correction_climatique_grdf = {r[COLS[2]]:+,.0f} GWh, {direction}; "
                 f"raw {r[COLS[0]]:,.0f} GWh, corrected {r[COLS[1]]:,.0f} GWh [{tag}].")
        if len(set(c.years)) == 1 and (len(rank) < 2 or abs(rank[1][1][COLS[2]]) != abs(r[COLS[2]])) and r[COLS[2]]:
            up = r[COLS[2]] > 0
            c.R.answer(f"{_mlabel(k)} has the biggest published climate correction in {y}, at {r[COLS[2]]:+,.0f} GWh.")
            c.R.answer(f"The adjustment is {'upward' if up else 'downward'}: climate-corrected consumption of {r[COLS[1]]:,.0f} GWh "
                       f"is {'above' if up else 'below'} raw consumption of {r[COLS[0]]:,.0f} GWh.")
        c.R.fact(f"All {y} monthly corrections (GWh), by size: " + "; ".join(f"{_mlabel(k2)} {r2[COLS[2]]:+,.0f}" for k2, r2 in rank) + ".")
    _def_note(c, r"consommation corrigee est egale", "corrected = observed + correction")


def sk_reference(c: Ctx):
    hit = D.find_par(c.path("pdf"), (3,), r"remarque") if c.path("pdf") else None
    if hit:
        page, par = hit
        periods = re.findall(r"(\d{4})\s*-\s*(\d{4})", par)
        when = re.search(r"en\s*(\d{2}/\d{4})", D.plain(par))
        tag = c.R.ev(c.sid("pdf"), f"page {page}, Définitions, 'Remarque' paragraph", "reference climate changed 01/2024: "
                     + " -> ".join("-".join(p) for p in periods))
        c.R.fact(f"Definitions PDF, page {page} (OCR) [{tag}]: \"{par}\"")
        if len(periods) >= 2:
            c.R.fact(f"So: yes. Up to December 2023 the correction used a Météo-France reference temperature for {'-'.join(periods[0])}; "
                     f"from {when.group(1) if when else 'January 2024'} it uses the updated Météo-France reference climate for "
                     f"{'-'.join(periods[1])}.")
        if len(periods) >= 2 and when:
            mm, yy = (int(x) for x in when.group(1).split("/"))
            start = f"{list(MONTHS)[mm - 1].title()} {yy}"
            prev = f"{list(MONTHS)[(mm - 2) % 12].title()} {yy if mm > 1 else yy - 1}"
            c.R.answer(f"Yes. GRDF changed the reference climate with effect from {start}: the climate correction now uses "
                       f"Météo-France's updated reference based on the period {'-'.join(periods[1])}, replacing the reference "
                       f"temperature for {'-'.join(periods[0])} used up to {prev}.")
            c.R.answer(f"A before-and-after comparison should mention it because climate-corrected figures on either side of {start} "
                       f"are calculated against different reference climates, so part of any change in corrected consumption can "
                       f"come from the change of reference rather than from actual consumption.")
    mp = c.path("climate", "meta")
    if mp:
        s = next((x for x in D.meta_text(mp)["sentences"] if re.search(r"reference climatique", D.plain(x))), None)
        if s:
            tag = c.R.ev(c.sid("climate", "meta"), "metas.default.description", s[:88])
            c.R.fact(f"Dataset metadata description [{tag}]: \"{s}\"")
    _def_note(c, r"climat de reference designe", "reference climate definition")
    c.R.note("Why it matters: corrected (climate-normalised) figures before and after January 2024 are computed against "
             "different reference climates, so part of a before/after change in corrected consumption can come from the change "
             "of reference rather than from consumption; a comparison across the break should say so.")


def sk_profile(c: Ctx):
    codes = sorted(set(re.findall(r"\bp0(1\d)\b", c.t)))
    pdf = c.path("pdf")
    chk, rat = None, None
    for code in codes:
        prof = f"P0{code}"
        hit = None
        if pdf:
            hit = D.find_par(pdf, (4,), rf"\bp0{code}\b\s*=") or D.find_par(pdf, (4,), r"p013 .{0,4}p019") if code >= "13" else \
                D.find_par(pdf, (4,), rf"\bp0{code}\b\s*=")
        if hit:
            page, par = hit
            par = re.sub(r"^[e•*-] ", "", par)
            thr = re.search(r"(\d+(?:[.,]\d+)?)\s*mwh\s*/\s*an", D.plain(par))
            tag = c.R.ev(c.sid("pdf"), f"page {page}, section Profils, {prof}",
                         f"{prof} definition: " + (f"annual consumption threshold {thr.group(1)} MWh/year" if thr else par[:60]))
            c.R.fact(f"Definition of {prof} (PDF page {page}, OCR) [{tag}]: \"{re.sub(r'^[e•*-] ', '', par)}\"")
            uses = " (mostly hot-water or individual cooking uses)" if re.search(r"eau chaude|cuisson", D.plain(par)) else ""
            qty = re.search(r"(\d[\d,.]*)\s*(mwh|kwh|gwh)", c.t)
            if thr and qty:
                lim = float(thr.group(1).replace(",", "."))
                v = float(qty.group(1).replace(",", "")) * {"kwh": 1e-3, "mwh": 1, "gwh": 1e3}[qty.group(2)]
                chk = (prof, f"{qty.group(1)} {UNITS[qty.group(2)]}", v, lim, "faible" in D.plain(par), uses)
                c.R.fact(f"Check: the bill's {qty.group(1)} {qty.group(2).replace('wh', 'Wh').upper().replace('WH', 'Wh')} in a single month is "
                         f"{fmt(v / lim, 2)} times the {prof} annual level of {thr.group(1)} MWh/year in that definition, so the "
                         f"quantity and the profile are inconsistent: check the profile assignment (and the unit) before applying any {prof} ratio.")
        for ym in c.months:
            r = _month_row(c, ym)
            col = f"ratio_consommation_corrigee_consommation_brute_profil_p0{code}_grdf"
            car = f"ratio_correction_climatique_car_p0{code}_grdf"
            if r and r.get(col) is not None:
                tag = _ev_month(c, ym, (col, car), f"{_mlabel(ym)} {prof}: corrected/raw {r[col]}, correction/CAR {r[car]}%")
                c.R.fact(f"{_mlabel(ym)} {prof} indicators (GRDF-France): corrected/raw ratio = {r[col]}; correction / CAR = {r[car]}% "
                         f"[{tag}]. These are profile-wide aggregates, not a customer's own ratio.")
                rat = (_mlabel(ym), r[col])
    if len(codes) == 1 and chk and chk[2] > chk[3] and len(c.months) <= 1:
        prof, qs, v, lim, low, uses = chk
        who = ("low-consumption customers" if low else "customers") + uses
        c.R.answer(f"No, that combination does not make sense under the definitions: {prof} covers {who} using under {lim:g} MWh "
                   f"per year, but the bill shows {qs} in a single month, about {fmt(v / lim, 2)} times that annual level.")
        c.R.answer(f"The first thing to check is the customer's profile assignment (and that the {qs.split()[-1]} unit is right) "
                   f"before applying any {prof} correction ratio.")
        if rat:
            c.R.answer(f"In any case the published {rat[0]} {prof} ratio of corrected to raw consumption ({rat[1]}) is an aggregate "
                       f"over all {prof} customers on the GRDF-France perimeter, not a customer-specific factor.")
    if pdf:
        pars = [re.sub(r"^[e•*-] ", "", x) for x in D.paragraphs(D.ocr_page(pdf, 4)) if re.match(r"^[e•*-]? ?p0\d\d", D.plain(x))]
        if pars:
            c.R.note("All profile definitions (PDF page 4, OCR): " + " | ".join(pars))
        _def_note(c, r"consommation corrigee/consommation brute pour le profil", "profile ratio definition")
        _def_note(c, r"indicateurs par profil", "profile indicators: GRDF-France only")
    _guide(c, r"hypothetical|household-level")


def _def_note(c, pattern, label):
    if not c.path("pdf"):
        return
    hit = D.find_par(c.path("pdf"), (3, 4, 5), pattern)
    if hit:
        tag = c.R.ev(c.sid("pdf"), f"page {hit[0]}", f"{label}"[:88])
        c.R.note(f"PDF page {hit[0]} ({label}, OCR of French text) [{tag}]: \"{hit[1][:600]}\"")


# ---------------------------------------------------------------- annual regional table
def sk_per_point(c: Ctx):
    p = c.path("annual", "csv")
    rows = D.csv_rows(p)
    labels = sorted({r["libelle_region_administrative"] for r in rows})
    regs = D.regions_in(c.q.question, labels)
    sector = next((s for s, pat in D.SECTORS if re.search(pat, D.plain(c.q.question))), "Résidentiel")
    years = sorted(set(c.years)) or [max(int(r["annee_consommation"]) for r in rows)]
    unit_mwh = has(c.t, r"mwh")
    res = {}
    for reg in regs:
        for y in years:
            a = D.annual_totals(p, reg, y, sector)
            if not a["rows"] or not a["points"]:
                c.R.fact(f"No {sector} rows for {reg} {y}.")
                continue
            per = a["mwh"] / a["points"]
            res[(reg, y)] = (a, per)
            tag = c.R.ev(c.sid("annual", "csv"), f"{_ds(c, 'annual')}, annee_consommation={y}, "
                         f"libelle_region_administrative={reg}, libelle_grand_secteur_activite={sector}, columns "
                         f"consommation_annuelle_en_mwh and nombre_points_de_livraison",
                         f"{reg} {y} {sector}: {a['mwh']:,.3f} MWh, {a['points']:,.0f} points")
            c.R.fact(f"{reg} {y}, sector {sector} ({len(a['rows'])} row{'s' if len(a['rows']) > 1 else ''}): consumption {a['mwh']:,.3f} MWh / {a['points']:,.0f} delivery points "
                     f"= {fmt(per * 1000, 1)} kWh per delivery point = {fmt(per, 2)} MWh per point [{tag}]. nombre_iris_secretises (IRIS secretised) = {a['iris']:.0f}.")
    if len(years) == 2:
        y0, y1 = years
        for reg in regs:
            if (reg, y0) in res and (reg, y1) in res:
                (a0, p0), (a1, p1) = res[(reg, y0)], res[(reg, y1)]
                c.R.fact(f"{reg} {y0}->{y1} ({y0} baseline): total consumption {fmt((a1['mwh'] / a0['mwh'] - 1) * 100, 2)}%; "
                         f"delivery points {fmt((a1['points'] / a0['points'] - 1) * 100, 2)}%; consumption per delivery point "
                         f"{fmt((p1 / p0 - 1) * 100, 2)}% ({fmt(p0 * 1000, 1)} -> {fmt(p1 * 1000, 1)} kWh). "
                         + ("Not the same rate: the number of delivery points also changed." if abs(p1 / p0 - a1['mwh'] / a0['mwh']) > 1e-4 else ""))
    if len(regs) == 2:
        base = regs[1]
        m = re.search(r"(\w[\w\s'-]*?)\s+as (?:the )?baseline|(?:against|relative to|compared (?:with|to)|versus)\s+([\w\s'-]+)", D.plain(c.q.question))
        if m:
            bb = D.regions_in(m.group(0), labels)
            base = bb[-1] if bb else base
        other = regs[0] if base == regs[1] else regs[1]
        for y in years:
            if (base, y) in res and (other, y) in res:
                pb, po = res[(base, y)][1], res[(other, y)][1]
                c.R.fact(f"{y}: {other} {fmt(po, 2)} MWh per point vs {base} {fmt(pb, 2)} MWh per point; {other} is "
                         f"{fmt((po / pb - 1) * 100, 2)}% {'higher' if po > pb else 'lower'} than {base} ({base} baseline; "
                         f"difference {fmt(po - pb, 2)} MWh = {fmt((po - pb) * 1000, 1)} kWh per point).")
    _per_point_answer(c, regs, years, sector, res)
    mp = c.path("annual", "meta")
    if mp:
        mt = D.meta_text(mp)
        tag = c.R.ev(c.sid("annual", "meta"), "fields nombre_points_de_livraison, consommation_annuelle_en_mwh; metas.default.description",
                     f"{mt['title']}"[:88])
        c.R.note(f"Dataset '{mt['title']}' (publisher {mt['publisher']}, modified {mt['modified']}) [{tag}]: "
                 + " ".join(mt["sentences"][:2]))
    c.R.note("The divisor is the number of gas delivery points (nombre_points_de_livraison, i.e. connections/meters on the GRDF network), "
             "not residents or dwellings: a figure per delivery point is not consumption per resident, and one point can serve "
             "a collective building. The table holds no population counts.")
    _guide(c, r"different units and populations")


def _per_point_answer(c, regs, years, sector, res):
    sec = SECTOR_EN.get(sector, sector.lower())
    if not all((r, y) in res for r in regs for y in years):
        return
    if len(regs) == 1 and len(years) == 1:
        (a, per), reg, y = res[(regs[0], years[0])], regs[0], years[0]
        c.R.answer(f"In {y}, {sec} gas use in {_reg(reg)} was {fmt(per * 1000, 1)} kWh per delivery point ({fmt(per, 2)} MWh), "
                   f"from {a['mwh']:,.2f} MWh of consumption divided by {a['points']:,.0f} delivery points.")
        if has(c.t, r"resident|person|capita|inhabitant|people"):
            c.R.answer("This is consumption per GRDF gas delivery point (connection), not per resident; the table holds no population figures.")
    elif len(regs) == 1 and len(years) == 2:
        reg, (y0, y1) = regs[0], years
        (a0, p0), (a1, p1) = res[(reg, y0)], res[(reg, y1)]
        pt, pp, pn = (a1["mwh"] / a0["mwh"] - 1) * 100, (p1 / p0 - 1) * 100, (a1["points"] / a0["points"] - 1) * 100
        same = fmt(pt, 2) == fmt(pp, 2)
        lead = ("Yes. " if same else "No. ") if has(c.t, r"same rate|same pace|same as") else ""
        c.R.answer(f"{lead}Between {y0} and {y1} in {_reg(reg)}, with {y0} as the baseline, total {sec} gas consumption {_chg(pt)} "
                   f"(from {a0['mwh']:,.2f} to {a1['mwh']:,.2f} MWh), while consumption per delivery point {_chg(pp)} "
                   f"(from {fmt(p0 * 1000, 1)} to {fmt(p1 * 1000, 1)} kWh).")
        if not same:
            c.R.answer(f"The two rates differ because the number of delivery points also changed: it {_chg(pn)} "
                       f"(from {a0['points']:,.0f} to {a1['points']:,.0f}).")
    elif len(regs) == 2 and len(years) == 1:
        y = years[0]
        base = regs[1]
        m = re.search(r"(\w[\w\s'-]*?)\s+as (?:the )?baseline|(?:against|relative to|compared (?:with|to)|versus)\s+([\w\s'-]+)", D.plain(c.q.question))
        if m:
            bb = D.regions_in(m.group(0), [regs[0], regs[1]])
            base = bb[-1] if bb else base
        other = regs[0] if base == regs[1] else regs[1]
        (ab, pb), (ao, po) = res[(base, y)], res[(other, y)]
        c.R.answer(f"In {y}, {sec} gas use was {fmt(po, 2)} MWh per delivery point in {_reg(other)} ({ao['mwh']:,.2f} MWh over "
                   f"{ao['points']:,.0f} points) and {fmt(pb, 2)} MWh per delivery point in {_reg(base)} ({ab['mwh']:,.2f} MWh over "
                   f"{ab['points']:,.0f} points).")
        c.R.answer(f"With {_reg(base)} as the baseline, {_reg(other)} is {fmt(abs(po / pb - 1) * 100, 2)}% "
                   f"{'higher' if po > pb else 'lower'} ({fmt(abs(po - pb) * 1000, 1)} kWh per point).")


def overview(c: Ctx):
    if c.path("climate", "csv"):
        ms = D.months(c.path("climate", "csv"))
        last = max(ms)
        c.R.fact(f"Climate-correction table: monthly rows from {_mlabel(min(ms))} to {_mlabel(last)} (latest version "
                 f"{ms[last]['version']}).")
        c.years = c.years or [last[0] - 1]
        sk_year(c)
    if c.path("annual", "csv"):
        rows = D.csv_rows(c.path("annual", "csv"))
        ys = sorted({r["annee_consommation"] for r in rows})
        regs = sorted({r["libelle_region_administrative"] for r in rows})
        tag = c.R.ev(c.sid("annual", "csv"), f"{_ds(c, 'annual')}, columns annee_consommation, libelle_region_administrative",
                     f"years {ys[0]}-{ys[-1]}, {len(regs)} regions")
        c.R.fact(f"Annual regional table: {len(rows)} rows, years {', '.join(ys)}; regions: {', '.join(regs)}; sectors: "
                 f"{', '.join(sorted({r['libelle_grand_secteur_activite'] for r in rows}))} [{tag}].")


def _ds(c, kind):
    """Dataset label for a locator: the publisher dataset id from the manifest Source_URL."""
    url = manifest()[c.sid(kind, "csv")]["Source_URL"]
    return f"dataset {url.rstrip('/').rsplit('/', 1)[-1]}"


def _guide(c, pattern):
    sid = c.sid("guide")
    if not sid:
        return
    txt = c.S.text(sid)
    flat = re.sub(r"\s+", " ", "\n".join(txt.splitlines()[1:]))
    sents = [s for s in re.split(r"(?<=\.)\s+", flat) if re.search(pattern, norm(s))]
    if sents:
        m = re.search(r"\s+".join(map(re.escape, sents[0].split()[:4])), txt)
        ln = txt[:m.start()].count("\n") + 1 if m else None
        tag = c.R.ev(sid, f"line {ln}" if ln else "text", sents[0][:88])
        c.R.note(f"SourceGuide [{tag}]: {sents[0]}")


SKILLS = (
    (lambda c: re.search(r"\bp0?1\d\b", c.t) and c.path("climate", "csv"), sk_profile),
    (lambda c: has(c.t, r"reference climate|reference period|climate reference|1991|normals?\b"), sk_reference),
    (lambda c: has(c.t, r"biggest|largest|maximum|highest|greatest") and c.path("climate", "csv") and c.years, sk_biggest),
    (lambda c: c.months and c.path("climate", "csv") and not re.search(r"\bp0?1\d\b", c.t), sk_month),
    (lambda c: not c.months and c.years and has(c.t, r"as a whole|twelve months|12 months|roll up|annual total|whole year|full year")
     and c.path("climate", "csv") and not has(c.t, r"delivery point"), sk_year),
    (lambda c: has(c.t, r"delivery point|per point|points? de livraison|per customer|per connection") and c.path("annual", "csv"), sk_per_point),
)


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    c = Ctx(q, S, R)
    fired = [fn for trig, fn in SKILLS if trig(c)]
    for fn in fired:
        fn(c)
    if not fired:
        overview(c)
    if len(fired) != 1:  # composed answers only for a single, recognised question type
        R.answers.clear()
    if any(fn in fired for fn in (sk_month, sk_year, sk_biggest)):
        _def_note(c, r"grdf france qui regroupe", "perimeters")
        _guide(c, r"provisional/final")
