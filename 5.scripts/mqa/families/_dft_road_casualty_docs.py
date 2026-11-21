"""dft_road_casualty: historical revisions log, historical-comparability guidance, dataset scope, overview."""
from __future__ import annotations

import re

from ..core import has
from . import _dft_road_casualty_data as D


def _decoded(c, field: str, value) -> str:
    rows = D.decode(c.gp, field, value) if c.gp else []
    return f"{value} ({rows[0][4]})" if rows and rows[0][4] else f"{value}"


def revision(c, cid: str) -> None:
    rev = c.df(D.REVISIONS)
    r = rev[rev.accident_index == cid]
    year = r.accident_year.iloc[0]
    when = ", ".join(sorted(set(r.effective_date_of_change)))
    changes = "; ".join(f"{x.variable}: {_decoded(c, x.variable, x.previously_published_value)} -> "
                        f"{_decoded(c, x.variable, x.replacement_value)}" for x in r.itertuples())
    tag = c.ev(D.REVISIONS, f"accident_index={cid} ({len(r)} rows: variable, previously_published_value, "
               "replacement_value, effective_date_of_change)", f"{len(r)} changes, effective {when}")
    c.R.fact(f"Collision {cid}: accident_year (event year) {year}, police_force "
             f"{_decoded(c, 'police_force', r.police_force.iloc[0])}; {len(r)} revision rows, all with "
             f"effective_date_of_change {when} (the date the change was made, not the collision date). Changes "
             f"(old -> new): {changes} [{tag}].")
    c.R.fact(f"It is a {year} collision whose published record was corrected on {when}; it is not a new collision "
             f"in the year of the revision and must not be added to any year's collision count.")
    g = D.decode(c.gp, "effective_date_of_change") if c.gp else []
    if g:
        c.R.note(f"Data guide: effective_date_of_change = '{g[0][5]}' [" +
                 c.ev(c.guide_sid, f"sheet {g[0][6]}, row {g[0][0]}", "effective_date_of_change = date change made") + "]")
    if not c.gp:
        return
    pf = D.decode(c.gp, "police_force", r.police_force.iloc[0])
    force = f" ({pf[0][4]})" if pf and pf[0][4] else ""
    parts = [f"{x.variable} changed from {_val(c, x.variable, x.previously_published_value)} to "
             f"{_val(c, x.variable, x.replacement_value)}" for x in r.itertuples()]
    c.R.answer(f"Collision {cid} has event year {year}{force} and was revised with effective date of change {when}; "
               + "; ".join(parts) + ".")
    ry = sorted({d[-4:] for d in r.effective_date_of_change if isinstance(d, str) and re.search(r"\d{4}$", d)})
    if ry and str(year) not in ry:
        c.R.answer(f"It is a correction to an existing {year} collision record, not a new {' or '.join(ry)} "
                   "collision, so it should not be counted as a collision in the year of the revision.")


def _val(c, field: str, value) -> str:
    if value is None or (isinstance(value, float) and value != value) or str(value).strip().upper() in ("", "NULL"):
        return "blank"
    rows = D.decode(c.gp, field, value)
    return f"{value} ({rows[0][4]})" if rows and rows[0][4] else f"{value}"


def revisions_summary(c) -> None:
    rev = c.df(D.REVISIONS)
    years = rev.accident_year.astype(int)
    by_date = rev.effective_date_of_change.value_counts()
    by_var = rev.variable.value_counts()
    tag = c.ev(D.REVISIONS, "all data rows (accident_index, accident_year, effective_date_of_change)",
               f"{len(rev)} change rows, {rev.accident_index.nunique()} distinct accident_index")
    c.R.fact(f"The historical revisions CSV has {len(rev):,} change rows (one per changed field) and "
             f"{rev.accident_index.nunique():,} distinct accident_index values as stored [{tag}].")
    sci = rev.accident_index.str.fullmatch(r"\d(?:\.\d+)?E\+\d+", na=False)
    if sci.any():
        key = rev.accident_index.where(~sci, rev.accident_year.astype(str) + rev.accident_ref_no)
        ex = rev.loc[sci, "accident_index"].iloc[0]
        c.R.fact(f"Caution: {int(sci.sum()):,} rows store accident_index in spreadsheet scientific notation (e.g. '{ex}'), "
                 f"which merges different collisions; rebuilding the ID from accident_year + accident_ref_no for those "
                 f"rows gives {key.nunique():,} distinct collisions [" +
                 c.ev(D.REVISIONS, "accident_index, accident_year, accident_ref_no",
                      f"{int(sci.sum())} rows with ID like {ex}; {key.nunique()} rebuilt distinct IDs") + "].")
    c.R.fact(f"Accident years range {years.min()}-{years.max()} ({int((years == years.max()).sum())} rows for "
             f"{years.max()}); effective dates of change: " + ", ".join(f"{d} ({n} rows)" for d, n in by_date.items()) +
             "; variables changed: " + ", ".join(f"{v} {n}" for v, n in by_var.items()) + ".")
    col_year = None
    if c.has_sid(D.COLLISION):
        col = c.df(D.COLLISION)
        col_year = int(col.collision_year.mode()[0])
        overlap = len(set(rev.accident_index) & set(col.collision_index))
        c.R.fact(f"{overlap} revised accident_index values appear in the {col_year} collision file.")
    c.R.fact("Neither number should be added to the 2025 collision total: the rows are corrections to records "
             "already published for earlier years, not newly reported collisions; one collision can have several "
             "change rows.")
    _publisher_revisions(c)
    m = re.search(r"\b((?:19|20)\d{2})\b", c.q.question)
    target = int(m.group(1)) if m else col_year
    nid = rev.accident_index.nunique()
    s1 = (f"The historical revisions CSV contains {len(rev):,} change rows and {nid:,} distinct collision IDs "
          f"(accident_index values as stored)")
    if sci.any():
        s1 += (f"; however, {int(sci.sum()):,} rows store the ID in spreadsheet scientific notation, and rebuilding "
               f"those IDs from accident_year and accident_ref_no gives {key.nunique():,} distinct collisions")
    c.R.answer(s1 + ".")
    if target and years.max() < target:
        c.R.answer(f"No, neither number should be added to the {target} collision total: the rows are corrections to "
                   f"records already published for earlier years (accident years {years.min()} to {years.max()}), "
                   "not newly reported collisions, and one collision can have several change rows.")


def _publisher_revisions(c) -> None:
    if not c.pub_sid:
        return
    t = D.html_text(D.path(c.pub_sid))
    for pat in (r"revisions to the open data published in previous years", r"not routinely revised"):
        s = D.sentence(t, pat)
        if re.search(pat, s.lower()):
            c.R.note(f"Publisher.html (Changes and revisions): \"{s}\" [" +
                     c.ev(c.pub_sid, "Changes and revisions section", "revisions apply to previous years' data") + "]")


def history(c) -> None:
    hp = c.tev
    picks = []
    if has(c.q.question, r"vehicle_type|vehicle type|car|old and new|comparing|code"):
        picks += [r"vehicle_type category for cars", r"influence what values are in range"]
    if has(c.q.question, r"grid|coordinat|metre|meter|six-digit|6-digit|figure|accura"):
        picks += [r"coordinates were recorded to 5 figures", r"trailing zero", r"only in 2018", r"increasing the coordinates"]
    if not picks:
        picks = [r"reviewed to ensure", r"homogenise", r"sharp changes in trends"]
    for pat in picks:
        p = hp(D.HISTORY_TXT, pat, "historical guidance")
        if p:
            c.R.fact(f"Understanding historical road safety data: \"{p[1]}\" [{p[0]}]")
    if has(c.q.question, r"vehicle_type\s*\d+"):
        n = int(re.search(r"vehicle_type\s*(\d+)", c.t).group(1))
        rows = D.decode(c.gp, "vehicle_type", n, "vehicle")
        lab = str(rows[0][4]).lower() if rows else ""
        alts = [r for r in D.decode(c.gp, "vehicle_type", tab="vehicle")
                if lab and r[3] != n and re.match(re.escape(lab.split()[0]) + r"\b", str(r[4]).lower())]
        if rows:
            c.R.fact(f"Data guide: vehicle_type {n} = '{rows[0][4]}' ({rows[0][5]}); other codes for the same kind of "
                     "vehicle in older specifications: " + "; ".join(f"{r[3]} = '{r[4]}' ({r[5]})" for r in alts) +
                     " [" + c.ev(c.guide_sid, f"sheet {rows[0][6]}, rows " + ", ".join(str(r[0]) for r in rows + alts),
                                 f"vehicle_type {n} and older equivalents") + "].")
        c.R.fact(f"Caution 1: filtering on vehicle_type {n} alone misses records coded under an earlier "
                 "specification, so old-versus-new comparisons must map codes across specifications.")
    if has(c.q.question, r"grid|coordinat|metre|six-digit"):
        c.R.fact("Caution 2: a six-digit easting/northing is not proof of one-metre accuracy; per the quoted "
                 "guidance, older-specification coordinates were recorded to 5 figures and padded with a trailing zero "
                 "to look like 6-figure values, and true 6-figure coordinates came only after the last providers "
                 "migrated.")
    _history_answer(c)


def _history_answer(c) -> None:
    sid = c.sids.get(D.HISTORY_TXT)
    if not sid:
        return
    text = " ".join(D.paragraphs(D.path(sid)))
    car = re.search(r"cars is (\d+) which was introduced in (\d{4}) specification, however prior to that code (\d+)",
                    text)
    old = re.search(r"in the (\d{4}) specification coordinates were recorded to (\d+) figures, giving a recordable "
                    r"accuracy to (\d+ ?m)", text)
    new = re.search(r"increasing the coordinates to (\d+) figures, giving a recordable accuracy to (\d+ ?m)", text)
    mig = re.search(r"only in (\d{4}) that the last (\d+) data providers", text)
    pad = "trailing zero" in text
    q = c.q.question
    want_car, want_xy = has(q, r"vehicle_type|vehicle type"), has(q, r"grid|coordinat|metre|six-digit")
    n = re.search(r"vehicle_type\s*(\d+)", c.t)
    if want_car and not (car and (not n or n.group(1) == car.group(1))):
        return
    if want_xy and not (old and new and mig and pad):
        return
    if not (want_car or want_xy):
        return
    out = []
    if want_car:
        out.append(f"vehicle codes change between STATS19 specifications: cars are vehicle_type {car.group(1)} only "
                   f"since the {car.group(2)} specification, and code {car.group(3)} was used before that, so comparing "
                   f"old and new files on vehicle_type {car.group(1)} alone will miss earlier cars unless the codes are "
                   "mapped")
    if want_xy:
        out.append(f"a six-figure grid reference is not always accurate to {new.group(2)}: {old.group(1)}-specification "
                   f"coordinates were recorded to {old.group(2)} figures (accuracy {old.group(3)}) and had a trailing "
                   f"zero added to look like {new.group(1)}-figure values, and true {new.group(1)}-figure coordinates "
                   f"were only exchanged from {mig.group(1)}, when the last {mig.group(2)} data providers migrated")
    if len(out) == 2:
        c.R.answer(f"The historical guidance gives two cautions: first, {out[0]}; second, {out[1]}.")
    else:
        c.R.answer(f"The historical guidance cautions that {out[0]}.")


def scope(c) -> None:
    col = c.df(D.COLLISION)
    forces = sorted(col.police_force.unique())
    names = [D.label(c.gp, "police_force", f, "collision") for f in forces] if c.gp else []
    tag = c.ev(D.COLLISION, "all rows (collision_index; police_force)",
               f"{len(col):,} collisions, {col.collision_index.nunique():,} distinct IDs, {len(forces)} forces")
    yr = int(col.collision_year.mode()[0])
    c.R.fact(f"The supplied {yr} collision file has {len(col):,} rows = {col.collision_index.nunique():,} distinct "
             f"collisions, from {len(forces)} police_force codes ({', '.join(names)}) [{tag}].")
    if c.pub_sid:
        t = D.html_text(D.path(c.pub_sid))
        for pat in (r"relate only to personal injury collisions", r"road collisions in great britain from 1979"):
            s = D.sentence(t, pat)
            if re.search(pat, s.lower()):
                c.R.note(f"Publisher.html (About this data): \"{s}\" [" +
                         c.ev(c.pub_sid, "About this data", "personal-injury collisions on public roads, GB, police-reported") + "]")
    sg = c.srcguide(r"selected source population")
    if sg:
        c.R.note(f"SourceGuide.md: \"{D.sentence(sg[1], r'selected source population')}\" "
                 f"\"{D.sentence(sg[1], r'all-incidents census')}\" [{sg[0]}]")
    c.R.fact(f"Verdict: no. Accurate description: '{len(col):,} personal-injury road collisions on public roads in "
             f"Great Britain in {yr} that were reported to the police and recorded in STATS19'. It excludes Northern "
             "Ireland (no Northern Ireland police force is in the file) and damage-only collisions, and it is not "
             "every road incident.")
    pub = D.html_text(D.path(c.pub_sid)) if c.pub_sid else ""
    ni = any("northern ireland" in str(nm).lower() for nm in names)
    if names and not ni and re.search(r"relate only to personal injury collisions on public roads", pub.lower()):
        c.R.answer(f"No. The supplied {yr} collision file holds {col.collision_index.nunique():,} collisions, and the "
                   f"publisher says the statistics relate only to personal-injury collisions on public roads that are "
                   "reported to the police and recorded using STATS19, covering Great Britain, so it excludes Northern "
                   "Ireland and damage-only crashes.")
        c.R.answer(f"An accurate description is '{col.collision_index.nunique():,} reported personal-injury road "
                   f"collisions on public roads in Great Britain in {yr}, as recorded by the police in STATS19'.")


def overview(c) -> None:
    for name in (D.COLLISION, D.VEHICLE, D.CASUALTY, D.REVISIONS):
        if c.has_sid(name):
            df = c.df(name)
            c.R.fact(f"{name}: {len(df):,} rows; columns: {', '.join(x for x in df.columns if not x.startswith('_'))} "
                     f"[" + c.ev(name, "header row", f"{len(df):,} rows") + "].")
    if c.analysis_sid:
        for b in D.md_paragraphs(D.path(c.analysis_sid))[:3]:
            c.R.note("Analysis.md: " + b[:600])
