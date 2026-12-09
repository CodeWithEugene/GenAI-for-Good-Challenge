"""eThekwini / Durban EDGE electricity family: annual utility series (electricity-use-ethekwini.xlsx),
annual free basic electricity (FBE) claims, the PDF data dictionary, the CKAN catalogue record and the
organiser SourceGuide. Percent columns are stored as fractions (dictionary: value x 100 = percent)."""
import re

from ..core import Question, Retrieval, Sources, fmt, norm
from ._durban_electricity_data import (CAT, CHANGE, DICT, ELEC, FBE, FBE_WORDS, GUIDE, METRICS, WORDS, cat_resource,
                                       dict_entry, find_periods, has_, load_cat, load_dict, load_elec, load_fbe, num,
                                       pct, pval)
from ._durban_electricity_fbe import h_fbe, h_rule
from ._durban_electricity_units import h_kwh_from_kva, h_per_account, h_power, h_revenue



def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return S.has(ELEC) or S.has(FBE)


class Ctx:
    def __init__(self, q, S, R):
        self.q, self.S, self.R, self.t = q, S, R, norm(q.question)
        self.E = load_elec(S.path(ELEC)) if S.has(ELEC) else None
        self.F = load_fbe(S.path(FBE)) if S.has(FBE) else None
        self.labels = [r.label for r in self.E.rows] if self.E else []
        self.periods = find_periods(self.t, self.labels)
        self.fbe_periods = find_periods(self.t, [r[0] for r in self.F[2]]) if self.F else []
        found = [(re.search(p, self.t).start(), k) for k, p in WORDS.items() if re.search(p, self.t)]
        self.metrics = [k for _, k in sorted(found)]

    # evidence helpers
    def ev_cells(self, cells, claim):
        cells = list(dict.fromkeys(cells))
        txt = cells[0] if len(cells) == 1 else ", ".join(cells[:-1]) + " and " + cells[-1]
        many = len(cells) > 1 or ":" in txt
        return self.R.ev(self.S.sid(ELEC), f"sheet {self.E.sheet}, cell{'s' if many else ''} {txt}", claim)

    def dnote(self, key, lead=""):
        if not self.S.has(DICT):
            return
        title, body = dict_entry(self.S.path(DICT), key)
        if title:
            tag = self.R.ev(self.S.sid(DICT), f"page 1, entry '{title}'", f"definition of '{title}'")
            self.R.note(f"{lead}Data dictionary entry '{title}': {body} [{tag}]")

    def cat(self, pattern):
        if not self.S.has(CAT):
            return None, None, None
        i, res = cat_resource(self.S.path(CAT), pattern)
        tag = self.R.ev(self.S.sid(CAT), f"resources[{i}].description ({res['name']})",
                        f"catalogue resource '{res['name'][:60]}'") if res else None
        return i, res, tag

    def guide(self, pattern):
        if not self.S.has(GUIDE):
            return
        for i, s in enumerate(re.split(r"(?<=\.)\s+", self.S.text(GUIDE)), 1):
            if re.search(pattern, s, re.I):
                tag = self.R.ev(self.S.sid(GUIDE), f"inventory note, sentence {i}", s[:85])
                self.R.note(f"SourceGuide: \"{s.strip()}\" [{tag}]")

    def val_str(self, r, key):
        v = self.E.v(r, key)
        if v is None:
            return "blank"
        _, name, unit, frac = METRICS[key] if key in METRICS else (0, key, "%", True)
        if key.endswith("_g") or frac:
            return f"{fmt(pct(v))}% (stored fraction {v!r})"
        return f"{num(v)} {unit}"


SHORT = {"kva": "maximum kVA", "sold": "energy sold", "purch": "energy purchased", "cust": "customer accounts",
         "loss": "reported loss share", "pf": "power factor at system peak", "lf": "average monthly load factor"}


def verb(x):
    return "rose" if x > 0 else "fell" if x < 0 else "was unchanged"


# ---------------------------------------------------------------- utility series handlers
def h_records(D):
    if not (D.E and has_(D.t, r"populated|how many .*records|looks longer|first and last|record count")) \
            or has_(D.t, FBE_WORDS):
        return False
    E, rows = D.E, D.E.rows
    tag = D.ev_cells([f"A{rows[0].row}:A{rows[-1].row}"], f"{len(rows)} period labels, {rows[0].label} (row "
                     f"{rows[0].row}) to {rows[-1].label} (row {rows[-1].row})")
    last_col = max(E.header)
    D.R.fact(f"The electricity sheet '{E.sheet}' has {len(rows)} populated period records (rows {rows[0].row}-"
             f"{rows[-1].row} under the header in row 1, columns A-{last_col}); first period label {rows[0].label}, "
             f"last period label {rows[-1].label} [{tag}].")
    empty = E.max_row > rows[-1].row and not E.tail  # rows below the last record exist and are all empty
    if empty:
        tg = D.R.ev(D.S.sid(ELEC), f"sheet {E.sheet}, used range {E.dims}, rows {rows[-1].row + 1}:{E.max_row}",
                    f"rows {rows[-1].row + 1}-{E.max_row} are inside the used range and hold no stored values")
        D.R.fact(f"The sheet's recorded used range is {E.dims} (max row {E.max_row}), so rows {rows[-1].row + 1}-"
                 f"{E.max_row} lie inside the range but hold no values; they are not records [{tg}].")
    D.R.answer(f"The electricity sheet has {len(rows)} populated period records, in rows {rows[0].row} to "
               f"{rows[-1].row} of {E.sheet}; the first period label is {rows[0].label} and the last is "
               f"{rows[-1].label}.")
    if empty:
        D.R.answer(f"The sheet's recorded used range extends to {E.dims}, but rows {rows[-1].row + 1} to {E.max_row} "
                   f"hold no values, so they are not records.")
    return True


def h_calendar(D):
    if not (D.E and has_(D.t, r"calendar|january|december|jan(uary)?-to-dec")):
        return False
    r = D.E.by_label(D.periods[0]) if D.periods else D.E.rows[-1]
    tag = D.ev_cells([f"A{r.row}"], f"period label '{r.label}' (stored as text)")
    a, b = r.label.split("/")
    D.R.fact(f"No. The final record (row {r.row}) is labelled '{r.label}' [{tag}], a split-year period spanning parts "
             f"of {a} and {b}, not calendar year {b}. Keep the source label '{r.label}'.")
    titles = [t for t, _ in load_dict(D.S.path(DICT))] if D.S.has(DICT) else []
    if titles:
        tg = D.R.ev(D.S.sid(DICT), "page 1, data title column", "dictionary lists fields; no entry defines Year")
        D.R.fact(f"Neither workbook nor the data dictionary states the start and end months of a period: the dictionary "
                 f"defines {len(titles)} fields ({titles[0]} ... {titles[-1]}) and has no entry for the Year column "
                 f"[{tg}]. A January-to-December interval is therefore not known from the files.")
        which = "final record" if r is D.E.rows[-1] else "record"
        D.R.answer(f"No. The {which} is labelled {r.label}, a split-year period spanning parts of {a} and {b}, and "
                   f"neither workbook nor the data dictionary states the start and end months of a period, so a "
                   f"January-to-December interval is not known. It should not be relabelled as calendar year {b}; "
                   f"keep the source label {r.label}.")
    if D.S.has(CAT):
        notes = load_cat(D.S.path(CAT)).get("notes", "")
        m = re.search(r"[^.\n]*available from[^.\n]*", notes)
        if m:
            tg = D.R.ev(D.S.sid(CAT), "notes", m.group().strip())
            D.R.note(f"Catalogue notes say \"{m.group().strip()}\" [{tg}]: a year span, not a month interval.")
    return True


def h_blank(D):
    if not (D.E and D.periods and has_(D.t, r"blank|empty|reported as zero|are these (reported as )?zero")):
        return False
    for lab in D.periods:
        r = D.E.by_label(lab)
        blanks = [L for L in D.E.header if L != "A" and r.vals.get(L) is None]
        zeros = [L for L in D.E.header if L != "A" and r.vals.get(L) == 0]
        if blanks:
            names = "; ".join(f"{D.E.header[L]} (cell {L}{r.row})" for L in blanks)
            tag = D.ev_cells([f"{L}{r.row}" for L in blanks], f"{lab}: cells empty (no stored value)")
            D.R.fact(f"{lab} (row {r.row}): these cells are blank, i.e. no value is stored, not zero: {names} [{tag}]. "
                     f"Blank means not reported; it must not be read or averaged as 0.")
        else:
            D.R.fact(f"{lab} (row {r.row}): no blank cells.")
        if zeros:
            D.R.fact(f"{lab}: cells storing an actual 0: " + ", ".join(f"{L}{r.row}" for L in zeros) + ".")
        desc = " and the ".join(f"{D.E.header[L].replace(' (%)', '').lower()} (cell {L}{r.row})" for L in blanks)
        if blanks and not zeros:
            D.R.answer(f"No. For {lab} the {desc} are blank: no value is stored, so they are not reported, "
                       f"not reported as zero.")
        elif blanks:
            D.R.answer(f"For {lab} the {desc} are blank (no value stored, not zero), while cells "
                       + ", ".join(f"{L}{r.row}" for L in zeros) + " store an actual 0.")
    return True


def h_kva_growth(D):
    if not (D.E and "kva" in D.metrics and has_(D.t, r"growth|unchanged|reconstruct|preceding")):
        return False
    labs = D.periods or ([D.labels[0]] if has_(D.t, r"first period") else [])
    for lab in labs:
        r = D.E.by_label(lab)
        g, cur, p = D.E.v(r, "kva_g"), pval(D, r, "kva"), D.E.prev(r)  # g as stored (an integer 0 stays 0)
        gtxt = f"{fmt(pct(g))}% (cell {D.E.cell(r, 'kva_g')} stores {g!r})" if g is not None else "blank"
        if p is None:
            tag = D.ev_cells([D.E.cell(r, "kva_g"), f"A{r.row}"], f"{lab} published kVA growth {fmt(pct(g))}%; first row")
            D.R.fact(f"{lab}: published percent growth of maximum kVA = {gtxt} [{tag}]. {lab} is the first populated "
                     f"record (row {r.row}); the workbook has no earlier period row, so there is no preceding peak value "
                     f"and this growth figure cannot be independently reconstructed from the workbook; it can only be "
                     f"reported as published.")
            if g is not None:
                D.R.answer(f"The published percent growth of maximum kVA for {lab} is {fmt(pct(g))}% (cell "
                           f"{D.E.cell(r, 'kva_g')} stores {g!r}). It cannot be independently reconstructed from this "
                           f"workbook, because {lab} is the first populated record and there is no preceding peak value "
                           f"to compare it with, so it can only be reported as published.")
            continue
        pv = pval(D, p, "kva")
        diff, rec = cur - pv, (cur - pv) / pv * 100
        tag = D.ev_cells([D.E.cell(p, "kva"), D.E.cell(r, "kva"), D.E.cell(r, "kva_g")],
                         f"max kVA {p.label} {num(pv)}, {lab} {num(cur)}; growth cell {g!r}")
        same = "exactly unchanged" if diff == 0 else ("not exactly unchanged" if g == 0 else "")
        D.R.fact(f"Maximum kVA {p.label} = {num(pv)} kVA, {lab} = {num(cur)} kVA; change = {num(diff)} kVA; recomputed "
                 f"growth = {fmt(rec, 4)}% ({fmt(rec)}% to two decimals); published growth for {lab} = {gtxt} [{tag}]."
                 + (f" Verdict: {same} - the stored 0 is inconsistent with the computed change of {num(diff)} kVA."
                    if g == 0 and diff != 0 else ""))
        if g is None:
            continue
        moved = (f"Maximum kVA went from {num(pv)} kVA in {p.label} to {num(cur)} kVA in {lab}, a change of "
                 f"{num(diff)} kVA ({fmt(rec, 4)}%)")
        if has_(D.t, r"unchanged|exactly"):
            if diff == 0:
                D.R.answer(f"Yes. {moved}, so it was exactly unchanged.")
            else:
                D.R.answer(f"No. {moved}, so it was not exactly unchanged.")
                D.R.answer(f"The published growth for {lab} is {fmt(pct(g))}% (cell {D.E.cell(r, 'kva_g')} stores "
                           f"{g!r})" + (f", which is inconsistent with the {num(diff)} kVA change between the two maximum "
                                        f"kVA cells." if g == 0 else "."))
        else:
            D.R.answer(f"{moved}; the published growth for {lab} is {fmt(pct(g))}% (cell {D.E.cell(r, 'kva_g')} "
                       f"stores {g!r}) and the recomputed growth is {fmt(rec)}%.")
    if labs:
        D.dnote("kva", "Maximum kVA is power, not energy. ")
    return bool(labs)


def two(D):
    """The two named periods in sheet order (base, later), or None."""
    if len(D.periods) < 2:
        return None
    a, b = sorted(D.periods[:2], key=D.labels.index)
    return D.E.by_label(a), D.E.by_label(b)


def h_range(D):
    p = two(D)
    if not (p and has_(D.t, r"through|combined|inclusive|cumulative|total purchases|total sales")):
        return False
    i, j = D.labels.index(p[0].label), D.labels.index(p[1].label)
    rows = D.E.rows[i:j + 1]
    F = sum(pval(D, r, "purch") for r in rows)
    S = sum(pval(D, r, "sold") for r in rows)
    pooled = (F - S) / F * 100
    losses = [pct(pval(D, r, "loss")) for r in rows]
    avg = sum(losses) / len(losses)
    span = f"{p[0].label} through {p[1].label} ({len(rows)} periods, rows {rows[0].row}-{rows[-1].row})"
    tag = D.ev_cells([f"{D.E.cols['purch']}{rows[0].row}:{D.E.cols['purch']}{rows[-1].row}",
                      f"{D.E.cols['sold']}{rows[0].row}:{D.E.cols['sold']}{rows[-1].row}"],
                     f"purchased and sold kWh, {p[0].label}-{p[1].label}")
    tag2 = D.ev_cells([f"{D.E.cols['loss']}{rows[0].row}:{D.E.cols['loss']}{rows[-1].row}"],
                      f"reported percent loss {p[0].label}-{p[1].label}")
    D.R.fact(f"{span}: total purchased = {num(F)} kWh ({fmt(F / 1e6)} GWh); total sold = {num(S)} kWh "
             f"({fmt(S / 1e6)} GWh); pooled loss = 100 x (purchased - sold) / purchased = {fmt(pooled)}% "
             f"(unrounded {pooled:.4f}%) [{tag}].")
    D.R.fact("Reported percent loss by period: " +"; ".join(f"{r.label} {fmt(x)}%" for r, x in zip(rows, losses))
             + f"; simple average of the {len(rows)} reported percentages = {fmt(avg)}% (unrounded {avg:.4f}%) [{tag2}].")
    d = pooled - avg
    D.R.fact(f"Comparison: pooled loss {fmt(pooled)}% is {fmt(abs(d))} percentage points "
             f"{'higher' if d > 0 else 'lower'} than the simple average {fmt(avg)}%. The pooled figure weights each "
             f"period by its purchases; the simple average weights every period equally.")
    D.R.answer(f"For {p[0].label} through {p[1].label} combined ({len(rows)} periods), total purchases of {fmt(F / 1e6)} "
               f"GWh minus total sales of {fmt(S / 1e6)} GWh, divided by total purchases, give a loss of {fmt(pooled)}%.")
    if fmt(abs(d)) == fmt(0):
        D.R.answer(f"That is essentially the same as the simple average of the {len(rows)} reported loss percentages, "
                   f"{fmt(avg)}% ({pooled:.4f}% versus {avg:.4f}% unrounded).")
    else:
        D.R.answer(f"That is {fmt(abs(d))} percentage points {'higher' if d > 0 else 'lower'} than the simple average "
                   f"of the {len(rows)} reported loss percentages, {fmt(avg)}% ({pooled:.4f}% versus {avg:.4f}% "
                   f"unrounded), because the pooled figure weights each period by its purchases.")
    return True


def h_pair(D):
    p = two(D)
    if not (p and has_(D.t, CHANGE)):
        return False
    a, b = p
    keys = [k for k in D.metrics if k in ("kva", "sold", "purch", "cust", "loss", "pf", "lf")] or ["sold", "purch", "cust"]
    dirs, says, ok = {}, [], True
    for k in keys:
        va, vb = pval(D, a, k), pval(D, b, k)
        name, unit, frac = METRICS[k][1], METRICS[k][2], METRICS[k][3]
        if va is None or vb is None:
            D.R.fact(f"{name}: {a.label} {D.val_str(a, k)}, {b.label} {D.val_str(b, k)}; change not computable.")
            ok = False
            continue
        cells = [D.E.cell(a, k), D.E.cell(b, k)]
        if frac:
            tag = D.ev_cells(cells, f"{name} {a.label} {fmt(pct(va))}%, {b.label} {fmt(pct(vb))}%")
            D.R.fact(f"Reported {name}: {a.label} = {fmt(pct(va))}%, {b.label} = {fmt(pct(vb))}%; change = "
                     f"{fmt(pct(vb - va))} percentage points (stored fractions {va!r} and {vb!r}) [{tag}].")
            says.append(f"The {SHORT[k]} {verb(vb - va)} from {fmt(pct(va))}% in {a.label} to {fmt(pct(vb))}% in "
                        f"{b.label}, a change of {fmt(pct(vb - va))} percentage points.")
            continue
        ch = (vb - va) / va * 100
        dirs[SHORT[k]] = verb(vb - va)
        gk = k + "_g"
        pub, pub_say = "", ""
        if gk in D.E.cols and D.E.prev(b) is a and pval(D, b, gk) is not None:
            g = pval(D, b, gk)
            cells.append(D.E.cell(b, gk))
            f_ = D.E.formulas.get(D.E.cell(b, gk))
            pub = (f"; the sheet's growth cell {D.E.cell(b, gk)} stores the fraction {g!r}"
                   + (f" (formula {f_})" if f_ else "") + f", i.e. {fmt(pct(g))}% as an ordinary percentage")
            if fmt(pct(g)) == fmt(ch) and has_(D.t, r"stored|fraction|ordinary percentage"):
                pub_say = f"; the spreadsheet stores this growth as the fraction {g!r} in cell {D.E.cell(b, gk)}"
        tag = D.ev_cells(cells, f"{name} {a.label} {num(va)}, {b.label} {num(vb)}")
        D.R.fact(f"{name.capitalize()}: {a.label} = {num(va)} {unit}, {b.label} = {num(vb)} {unit}; change = "
                 f"{num(vb - va)} {unit}; percentage change with {a.label} as base = {fmt(ch)}%{pub} [{tag}].")
        amount = f" by {fmt(abs(ch))}%" if vb != va else ""
        says.append(f"{SHORT[k][0].upper() + SHORT[k][1:]} {verb(vb - va)}{amount} from {num(va)} {unit} in {a.label} "
                    f"to {num(vb)} {unit} in {b.label} (a change of {fmt(ch)}% with {a.label} as the base){pub_say}.")
    if has_(D.t, r"same direction|direction") and len(dirs) >= 2:
        same = len(set(dirs.values())) == 1
        D.R.fact(("Same direction: " if same else "Not the same direction: ")
                 + ", ".join(f"{n} went {d}" for n, d in dirs.items()) + f" from {a.label} to {b.label}.")
        says.insert(0, (f"Yes, they moved in the same direction from {a.label} to {b.label}." if same else
                        f"No, they did not move in the same direction from {a.label} to {b.label}: "
                        + " while ".join(f"{n} {d}" for n, d in dirs.items()) + "."))
    if ok:
        for s in says:
            D.R.answer(s)
    if has_(D.t, r"stored fraction|ordinary percentage"):
        D.R.note("Growth and loss columns store fractions; the dictionary says value x 100 = percent.")
    return True


def h_loss(D):
    if not (D.E and D.periods and has_(D.t, r"\bloss|not sold|gap")):
        return False
    for lab in D.periods[:3]:
        r = D.E.by_label(lab)
        F, S, L = pval(D, r, "purch"), pval(D, r, "sold"), pval(D, r, "loss")
        rec, gap = (F - S) / F * 100, F - S
        tag = D.ev_cells([D.E.cell(r, "purch"), D.E.cell(r, "sold"), D.E.cell(r, "loss")],
                         f"{lab}: purchased, sold, published loss {fmt(pct(L)) if L is not None else 'blank'}%")
        D.R.fact(f"{lab}: energy purchased = {num(F)} kWh, energy sold = {num(S)} kWh; purchased but not sold = "
                 f"{num(gap)} kWh = {fmt(gap / 1e6)} GWh; recomputed 100 x (purchased - sold) / purchased = {fmt(rec)}% "
                 f"(unrounded {rec:.4f}%); published percent loss = "
                 + (f"{fmt(pct(L))}% (cell {D.E.cell(r, 'loss')} stores {L!r})" if L is not None else "blank")
                 + f" [{tag}].")
        if L is not None and fmt(rec) != fmt(pct(L)):
            D.R.fact(f"{lab}: the two differ ({fmt(pct(L))}% published vs {fmt(rec)}% recomputed, a gap of "
                     f"{fmt(abs(rec - pct(L)))} percentage points). Retain the published source figure "
                     f"{fmt(pct(L))}% as the reported loss and present the recomputation separately.")
        elif L is not None:
            D.R.fact(f"{lab}: published and recomputed loss agree to two decimals ({fmt(rec)}%).")
        if has_(D.t, r"not sold|gap"):
            D.R.answer(f"In {lab}, energy purchased was {num(F)} kWh and energy sold was {num(S)} kWh, so {num(gap)} kWh "
                       f"= {fmt(gap / 1e6)} GWh of purchased energy was not sold, which is {fmt(rec)}% of energy "
                       f"purchased" + (f", matching the published loss of {fmt(pct(L))}%." if L is not None
                                       and fmt(rec) == fmt(pct(L)) else "."))
        elif L is not None:
            D.R.answer(f"For {lab}, the published loss percentage is {fmt(pct(L))}% (cell {D.E.cell(r, 'loss')} "
                       f"stores {L!r}), while 100 x (purchased - sold) / purchased = 100 x ({num(F)} - {num(S)}) / "
                       f"{num(F)} gives {fmt(rec)}%.")
            D.R.answer(f"They differ by {fmt(abs(rec - pct(L)))} percentage points, so the published source figure of "
                       f"{fmt(pct(L))}% is retained as the reported loss." if fmt(rec) != fmt(pct(L))
                       else "The two agree to two decimals.")
    D.dnote("loss")
    return True


def h_extreme(D):
    m = re.search(r"\b(highest|largest|biggest|greatest|lowest|smallest)\b", D.t)
    if not (D.E and m) or has_(D.t, FBE_WORDS):
        return False
    key = next((k for k in D.metrics if k in METRICS), "sold")
    lo = m.group(1) in ("lowest", "smallest")
    rows = sorted([r for r in D.E.rows if pval(D, r, key) is not None], key=lambda r: pval(D, r, key), reverse=not lo)
    top, nxt = rows[0], rows[1]
    name, unit, frac = METRICS[key][1:]
    v = pval(D, top, key)
    shown = D.val_str(top, key)
    extra = f" = {fmt(v / 1e6)} GWh (kWh / 1,000,000)" if unit == "kWh" else ""
    tag = D.ev_cells([D.E.cell(top, key), f"A{top.row}"], f"{name} {top.label} = {num(v)} {unit}")
    D.R.fact(f"{'Lowest' if lo else 'Highest'} {name} across all {len(rows)} populated periods: {top.label} "
             f"(row {top.row}) with {shown}{extra} [{tag}]. Next: {nxt.label} with {D.val_str(nxt, key)}.")
    if key == "kva":
        D.dnote("kva", "Unit: kVA is a peak power (apparent power) value, not energy; energy sold is in kWh. ")
    if not D.R.answers:
        word = "lowest" if lo else ("largest" if key == "kva" else "highest")
        D.R.answer(f"{top.label} has the {word} recorded {SHORT[key]} in this file, "
                   + (f"{fmt(pct(v))}%." if frac else f"{num(v)} {unit}{extra.replace(' (kWh / 1,000,000)', '')}."))
        if key == "kva":
            D.R.answer("Maximum kVA is a peak (apparent) power value measured in kVA, not energy; energy sold is a "
                       "separate quantity measured in kWh.")
    return True


def h_screen(D):
    if not (D.E and has_(D.t, r"screen|qualif|keep periods|filter")):
        return False
    ops = {"strictly above": ">", "above": ">", "more than": ">", "greater than": ">", "over": ">", "exceed": ">",
           "at least": ">=", "no less than": ">=", "below": "<", "under": "<", "less than": "<", "at most": "<=",
           "no more than": "<="}
    conds = []
    for clause in re.split(r"\band\b|;|,\s", D.t):
        m = re.search(r"(" + "|".join(sorted(ops, key=len, reverse=True)) + r")\s+(-?[\d,]*\.?\d+)\s*(%|percent)?",
                      clause)
        if not m:
            continue
        key = next((k for k, p in WORDS.items() if re.search(p, clause)), "loss" if m.group(3) else None)
        if key:
            conds.append((key, ops[m.group(1)], float(m.group(2).replace(",", "")), bool(m.group(3)), m.group(0)))
    if not conds:
        return False
    test = {">": lambda a, b: a > b, ">=": lambda a, b: a >= b, "<": lambda a, b: a < b, "<=": lambda a, b: a <= b}
    keep = []
    for r in D.E.rows:
        ok = True
        for key, op, thr, is_pct, _ in conds:
            v = pval(D, r, key)
            v = None if v is None else (pct(v) if METRICS[key][3] else v)
            ok &= v is not None and test[op](v, thr)
        keep.append(r) if ok else None
    desc = " and ".join(f"{METRICS[k][1]} {op} {fmt(t_, 2 if p else 0)}{'%' if p else ''}" for k, op, t_, p, _ in conds)

    def show(r):
        return ", ".join(f"{METRICS[k][1].split(' (')[0]} " + (f"{fmt(pct(pval(D, r, k)))}%" if METRICS[k][3]
                         else f"{int(pval(D, r, k)):,}") for k, *_ in conds)
    cells = [f"{D.E.cols[k]}{D.E.rows[0].row}:{D.E.cols[k]}{D.E.rows[-1].row}" for k, *_ in conds]
    tag = D.ev_cells(cells, f"screened columns, all {len(D.E.rows)} periods")
    D.R.fact(f"Hypothetical screen ({desc}, reported values) over all {len(D.E.rows)} periods: {len(keep)} qualify: "
             + ("; ".join(f"{r.label} ({show(r)})" for r in keep) or "none") + f" [{tag}].")
    near = [r for r in D.E.rows if r not in keep and sum(
        (lambda v: v is not None and test[op](pct(v) if METRICS[k][3] else v, t_))(pval(D, r, k))
        for k, op, t_, *_ in conds) == len(conds) - 1]
    if near:
        D.R.fact("Meet all but one condition (excluded): " + "; ".join(f"{r.label} ({show(r)})" for r in near) + ".")
    thresholds = re.findall(r"(?<![\d/.,])\d[\d,]*(?:\.\d+)?(?![\d/])", D.t)
    if len(thresholds) == len(conds):  # every number in the question became a condition
        words = desc.replace(">=", "at least").replace("<=", "at most").replace(">", "above").replace("<", "below")
        if keep:
            D.R.answer(f"{len(keep)} period label{'s qualify' if len(keep) > 1 else ' qualifies'} under the hypothetical "
                       f"screen ({words}): " + "; ".join(f"{r.label} ({show(r)})" for r in keep) + ".")
        else:
            D.R.answer(f"No period qualifies under the hypothetical screen ({words}).")
        if near:
            D.R.answer("Excluded because they fail one condition: " + "; ".join(f"{r.label} ({show(r)})" for r in near)
                       + ".")
    return True


HANDLERS = [h_rule, h_revenue, h_calendar, h_records, h_blank, h_kva_growth, h_fbe, h_screen, h_power,
            h_kwh_from_kva, h_per_account, h_range]


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    D = Ctx(q, S, R)
    partial = False  # a handler fired without composing its part of the answer

    def run(h):
        nonlocal partial
        n = len(R.answers)
        hit = h(D)
        partial |= bool(hit) and len(R.answers) == n
        return hit
    fired = [run(h) for h in HANDLERS]
    ranged = fired[-1]
    paired = False if ranged or fired[6] else run(h_pair)
    if not (ranged or fired[7]) and (not paired or len(D.periods) == 1):
        run(h_loss)
    had = bool(R.answers)
    if h_extreme(D) and not had and not R.answers:
        partial = True
    if not R.facts:
        overview(D)
    if partial:
        R.answers.clear()  # incomplete draft: let the model answer from the facts


def overview(D):
    if D.E:
        rows = D.E.rows
        named = re.findall(r"(?<![\d/])(?:\d{4}|\d{2})/(?:\d{4}|\d{2})(?![\d/])", D.t)
        missing = [p for p in named if not find_periods(p, D.labels)]
        if missing:
            D.R.fact(f"Period(s) {', '.join(missing)} are not in the utility series, which covers {rows[0].label} to "
                     f"{rows[-1].label} only; the files contain no value for them.")
        for lab in D.periods[:2]:
            r = D.E.by_label(lab)
            tag = D.ev_cells([f"A{r.row}:{max(D.E.header)}{r.row}"], f"{lab} record (row {r.row})")
            D.R.fact(f"{lab} (row {r.row}): " + "; ".join(f"{METRICS[k][1]} {D.val_str(r, k)}" for k in METRICS)
                     + f" [{tag}].")
        tag = D.ev_cells(["A1:" + max(D.E.header) + "1"], "header row of the utility series")
        D.R.fact(f"Utility series (sheet {D.E.sheet}): {len(rows)} annual records {rows[0].label} to {rows[-1].label}; "
                 f"columns: {', '.join(D.E.header.values())} [{tag}]. Percent columns are stored as fractions.")
    if D.F:
        sheet, header, rows = D.F
        tag = D.R.ev(D.S.sid(FBE), f"sheet {sheet}, cells A2:B{rows[-1][1]}", f"{len(rows)} FBE records")
        D.R.fact(f"FBE workbook: '{list(header.values())[-1]}' for {len(rows)} periods {rows[0][0]} to {rows[-1][0]} "
                 f"[{tag}].")
    D.guide(r"not necessarily a supplied file")
