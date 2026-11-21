"""FBE claims workbook handlers and the catalogue FBE consumption-test rule (durban_electricity family)."""
import re

from ._durban_electricity_data import CAT, CHANGE, FBE, FBE_WORDS, find_periods, has_, num, pval
from ..core import fmt


def h_rule(D):
    if not (D.S.has(CAT) and re.search(r"\d\s*kwh", D.t) and has_(D.t, r"consumption test|eligib|month")):
        return False
    i, res, tag = D.cat(r"free basic")
    m = res and re.search(r"(less than|below|under|at most|up to|not more than)\s+(\d[\d,.]*)\s*kWh per month",
                          res["description"], re.I)
    if not m:
        return False
    op, thr = m.group(1).lower(), float(m.group(2).replace(",", ""))
    strict = op in ("less than", "below", "under")
    sent = re.search(r"[^.]*" + re.escape(m.group(0)) + r"[^.]*\.", res["description"]).group().strip()
    D.R.fact(f"Catalogue FBE description: \"{sent}\" [{tag}]. Threshold: consumption must be {op} "
             f"{fmt(thr, 0)} kWh per month ({'strict' if strict else 'inclusive'}).")
    says = []
    for x in [float(v.replace(",", "")) for v in re.findall(r"(\d[\d,]*(?:\.\d+)?)\s*kwh", D.t)]:
        ok = x < thr if strict else x <= thr
        D.R.fact(f"{fmt(x, 0)} kWh in a month: {'meets' if ok else 'fails'} the consumption test "
                 f"({fmt(x, 0)} is {'' if ok else 'not '}{op} {fmt(thr, 0)}).")
        says.append(f"{num(x)} kWh {'meets' if ok else 'fails'} it because {num(x)} is {'' if ok else 'not '}{op} "
                    f"{num(thr)}")
    D.R.note("The consumption test is only one condition: the description also requires the household to be indigent. "
             "This is the historical catalogue wording, not a current entitlement decision.")
    if says:
        D.R.answer(f"The frozen catalogue description says: \"{sent}\"")
        D.R.answer("Under that consumption test alone, " + ", while ".join(says) + ".")
        D.R.answer("Being indigent is a separate condition, and this is a historical rule example, not a current "
                   "entitlement decision.")
    return True


def h_fbe(D):
    if not (D.F and has_(D.t, FBE_WORDS)):
        return False
    sheet, header, rows = D.F
    sid = D.S.sid(FBE)
    col = list(header)[-1]
    hdr = header[col]
    by = {lab: (r, v, nf) for lab, r, v, nf in rows}

    def ev(cells, claim):
        return D.R.ev(sid, f"sheet {sheet}, cell{'s' if len(cells) > 1 else ''} {' and '.join(cells)}", claim)
    done = False
    if has_(D.t, r"period labels|how many records|records are supplied|what kind of quantity"):
        tag = ev([f"A{rows[0][1]}:{col}{rows[-1][1]}"], f"{len(rows)} records, {rows[0][0]} to {rows[-1][0]}")
        tag1 = ev([f"{col}1"], f"value column header '{hdr}'")
        D.R.fact(f"FBE claims workbook (sheet {sheet}): {len(rows)} records with period labels "
                 + ", ".join(r[0] for r in rows) + f" (first {rows[0][0]}, last {rows[-1][0]}) [{tag}].")
        D.R.fact(f"Its value column header is '{hdr}' [{tag1}]: an average number of FBE claims per year (an averaged "
                 f"claims indicator), not a total of claims and not a count of households.")
        D.R.answer(f"The free-basic-electricity claims workbook supplies {len(rows)} records, with period labels "
                   + ", ".join(r[0] for r in rows[:-1]) + f" and {rows[-1][0]}.")
        if re.search(r"average", hdr, re.I):
            D.R.answer(f"Its value column, headed '{hdr}', says it contains an average number of FBE claims per year, "
                       f"not a total of claims or a count of households.")
        done = True
    m = re.search(r"\b(largest|highest|biggest|smallest|lowest)\b", D.t)
    if m:
        lo = m.group(1) in ("smallest", "lowest")
        top = sorted(rows, key=lambda r: r[2], reverse=not lo)[:2]
        tag = ev([f"{col}{top[0][1]}"], f"{top[0][0]} = {fmt(top[0][2])}")
        D.R.fact(f"{'Smallest' if lo else 'Largest'} '{hdr}' among {len(rows)} periods: {top[0][0]} (row {top[0][1]}) "
                 f"= {fmt(top[0][2], 0)} (stored {top[0][2]!r}) [{tag}]. Next: {top[1][0]} = {fmt(top[1][2], 0)}.")
        D.R.answer(f"{top[0][0]} has the {m.group(1)} reported average FBE claims figure, {num(top[0][2])} "
                   f"('{hdr}').")
        done = True
    fp = [p for p in D.fbe_periods if p in by]
    if len(fp) >= 2 and has_(D.t, CHANGE):
        a, b = sorted(fp[:2], key=[r[0] for r in rows].index)
        va, vb = by[a][1], by[b][1]
        tag = ev([f"{col}{by[a][0]}", f"{col}{by[b][0]}"], f"{a} = {fmt(va, 0)}, {b} = {fmt(vb, 0)}")
        D.R.fact(f"'{hdr}': {a} = {num(va)}, {b} = {num(vb)}; absolute change = {num(vb - va)}; percentage change "
                 f"relative to {a} = {fmt((vb - va) / va * 100)}% [{tag}].")
        ch = (vb - va) / va * 100
        kind = "increase" if vb > va else "decrease"
        D.R.answer(f"The reported average FBE claims figure went from {num(va)} in {a} to {num(vb)} in {b}, an absolute "
                   f"{kind} of {num(abs(vb - va))} and a percentage {kind} of {fmt(abs(ch))}% relative to {a}."
                   if vb != va else f"The reported average FBE claims figure was {num(va)} in both {a} and {b}.")
        done = True
    if fp and has_(D.t, r"fraction|decimal|unique household|invalid"):
        for p in fp:
            r, v, nf = by[p]
            tag = ev([f"{col}{r}"], f"{p} stored {v!r}, format {nf}")
            D.R.fact(f"{p}: '{hdr}' stored value {v!r} = {fmt(v)} to two decimals (number format '{nf}' displays it "
                     f"as {fmt(v, 0)}) [{tag}].")
        D.R.fact(f"Not invalid: the column is an average ('{hdr}'), so a fractional value is expected; it is an averaged "
                 f"claims figure, not a count of unique households, so it should not be judged as one.")
        if re.search(r"average", hdr, re.I):
            for p in fp:
                r, v, nf = by[p]
                D.R.answer(f"The {p} figure is {fmt(v)} to two decimals (stored as {v!r} and displayed as "
                           f"{fmt(v, 0)} by the '{nf}' number format).")
            D.R.answer(f"No, that does not make it invalid: the column is headed '{hdr}', so it is an average and "
                       f"fractional values are expected, and it is an averaged claims figure, not a count of unique "
                       f"households in the first place.")
        done = True
    if has_(D.t, r"divided by|customer accounts|coverage|share of|as a percentage of") and D.E:
        for p in fp[:1]:
            lab = find_periods(p, D.labels)
            if not lab:
                D.R.fact(f"FBE period {p} has no matching period in the utility series.")
                continue
            er = D.E.by_label(lab[0])
            v, cust = by[p][1], pval(D, er, "cust")
            t1 = ev([f"{col}{by[p][0]}"], f"FBE {p} = {fmt(v, 0)}")
            t2 = D.ev_cells([D.E.cell(er, "cust")], f"{lab[0]} customers = {int(cust):,}")
            D.R.fact(f"FBE {p} matched to utility period {lab[0]}: {num(v)} average FBE claims / {int(cust):,} customer "
                     f"accounts x 100 = {fmt(v / cust * 100)}% [{t1}] [{t2}].")
            D.R.fact("Not a proven coverage rate among eligible households: the numerator is an average claims indicator "
                     "(claims, averaged over the year, not distinct households); the denominator is all municipal "
                     "customer accounts of every type, not eligible (indigent) households; the files contain no count of "
                     "eligible households; and matching the short label to the utility period is an assumption, since "
                     "neither file defines the months of a period.")
            _, res, tg = D.cat(r"free basic")
            rule = ""
            if res:
                D.R.note(f"Catalogue FBE description: \"{' '.join(res['description'].split())}\" [{tg}]")
                m2 = re.search(r"(less than|below|under|at most)\s+(\d[\d,.]*)\s*kWh per month", res["description"], re.I)
                if m2:
                    rule = (f" (the catalogue limits eligibility to indigent households consuming {m2.group(1).lower()} "
                            f"{m2.group(2)} kWh per month)")
            D.dnote("cust")
            D.R.answer(f"Matching FBE {p} to utility period {lab[0]}, the average FBE claims figure of {num(v)} divided by "
                       f"{int(cust):,} customer accounts is {fmt(v / cust * 100)}%.")
            D.R.answer(f"That is not a proven coverage rate among eligible households, because the numerator is an "
                       f"average of claims per year rather than a count of distinct eligible households, the denominator "
                       f"is all municipal customer accounts of every type rather than eligible indigent households{rule}, "
                       f"and the files contain no count of eligible households.")
        done = True
    if not done and not D.R.facts:
        for p in fp:
            r, v, _ = by[p]
            D.R.fact(f"FBE {p}: '{hdr}' = {num(v)} [{ev([f'{col}{r}'], f'{p} = {num(v)}')}].")
            if len(fp) == 1 and not has_(D.t, CHANGE):
                D.R.answer(f"The '{hdr}' figure for {p} in the FBE claims workbook is {num(v)}.")
        tag = ev([f"A{rows[0][1]}:{col}{rows[-1][1]}"], f"{len(rows)} FBE records")
        D.R.fact(f"FBE claims workbook, '{hdr}' by period: " + "; ".join(f"{l} {fmt(v)}" for l, r, v, _ in rows)
                 + f" [{tag}].")
        return True
    return done
