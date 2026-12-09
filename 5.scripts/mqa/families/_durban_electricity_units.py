"""Power-unit, per-account and revenue handlers (durban_electricity family)."""
import re

from ..core import fmt
from ._durban_electricity_data import CAT, FBE_WORDS, has_, load_cat, num, pct, pval, res_file


def h_power(D):
    if not (D.E and has_(D.t, r"p ?\(kw\)|kw\)|s ?\(kva\)|peak.power estimate")):
        return False
    r = D.E.by_label(D.periods[0]) if D.periods else D.E.rows[-1]
    S, pf = pval(D, r, "kva"), pval(D, r, "pf")
    if pf is None:
        D.R.fact(f"{r.label}: power factor cell {D.E.cell(r, 'pf')} is blank, so P = S x PF cannot be computed.")
        return True
    P = S * pf
    tag = D.ev_cells([D.E.cell(r, "kva"), D.E.cell(r, "pf")], f"{r.label}: max kVA {num(S)}, power factor {pf!r}")
    D.R.fact(f"{r.label}: P = S x PF = {num(S)} kVA x {pf!r} (power factor at system peak, {fmt(pct(pf))}%) = "
             f"{fmt(P)} kW (= {fmt(P / 1000)} MW) [{tag}]. Hypothetical estimate under the question's formula, "
             f"not a published value.")
    D.R.answer(f"Using P = S x PF for {r.label}, the maximum of {num(S)} kVA times the recorded power factor at system "
               f"peak of {pf!r} ({fmt(pct(pf))}%) gives {fmt(P)} kW (about {fmt(P / 1000)} MW). This is a hypothetical "
               f"estimate under the question's formula, not a published value.")
    D.dnote("pf")
    return True


def h_kwh_from_kva(D):
    if not (D.E and has_(D.t, r"8,?760|load.factor.*(annual|kwh)|(annual|kwh).*load.factor")):
        return False
    r = D.E.by_label(D.periods[0]) if D.periods else D.E.rows[-1]
    S, lf, sold, pur = (pval(D, r, k) for k in ("kva", "lf", "sold", "purch"))
    if None in (S, lf, sold, pur):
        D.R.fact(f"{r.label}: a needed cell (max kVA, load factor, sold or purchased) is blank, so the product cannot "
                 f"be computed for that period.")
        return True
    est = S * 8760 * lf
    tag = D.ev_cells([D.E.cell(r, k) for k in ("kva", "lf", "sold", "purch")],
                     f"{r.label}: kVA, load factor, sold, purchased")
    D.R.fact(f"No, not exactly. Illustration for {r.label}: {num(S)} kVA x 8760 h x {lf!r} = {fmt(est / 1e6)} million kVAh "
             f"(about {fmt(est / 1e6)} 'GWh' if misread as kWh), versus reported energy purchased {fmt(pur / 1e6)} GWh and energy sold "
             f"{fmt(sold / 1e6)} GWh; the product overshoots purchases by {fmt((est - pur) / pur * 100)}% [{tag}].")
    blank = [x.label for x in D.E.rows if pval(D, x, "lf") is None]
    D.R.fact("Limitations from the dictionary: maximum kVA is apparent power (kVA), so multiplying by hours gives kVAh, "
             "not kWh, unless a power factor is applied; the load factor is a monthly ratio relative to each billing "
             "period's own peak demand, and the column is an average of monthly values, not an annual load factor "
             "against the single annual maximum kVA." + (f" The load factor is blank for {', '.join(blank)}." if blank else ""))
    off = (est - pur) / pur * 100
    D.R.answer("No. Maximum kVA is apparent power, so kVA x 8760 hours gives kVAh rather than kWh unless a power factor "
               "is applied, and the data dictionary defines the load factor per billing period against that period's own "
               "peak demand, so this file's average of monthly load factors is not an annual factor for the single "
               "annual maximum kVA.")
    D.R.answer(f"For {r.label}, {num(S)} kVA x 8760 x {lf!r} = {fmt(est / 1e6)} million kVAh, which "
               f"{'overshoots' if off > 0 else 'undershoots'} the reported energy purchased of {fmt(pur / 1e6)} GWh by "
               f"{fmt(abs(off))}% (energy sold was {fmt(sold / 1e6)} GWh)"
               + (f", and the load factor is blank for {', '.join(blank)}." if blank else "."))
    D.dnote("kva")
    D.dnote("lf")
    return True


def h_per_account(D):
    if not (D.E and has_(D.t, r"per (reported )?(customer|account)|household")) or has_(D.t, FBE_WORDS):
        return False
    r = D.E.by_label(D.periods[0]) if D.periods else D.E.rows[-1]
    sold, cust = pval(D, r, "sold"), pval(D, r, "cust")
    tag = D.ev_cells([D.E.cell(r, "sold"), D.E.cell(r, "cust")], f"{r.label}: sold {num(sold)} kWh, {int(cust):,} customers")
    D.R.fact(f"{r.label}: energy sold / number of customers = {num(sold)} kWh / {int(cust):,} accounts = "
             f"{fmt(sold / cust)} kWh per customer account (= {fmt(sold / cust / 1000)} MWh) [{tag}].")
    D.R.fact("No, it should not be presented as average household electricity use: the customer count covers all "
             "eThekwini Municipality customers (accounts of every type, not households), and energy sold is the total "
             "sold to all of them; the files give no residential split of either.")
    D.dnote("cust")
    users = ""
    if D.S.has(CAT):
        notes = load_cat(D.S.path(CAT)).get("notes", "")
        first = re.split(r"(?<=\.)\s", notes.strip())[0]
        tg = D.R.ev(D.S.sid(CAT), "notes (dataset description)", "distributes power to all types of users")
        D.R.note(f"Catalogue notes: \"{first}\" [{tg}]")
        m = re.search(r"all types of users[^.;]*", first)
        users = f" (the catalogue says the utility distributes power to {m.group().strip()})" if m else ""
    D.R.answer(f"For {r.label}, energy sold per reported customer account is {num(sold)} kWh / {int(cust):,} accounts "
               f"= {fmt(sold / cust)} kWh per account.")
    D.R.answer(f"No, it should not be presented as average household electricity use: the count covers all eThekwini "
               f"Municipality customer accounts of every type, not households{users}, and energy sold is the total sold "
               f"to all of them, with no residential split in the files.")
    return True


def h_revenue(D):
    if not has_(D.t, r"revenue|tariff|price|billing|rand\b"):
        return False
    hdrs = ", ".join(D.E.header.values()) if D.E else ""
    tag = D.ev_cells([f"A1:{max(D.E.header)}1"], "header row: no revenue, tariff or price column") if D.E else ""
    D.R.fact(f"No. The supplied utility workbook columns are: {hdrs} [{tag}]; the FBE workbook holds only "
             f"'{list(D.F[1].values())[-1] if D.F else ''}'. There is no revenue, tariff, price or charge field, so "
             f"energy sold (kWh) cannot be converted into billing revenue. Missing input: the electricity tariffs "
             f"(price per kWh and fixed/demand charges by customer category) or recorded revenue for the period.")
    supplied, unsupplied = set(D.S.names()), []
    for pat in (r"revenue", r"tariff"):
        i, res, tg = D.cat(pat)
        if res and res_file(res) not in supplied:
            unsupplied.append(f"'{res['name']}' ({res_file(res)})")
            D.R.fact(f"The catalogue lists resource '{res['name']}' ({res_file(res)}), but that file is not among the "
                     f"supplied files [{tg}].")
    D.guide(r"not necessarily a supplied file")
    if D.E:
        per = f" for {D.periods[0]}" if D.periods else ""
        D.R.answer(f"No. The supplied workbooks hold energy, maximum demand, loss and customer-count fields plus FBE "
                   f"claims, but no revenue, tariff or price field, so actual billing revenue{per} cannot be calculated; "
                   f"one concrete missing input is the electricity tariff{per} (the price per kWh, by customer "
                   f"category).")
        if unsupplied:
            D.R.answer("The catalogue lists " + " and ".join(unsupplied) + ", but "
                       + ("that file is" if len(unsupplied) == 1 else "those files are") + " not supplied.")
    return True
