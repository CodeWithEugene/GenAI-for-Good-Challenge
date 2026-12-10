"""Mairie de Toulouse "Plan 100 000 arbres" snapshot: records.csv / records.json, DatasetMetadata.json, SourceGuide.txt.

One row per observation year: plantes_annuel (planted, flow), abattus_annuel (removed, stored negative),
solde_net_annuel (annual net, flow), solde_net_cumule (net since 2020, stock).
"""
import csv
import json
import re
from functools import lru_cache

from ..core import Question, Retrieval, Sources, fmt, has, manifest, norm, numbers

PUBLISHER = "Mairie de Toulouse"
COLS = ("plantes_annuel", "abattus_annuel", "solde_net_annuel", "solde_net_cumule")


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    m = manifest()
    return any(S.name(sid) in ("records.csv", "records.json") and m[sid]["Publisher"].strip() == PUBLISHER
               for sid in S.ids)


def _sid(S, name):
    ids = [s for s in S.by_name.get(name, []) if manifest()[s]["Publisher"].strip().startswith(PUBLISHER)
           or "Mairie de Toulouse" in manifest()[s]["Publisher"]]
    return ids[0] if ids else None


@lru_cache(maxsize=4)
def load_csv(path) -> tuple:
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    return tuple({"annee": int(r["annee"]), "type": r["type"], **{c: int(r[c]) for c in COLS}} for r in rows)


@lru_cache(maxsize=4)
def load_json(path) -> tuple:
    rows = json.loads(open(path, encoding="utf-8").read())
    return tuple({"annee": int(r["annee"]), "type": r["type"], **{c: int(r[c]) for c in COLS}} for r in rows)


def totals(rows):
    p = sum(r["plantes_annuel"] for r in rows)
    a = sum(r["abattus_annuel"] for r in rows)
    return p, a, p + a


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    from ..core import DATA
    csv_sid, json_sid = _sid(S, "records.csv"), _sid(S, "records.json")
    meta_sid, guide_sid = _sid(S, "DatasetMetadata.json"), None
    for s in S.by_name.get("SourceGuide.txt", []):
        if "Toulouse" in manifest()[s]["Publisher"]:
            guide_sid = s
    rows = load_csv(DATA / manifest()[csv_sid]["File"]) if csv_sid else load_json(DATA / manifest()[json_sid]["File"])
    src, fname = (csv_sid, "records.csv") if csv_sid else (json_sid, "records.json")
    by_year = {r["annee"]: r for r in rows}
    years_all = sorted(by_year)
    t = norm(q.question)
    qyears = sorted({int(y) for y in re.findall(r"\b(20\d\d)\b", t)})
    nums = [n for n in numbers(q.question) if not (2000 <= n <= 2100 and float(n).is_integer())]

    if json_sid and csv_sid:
        same = load_json(DATA / manifest()[json_sid]["File"]) == rows
        R.note(f"records.csv and records.json hold {'identical' if same else 'DIFFERENT'} values for all "
               f"{len(rows)} observations; the guide says they are two encodings of one dataset, not independent "
               f"corroborating surveys.")

    def row_ev(y, cols, claim):
        return R.ev(src, f"annee={y}, {' and '.join(cols)}", claim)

    def year_fact(y):
        r = by_year[y]
        tag = row_ev(y, ["plantes_annuel", "abattus_annuel", "solde_net_annuel", "solde_net_cumule"],
                     f"{y}: planted {r['plantes_annuel']}, removed {r['abattus_annuel']}, net {r['solde_net_annuel']}, "
                     f"cumulative {r['solde_net_cumule']}")
        R.fact(f"{y} entry: planted {fmt(r['plantes_annuel'], 0)} trees; removed {fmt(-r['abattus_annuel'], 0)} trees "
               f"(stored as {r['abattus_annuel']}, the minus sign only marks removals); annual net addition "
               f"{fmt(r['solde_net_annuel'], 0)} ({fmt(r['plantes_annuel'], 0)} - {fmt(-r['abattus_annuel'], 0)}); "
               f"cumulative net since 2020 (solde_net_cumule) = {fmt(r['solde_net_cumule'], 0)} [{tag}]")

    upd = None  # (year, "month year") of the publisher's stated update, read from the guide text
    if guide_sid:
        mg = re.search(r"the (\d{4}) data\s+were updated in (\w+ \d{4})",
                       (DATA / manifest()[guide_sid]["File"]).read_text(encoding="utf-8"))
        upd = (int(mg[1]), mg[2]) if mg else None

    def upd_note(y):
        return f" The {y} entry was updated in {upd[1]}, per the publisher description." if upd and upd[0] == y and re.search(r"updat|revis", t) else ""

    latest = years_all[-1]
    cum_latest = by_year[latest]["solde_net_cumule"]
    asked = hypo = changed = False

    # hypothetical next period: cumulative + plantings - removals vs benchmark
    if has(t, r"hypothetical|next period|add") and len(nums) >= 2:
        asked = hypo = True
        base_y = qyears[-1] if qyears else latest
        base = by_year[base_y]["solde_net_cumule"]
        add, rem = nums[0], nums[1]
        bench = nums[2] if len(nums) > 2 else None
        new = base + add - rem
        tag = row_ev(base_y, ["solde_net_cumule"], f"{base_y} cumulative net = {base}")
        line = (f"Hypothetical: published {base_y} cumulative net {fmt(base, 0)} [{tag}] + {fmt(add, 0)} plantings "
                f"- {fmt(rem, 0)} removals = {fmt(new, 0)} net trees")
        if bench is not None:
            d = new - bench
            line += (f"; versus the {fmt(bench, 0)} benchmark this is {'above' if d > 0 else 'below' if d < 0 else 'equal to'} "
                     f"it by {fmt(abs(d), 0)} ({'passes' if new >= bench else 'does not pass'})")
        R.fact(line + ". The added figures are the question's assumptions, not observations.")
        ans = (f"Starting from the published {base_y} cumulative net of {fmt(base, 0)} trees, adding {fmt(add, 0)} "
               f"plantings and subtracting {fmt(rem, 0)} removals gives a new net total of {fmt(new, 0)} trees.")
        R.answer(ans)
        if bench is not None:
            d = new - bench
            R.answer(f"That {'would pass' if d > 0 else 'would just meet' if d == 0 else 'would not pass'} the "
                     f"{fmt(bench, 0)} benchmark" + (f", being {fmt(abs(d), 0)} trees {'above' if d > 0 else 'below'} it."
                                                    if d else "."))
        R.answer("The added plantings and removals are hypothetical assumptions, not published observations."
                 + upd_note(base_y))

    # benchmark comparison of the latest cumulative entry
    elif has(t, r"benchmark|target|comparison") and nums:
        asked = True
        y = qyears[-1] if qyears else latest
        c = by_year[y]["solde_net_cumule"]
        bench = nums[0]
        tag = row_ev(y, ["solde_net_cumule"], f"{y} cumulative net = {c}")
        d = c - bench
        R.fact(f"Published {y} cumulative net (solde_net_cumule) = {fmt(c, 0)} trees [{tag}]; against the "
               f"{fmt(bench, 0)} benchmark that is {fmt(c / bench * 100, 1)}% of it (exact {c / bench * 100:.4f}%), "
               f"{fmt(abs(d), 0)} trees {'above' if d >= 0 else 'below'} it.")
        R.answer(f"The published {y} cumulative net entry is {fmt(c, 0)} trees, which is {fmt(c / bench * 100, 1)}% of "
                 f"the {fmt(bench, 0)} benchmark" + (f", {fmt(abs(d), 0)} trees {'above' if d > 0 else 'below'} it."
                                                    if d else ", exactly equal to it.") + upd_note(y))

    # change in cumulative between two entries, reconciled with annual nets
    if has(t, r"go up|increase|between|change|reconcil") and len(qyears) >= 2:
        asked = changed = True
        y0, y1 = qyears[0], qyears[-1]
        c0, c1 = by_year[y0]["solde_net_cumule"], by_year[y1]["solde_net_cumule"]
        t0 = row_ev(y0, ["solde_net_cumule"], f"{y0} cumulative net = {c0}")
        t1 = row_ev(y1, ["solde_net_cumule"], f"{y1} cumulative net = {c1}")
        mids = [y for y in years_all if y0 < y <= y1]
        parts = []
        for y in mids:
            n = by_year[y]["solde_net_annuel"]
            parts.append(f"{y} annual net {fmt(n, 0)} [{row_ev(y, ['solde_net_annuel'], f'{y} annual net = {n}')}]")
        s = sum(by_year[y]["solde_net_annuel"] for y in mids)
        R.fact(f"Cumulative net rose from {fmt(c0, 0)} ({y0}) [{t0}] to {fmt(c1, 0)} ({y1}) [{t1}]: "
               f"increase {fmt(c1 - c0, 0)} trees.")
        R.fact(f"Reconciliation: the annual net entries after {y0}: " + "; ".join(parts) +
               f"; sum = {fmt(s, 0)}, which {'equals' if s == c1 - c0 else 'does NOT equal'} the cumulative increase.")
        R.answer(f"The published cumulative net total rose from {fmt(c0, 0)} trees in the {y0} entry to {fmt(c1, 0)} "
                 f"in the {y1} entry, an increase of {fmt(c1 - c0, 0)} trees.")
        listing = " and ".join(f"{fmt(by_year[y]['solde_net_annuel'], 0)} ({y})" for y in mids)
        if s == c1 - c0:
            R.answer(f"This reconciles exactly with the intervening annual net entries, {listing}, which sum to "
                     f"{fmt(s, 0)}." + upd_note(y1))
        else:
            R.answer(f"The intervening annual net entries, {listing}, sum to {fmt(s, 0)}, which differs from the "
                     f"cumulative increase by {fmt(abs(s - (c1 - c0)), 0)} trees.")

    # totals across all entries
    if not changed and not hypo and has(t, r"\btotal|\bacross\b|\bgross\b|all (the )?(published )?entries"):
        asked = True
        sel = [by_year[y] for y in years_all if (not qyears or qyears[0] <= y <= qyears[-1])]
        p, a, net = totals(sel)
        ys = f"{sel[0]['annee']}-{sel[-1]['annee']}"
        tag = R.ev(src, f"annee={sel[0]['annee']} to {sel[-1]['annee']}, columns plantes_annuel, abattus_annuel",
                   f"{len(sel)} entries: planted sum {p}, removed sum {a}")
        R.fact(f"Across the {len(sel)} entries {ys}: total planted (gross) {fmt(p, 0)}; total removed {fmt(-a, 0)} "
               f"(sum of negative stored values {a}); net addition {fmt(p, 0)} - {fmt(-a, 0)} = {fmt(net, 0)} [{tag}].")
        sn = sum(r["solde_net_annuel"] for r in sel)
        last = sel[-1]
        tl = row_ev(last["annee"], ["solde_net_cumule"], f"{last['annee']} cumulative net = {last['solde_net_cumule']}")
        R.fact(f"Check: sum of annual net = {fmt(sn, 0)}; published {last['annee']} cumulative net = "
               f"{fmt(last['solde_net_cumule'], 0)} [{tl}] ({'consistent' if sn == last['solde_net_cumule'] == net else 'inconsistent'}). "
               f"Gross planting ({fmt(p, 0)}) is larger than the net figure because removals are subtracted.")
        R.answer(f"Across the {len(sel)} published entries from {sel[0]['annee']} to {last['annee']}, total plantings "
                 f"(gross) were {fmt(p, 0)} trees and total removals were {fmt(-a, 0)}, giving a net addition of "
                 f"{fmt(net, 0)} trees.")
        R.answer(f"Gross planting is larger than the net figure because removals are subtracted"
                 + (f"; the net matches the published {last['annee']} cumulative net of "
                    f"{fmt(last['solde_net_cumule'], 0)}." if net == last["solde_net_cumule"] == sn else ".")
                 + upd_note(last["annee"]))

    # someone summed the cumulative column
    if has(t, r"cumulative") and has(t, r"\badded\b|\badding\b|\bsumm(ed|ing)\b|\bevery\b"):
        asked = True
        bad = sum(r["solde_net_cumule"] for r in rows)
        tag = row_ev(latest, ["solde_net_cumule"], f"{latest} cumulative net = {cum_latest}")
        R.fact(f"Use the latest published cumulative entry: {latest} solde_net_cumule = {fmt(cum_latest, 0)} trees "
               f"(net planted minus removed since 2020) [{tag}]. Adding every cumulative entry gives "
               f"{fmt(bad, 0)}, which double counts because each cumulative value already includes all earlier years.")
        R.fact(f"Cross-check: sum of the annual net column {years_all[0]}-{latest} = "
               f"{fmt(sum(r['solde_net_annuel'] for r in rows), 0)}.")
        sn_all = sum(r["solde_net_annuel"] for r in rows)
        R.answer(f"Use the single latest cumulative entry, {fmt(cum_latest, 0)} trees ({latest} solde_net_cumule), "
                 f"which is already the running net of trees planted minus trees removed since {years_all[0]}.")
        R.answer(f"Adding every cumulative entry gives {fmt(bad, 0)}, which counts earlier years again in each later "
                 f"entry" + (f"; the annual net entries sum to the same {fmt(cum_latest, 0)}." if sn_all == cum_latest
                             else ".") + upd_note(latest))

    for y in qyears:
        if y in by_year and not hypo and not changed and (has(t, r"planted|removed|removals|net addition") or not asked):
            year_fact(y)
            asked = True
            r = by_year[y]
            if len(qyears) == 1 and not R.answers:
                R.answer(f"In the {y} entry, {fmt(r['plantes_annuel'], 0)} trees were planted and "
                         f"{fmt(-r['abattus_annuel'], 0)} were removed (stored as {r['abattus_annuel']}; the minus sign "
                         f"only marks removals), a net addition of {fmt(r['solde_net_annuel'], 0)} trees.")
    if not asked:
        for y in years_all:
            year_fact(y)

    if meta_sid:
        m = json.loads((DATA / manifest()[meta_sid]["File"]).read_text(encoding="utf-8"))["dataset_item"]["metas"]["default"]
        desc = re.sub(r"<[^>]+>", " ", m.get("description", ""))
        mt = R.ev(meta_sid, "dataset_item.metas.default.description",
                  "annual planted/removed; net annual = difference; cumulative = sum of net since 2020")
        R.note(f"Metadata description [{mt}] (French): {' '.join(desc.split())[:520]} Meaning: annual planting and "
               f"removal are counts per year; their difference is the annual net balance; the cumulative net balance "
               f"is the running sum of annual nets = trees planted minus trees removed since 2020 under the plan.")
        mod = R.ev(meta_sid, "dataset_item.metas.default.modified",
                   f"catalogue modified {m.get('modified')}")
        R.note(f"Catalogue last-modified timestamp {m.get('modified')} [{mod}] is not the observation year.")
    if guide_sid:
        g = R.ev(guide_sid, "paragraph 1 (flows, stock, negative removals, June 2025 update)",
                 "annual counts are flows; cumulative net is a stock; CSV stores removals negative"
                 + (f"; {upd[0]} data updated {upd[1]}" if upd else ""))
        R.note(f"SourceGuide [{g}]: annual planting/removal counts are flows; the cumulative net column is a stock "
               f"accumulated since 2020; the CSV stores removals with a negative sign; the 2025 data were updated in "
               f"June 2025; hypothetical assumptions in questions are not observations.")
