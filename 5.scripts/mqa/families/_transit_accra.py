"""Amegah et al. (2023), green-space survey in Accra: frequency tables, odds-ratio tables, NDVI, dates."""
from __future__ import annotations

import math
import re
from collections import Counter
from datetime import datetime

from ..core import fmt, has, norm, numbers
from ._transit_docs import squash, words

ROW = re.compile(r"^(.*?)\s+(\d+)\s+\((\d+(?:\.\d+)?)\)$")
HEAD_N = re.compile(r"^(.*?)\s*\(\s*[nN]\s*=\s*(\d+)\s*\)\.?\s*$")
NUM = r"(\d+\.\d+|-)"
CI = r"(?:\s*\((\d+\.\d+),\s*(\d+\.\d+)\))?"
OR_ROW = re.compile(rf"^(.*?)\s+{NUM}{CI}(?:\s+{NUM}{CI})?$")
BOILER = re.compile(r"^(PLOS ONE|Predictors of|https?:|\(Continued|Table \d+\. \(Continu)", re.I)


def _sym(label: str, first: bool) -> str:
    """The PDF text layer drops the ≤/≥ glyph (U+FFFD); first band of a list is '≤', later ones '≥'."""
    return label.replace("\ufffd", "≤" if first else "≥")


def blocks(d) -> list:
    """Frequency blocks of Tables 2-5: dict(table, page, heading, n, rows=[(label, count|None, pct|None)])."""
    out = []
    for k in (2, 3, 4, 5):
        lines = d.table_lines(k)
        if not lines:
            continue
        title = lines[0][1]
        tn = HEAD_N.match(title.rstrip(".").replace("(N", "(n"))
        table_n = int(tn.group(2)) if tn else None
        cur = None
        for page, ln in lines[1:]:
            ln = re.sub(r"\s*[nN] \(%\)$", "", ln.strip())
            if not ln or ln.startswith("Characteri") or BOILER.match(ln) or "doi.org" in ln.replace(" ", ""):
                continue
            m = ROW.match(ln)
            if m and cur is not None:
                cur["rows"].append((_sym(m.group(1).strip(), not cur["rows"]), int(m.group(2)), float(m.group(3))))
            elif ln == "Missing" and cur is not None:
                cur["rows"].append(("Missing", None, None))
            else:
                h = HEAD_N.match(ln)
                if cur is not None and not cur["rows"] and not h and cur["table"] == k:
                    cur["heading"] += " " + ln  # wrapped heading or title line
                    continue
                cur = {"table": k, "page": page, "heading": h.group(1).strip() if h else ln,
                       "n": int(h.group(2)) if h else table_n, "rows": []}
                out.append(cur)
    return [b for b in out if b["rows"]]


def or_rows(d) -> list:
    """Odds-ratio rows of Tables 6-8: dict(table, page, title, group, label, crude, adj, footnote)."""
    out = []
    for k in (6, 7, 8):
        lines = d.table_lines(k)
        if not lines:
            continue
        title = " ".join(ln for _, ln in lines[:2] if not re.search(r"Odds ratio", ln))
        foot = next((ln for _, ln in lines if ln.startswith("Models adjusted")), "")
        foot_i = next((i for i, (_, ln) in enumerate(lines) if ln.startswith("Models adjusted")), None)
        if foot_i is not None and foot_i + 1 < len(lines) and "doi.org" not in lines[foot_i + 1][1].replace(" ", ""):
            foot += " " + lines[foot_i + 1][1]
        group = ""
        for page, ln in lines[1:]:
            ln = ln.strip()
            if ln.startswith(("Models adjusted", "Characteri", "CI)")) or "doi.org" in ln.replace(" ", ""):
                continue
            m = OR_ROW.match(ln)
            if m and re.search(r"\d", ln):
                g = m.groups()
                trip = lambda a, b, c: None if a in (None, "-") else (float(a), b and float(b), c and float(c))
                first = not out or out[-1]["group"] != group or out[-1]["table"] != k
                out.append({"table": k, "page": page, "title": title, "group": group,
                            "label": _sym(m.group(1).strip(), first),
                            "crude": trip(*g[1:4]), "adj": trip(*g[4:7]), "footnote": foot.strip()})
            elif not re.search(r"\d\.\d", ln):
                group = ln
    return out


def handle(q, d, R) -> bool:
    text = q.question
    done = False
    for fn in (_odds, _ndvi, _dates):
        done = fn(text, d, R) or done
    return _freq(text, d, R, strict=done) or done


# ---------------------------------------------------------------------------------------------------
def _ci_txt(t):
    if not t:
        return "reference/not estimated"
    v, lo, hi = t
    if lo is None:
        return f"{v:.2f} (reference)"
    return f"{v:.2f} (95% CI {lo:.2f}–{hi:.2f}; {'includes 1, not statistically significant' if lo <= 1 <= hi else 'excludes 1'})"


def _odds(text, d, R) -> bool:
    if not has(text, r"odds|adjusted|probability|times (higher|lower|more)|interval|after adjustment"):
        return False
    rows = or_rows(d)
    qn = {round(x, 2) for x in numbers(text)}
    hits = [r for r in rows if any(t and round(t[0], 2) in qn for t in (r["crude"], r["adj"]))]
    if not hits:
        tables = (7, 8) if has(text, r"home|develop|greening") else (6,) if has(text, r"\buse|using|users?\b") else (6, 7, 8)
        qw = set(words(text))
        scored = []
        for r in rows:
            if r["table"] in tables and r["crude"] and r["crude"][1] is not None:
                lw = set(words(r["label"] + " " + r["group"]))
                sc = len(qw & lw) + sum(1 for w in qw if len(w) > 4 and squash(w) in squash(r["label"]))
                if sc:
                    scored.append((sc, r["table"], r))
        top = max((s for s, _, _ in scored), default=0)
        hits = [r for s, _, r in scored if s == top][:3]
    for r in hits:
        tag = R.ev(d.sid_pdf, f"page {r['page']}, Table {r['table']}, row {r['group']}: {r['label']}",
                   f"{r['label']}: crude OR {r['crude'][0] if r['crude'] else '-'}, adjusted OR "
                   f"{r['adj'][0] if r['adj'] else '-'}")
        R.fact(f"Table {r['table']} ({r['title'][:110]}), {r['group']} - {r['label']}: crude odds ratio "
               f"{_ci_txt(r['crude'])}; adjusted odds ratio {_ci_txt(r['adj'])} [{tag}].")
        if r["footnote"]:
            R.note(f"Table {r['table']} footnote: \"{r['footnote']}\" [{tag}]")
        ref = next((x["label"] for x in or_rows(d) if x["table"] == r["table"] and x["group"] == r["group"]
                    and x["crude"] and x["crude"][1] is None), None)
        if ref:
            R.note(f"Reference category for {r['group']} in Table {r['table']}: {ref} (OR 1.00).")
        hit = d.find(rf"OR = {r['adj'][0]:.2f}" if r["adj"] else r"$^")
        if hit:
            R.fact(f"Text: \"{hit[0]}\" [{d.cite(R, hit, 'text reports the odds ratio')}]")
    if len(hits) == 1:
        _ans_odds(text, hits[0], qn, d, R)
    if has(text, r"probabilit|likel|times higher|times more"):
        hit = d.find(r"Odds ratios and their corresponding 95% confidence intervals were estimated")
        if hit:
            R.note(f"Method: \"{hit[0]}\" [{d.cite(R, hit, 'odds ratios from logistic regression')}] An odds ratio "
                   f"compares odds, not probabilities, so it is not 'N times higher probability'.")
    return bool(hits)


def _ci(t) -> str:
    return f"{t[0]:.2f} (95% CI {t[1]:.2f}–{t[2]:.2f})"


def _ans_odds(text, r, qn, d, R):
    c, a = r["crude"], r["adj"]
    if not (c and a and c[1] is not None and a[1] is not None):
        return
    mo = re.search(r"Association of (.+?)(?:,| and | with )", r["title"])
    ma = re.search(r"adjusted for (.*?)\.?$", r["footnote"])
    ref = next((x["label"] for x in or_rows(d) if x["table"] == r["table"] and x["group"] == r["group"]
                and x["crude"] and x["crude"][1] is None), None)
    if not (mo and ma and ref):
        return
    outcome, adj = mo.group(1), ma.group(1)
    nt = re.search(r"\(n = (\d+)\)", r["title"])
    if has(text, r"probabilit|times higher|times more") and (round(a[0], 2) in qn or round(c[0], 2) in qn):
        which, v = ("adjusted", a) if round(a[0], 2) in qn else ("crude", c)
        R.answer(f"No. {v[0]:.2f} is the {which} odds ratio (95% CI {v[1]:.2f}–{v[2]:.2f}) for {r['label']} versus "
                 f"{ref} household heads in Table {r['table']} ({outcome}); it compares odds, not probabilities.")
        R.answer(f"The crude odds ratio was {_ci(c)} and the adjusted odds ratio was {_ci(a)}; the adjusted model "
                 f"controls for {adj}" + (f", among the {nt.group(1)} household heads in that analysis" if nt else "")
                 + ".")
    elif has(text, r"adjust"):
        lower = c[2] < 1
        still = (a[2] < 1) if lower else (a[1] > 1)
        cdesc = "clearly below 1" if c[2] < 1 else "clearly above 1" if c[1] > 1 else "with an interval that includes 1"
        adesc = ("still excludes 1" if still else "includes 1, so the association is no longer statistically clear "
                 "after adjustment")
        R.answer(f"{'Yes' if still else 'No'}. For {r['label']} ({r['group']}, Table {r['table']}, {outcome}, "
                 f"reference {ref}), the crude odds ratio is {_ci(c)}, {cdesc}, while the adjusted odds ratio is "
                 f"{_ci(a)}, whose interval {adesc}.")
        R.answer(f"The adjusted model controls for {adj}.")


def _ndvi(text, d, R) -> bool:
    if not has(text, r"band \d|ndvi (value|does|give|formula)|formula|calculat|comput"):
        return False
    hit = d.find(r"NIR range is band \d")
    assign = {}
    if hit:
        for sat, nir, red in re.findall(r"Landsat (\d), the NIR range is band (\d) and red range is band (\d)", hit[0]):
            assign[sat] = (int(nir), int(red))
        R.fact(f"Band assignment in the paper: \"{hit[0]}\" [{d.cite(R, hit, 'L7 NIR=b4 red=b3; L8 NIR=b5 red=b4')}]")
    fh = d.find(r"NDVI is the difference expressed")
    t = norm(text)
    vals = {int(b): float(v) for b, v in re.findall(r"band (\d) (?:is|=|of) (-?\d*\.\d+)", t)}
    sat = (re.findall(r"landsat (\d)", t) or [None])[0]
    if sat in assign and vals:
        nir_b, red_b = assign[sat]
        if nir_b in vals and red_b in vals:
            nir, red = vals[nir_b], vals[red_b]
            R.fact(f"Landsat {sat}: NDVI = (NIR − Red) / (NIR + Red) = (band {nir_b} − band {red_b}) / (band {nir_b} + "
                   f"band {red_b}) = ({nir} − {red}) / ({nir} + {red}) = {fmt(nir - red, 2)} / {fmt(nir + red, 2)} = "
                   f"{fmt((nir - red) / (nir + red), 3)}"
                   + (f" [{d.cite(R, fh, 'NDVI = (NIR - Red)/(NIR + Red), range -1 to 1')}]" if fh else ""))
            R.answer(f"The paper's Landsat {sat} method gives NDVI = (band {nir_b} − band {red_b}) / (band {nir_b} + "
                     f"band {red_b}) = ({nir:g} − {red:g}) / ({nir:g} + {red:g}) = {fmt((nir - red) / (nir + red), 3)}.")
            for other, (n2, r2) in assign.items():
                if other != sat and f"landsat {other}" in t:
                    R.answer(f"No, you would not reuse those band numbers for its Landsat {other} image: there the "
                             f"paper uses band {n2} as near-infrared and band {r2} as red.")
        for other, (n2, r2) in assign.items():
            if other != sat:
                R.fact(f"Landsat {other} uses different bands: NIR = band {n2}, red = band {r2}, so its NDVI is "
                       f"(band {n2} − band {r2}) / (band {n2} + band {r2}); the Landsat {sat} band numbers "
                       f"({nir_b} and {red_b}) do not carry over.")
    return True


def _dates(text, d, R) -> bool:
    if not has(text, r"date|when|interview|fieldwork|period|collected|\b20\d\d observation"):
        return False
    d.quote(R, r"Data collection took place", "household data collected January 2022")
    hit = d.find(r"satellite images used were captured on the following dates")
    dates = []
    if hit:
        dates = re.findall(r"(\d{4}/\d{2}/\d{2}) from (Landsat \d)", hit[0])
        R.fact(f"NDVI images: \"{hit[0]}\" [{d.cite(R, hit, 'NDVI images 2000/02/12, 2015/01/01, 2020/08/13')}]")
        if dates:
            last = max(dates)
            R.fact(f"Latest NDVI image: {last[0]} ({last[1]}).")
    pub = d.published()
    if pub:
        R.fact(f"The article was published on {pub} [{R.ev(d.sid_pdf, 'page 1, citation box', f'Published {pub}')}]; "
               f"publication year is not the observation date.")
    dc = d.find(r"Data collection took place")
    md = re.search(r"took place in (.+?)\.?$", dc[0]) if dc else None
    parts = []
    if md and has(text, r"interview|household|survey|data collection"):
        parts.append(f"{md.group(1).replace(',', '')} for the household interviews")
    if hit and dates and has(text, r"ndvi|image|satellite"):
        dt = datetime.strptime(max(dates)[0], "%Y/%m/%d")
        parts.append(f"{dt.day} {dt:%B %Y} ({max(dates)[1]}) for the latest NDVI image")
    if parts:
        R.answer(f"Use {' and '.join(parts)}.")
        qy, py = re.search(r"\b(20\d\d)\b", text), re.search(r"(20\d\d)", pub or "")
        if qy and py and qy.group(1) == py.group(1):
            R.answer(f"{py.group(1)} is only the article's publication year (published {pub}), not an observation date.")
    return True


def _parent(b, allb):
    """The row whose count defines this block's n (e.g. n=600 = 'Yes' in the availability block of n=1914)."""
    for p in allb:
        if p is not b and p["table"] <= b["table"] and p["n"] and b["n"] and p["n"] > b["n"]:
            for lab, c, pct in p["rows"]:
                if c == b["n"] and (p["table"], p["page"]) <= (b["table"], b["page"]):
                    return p, lab
    return None, None


def _freq(text, d, R, strict=False) -> bool:
    """Best-matching frequency block(s); with strict=True only a block matched by a quoted label or a percentage."""
    allb = blocks(d)
    _band_bounds.last = None
    if not allb:
        return False
    fold = lambda ws: {"house" if w == "home" else w for w in ws}
    t, qw = norm(text), fold(words(text))
    recon = has(text, r"reconcil|add up|total across|sum|unaccounted|gap")
    quoted = [squash(x) for x in re.findall(r"[“\"]([^”\"]+)[”\"]", text)]
    pcts = {round(x, 1) for x in numbers(re.sub(r"(\d)%", r"\1 %", t)) if f"{x:g}%" in t.replace(" %", "%")
            or f"{x}%" in t}

    bw = [(fold(words(b["heading"])), fold(w for lab, _, _ in b["rows"] for w in words(lab))) for b in allb]
    df = Counter(w for hw, lw in bw for w in hw | lw)
    idf = {w: math.log(1 + len(allb) / df[w]) for w in df}

    def score(b):
        hw, lw = bw[allb.index(b)]
        s = 2 * sum(idf[w] for w in qw & hw) + sum(idf[w] for w in (qw & lw) - hw)
        s += 5 * sum(1 for qq in quoted for lab, _, _ in b["rows"] if qq and qq in squash(lab))
        s += 4 * sum(1 for lab, c, p in b["rows"] if p is not None and round(p, 1) in pcts)
        if recon and b["n"] and sum(c for _, c, _ in b["rows"] if c is not None) != b["n"]:
            s += 4
        return s
    ranked = sorted(allb, key=score, reverse=True)
    best = score(ranked[0])
    if best < 4:
        return False
    strong = lambda b: any(p is not None and round(p, 1) in pcts for _, _, p in b["rows"]) or any(
        qq and qq in squash(lab) for qq in quoted for lab, _, _ in b["rows"])
    top = [ranked[0]] + [b for b in ranked[1:2] if score(b) >= 0.95 * best or strong(b)]
    if strict:
        top = [b for b in top if strong(b)]
    for pb in [b for b in allb if b not in top and any(p is not None and round(p, 1) in pcts for _, _, p in b["rows"])]:
        top.append(pb)
    for b in top:
        _show_block(b, allb, text, d, R, len(top) > 1)
    if not strict:
        _compose(top, allb, text, pcts, R, d)
    for p in sorted(pcts):
        hit = d.find(rf"(?<![\d.]){p:g}%", "Results") or d.find(rf"(?<![\d.]){round(p):d}%", "Results")
        if hit:
            R.fact(f"Results text for {p:g}%: \"{hit[0]}\" [{d.cite(R, hit, f'text describing {p:g}%')}]")
    return True


def _show_block(b, allb, text, d, R, several=False):
    rows = [r for r in b["rows"] if r[1] is not None]
    quoted_q = [squash(x) for x in re.findall(r"[“\"]([^”\"]+)[”\"]", text)]
    key = [(l, c) for l, c, _ in rows if any(qq and qq in squash(l) for qq in quoted_q)]  # rows the question names
    tag = R.ev(d.sid_pdf, f"page {b['page']}, Table {b['table']}, block '{b['heading']}'",
               f"{b['heading']} (n = {b['n']}): " + ", ".join(f"{l} {c}" for l, c in (key or [(l, c) for l, c, _ in rows]))[:60])
    R.fact(f"Table {b['table']}, '{b['heading']}' (n = {b['n']}): " + "; ".join(
        f"{l} {c} ({p}%)" if c is not None else f"{l} (no count printed)" for l, c, p in b["rows"]) + f" [{tag}]")
    tot = sum(c for _, c, _ in rows)
    if b["n"] and tot != b["n"]:
        line = (f"Check: the rows sum to {tot}, not the stated n = {b['n']} (gap {b['n'] - tot}"
                f"{', ' + str(b['n'] - tot) + ' response(s) unaccounted for' if tot < b['n'] else ''}).")
        fits = [x for x in (b["n"], tot) if all(round(c / x * 100, 1) == p for _, c, p in rows)]
        if fits:
            line += f" The printed percentages are consistent with denominator {fits[0]}"
            line += f" ({rows[0][1]} / {fits[0]} = {fmt(rows[0][1] / fits[0] * 100, 2)}%" + (
                f", whereas {rows[0][1]} / {b['n']} = {fmt(rows[0][1] / b['n'] * 100, 2)}%)." if fits[0] != b["n"] else ").")
        R.fact(line)
    par, lab = _parent(b, allb)
    if par and (several or has(text, r"whole|entire|headline|overall|all (households|respondents)|full sample|"
                                        r"why is that not")):
        R.fact(f"Denominator: n = {b['n']} are the '{lab}' answers to '{par['heading']}' (Table {par['table']}, "
               f"n = {par['n']}); relative to all {par['n']}: " + "; ".join(
                   f"{l} {c} / {par['n']} = {fmt(c / par['n'] * 100, 2)}%" for l, c, _ in rows[:2]) + ".")
    t = norm(text)
    if re.search(r"week", t) and re.search(r"frequen|often|went|visit|week", " ".join([t, b["heading"].lower()])) \
            and any("week" in squash(l) for l, _, _ in rows):
        sel = [(l, c) for l, c, _ in rows if re.search(r"week|daily", squash(l))]
        n = sum(c for _, c in sel)
        R.fact(f"At least once a week = " + " + ".join(f"{l} {c}" for l, c in sel) + f" = {n} of {b['n']} = "
               f"{fmt(n / b['n'] * 100, 2)}% (monthly and occasional rows excluded).")
    m = re.search(r"(?:less than|under|below|within)\s+(\d+)\s*(?:m\b|metres|meters)", t)
    if m and any(re.search(r"\d+m$|\d+ ?m\b", l) for l, _, _ in rows):
        _band_bounds(int(m.group(1)), rows, b, R)
    cap = re.search(r"(\d+)[- ]person", t)
    quoted = [squash(x) for x in re.findall(r"[“\"]([^”\"]+)[”\"]", text)]
    for l, c, p in rows:
        if any(qq and qq in squash(l) for qq in quoted):
            R.fact(f"'{l}': {c} of {b['n']} = {fmt(c / b['n'] * 100, 2)}% (printed {p}%)"
                   + (f"; a {cap.group(1)}-person pilot {'can' if c <= int(cap.group(1)) else 'cannot'} hold all {c} "
                      f"({int(cap.group(1)) - c} places to spare)" if cap else "") + ".")


def _band_bounds(thr, rows, b, R):
    lo_sum, part, full = 0, [], []
    for l, c, _ in rows:
        nums = [int(x) for x in re.findall(r"\d+", l)]
        if re.match(r"^<", l.strip()) and nums:
            lo, hi = 0, nums[0] - 1
        elif len(nums) >= 2:
            lo, hi = nums[0], nums[1]
        elif nums:
            lo, hi = nums[0], 10 ** 9  # open-ended top band ('≥400m', printed with an unreadable symbol)
        else:
            continue
        if hi < thr:
            lo_sum += c
            full.append((l, c))
        elif lo < thr:
            part.append((l, c))
    hi_sum = lo_sum + sum(c for _, c in part)
    _band_bounds.last = (lo_sum, hi_sum, full, part)
    R.fact(f"Under {thr} m from the published bands: bands entirely below {thr} m give {lo_sum} (minimum); "
           + (f"the band(s) {', '.join(l for l, _ in part)} straddle {thr} m, so the count could be up to {hi_sum} "
              f"(maximum). No exact count is possible from the bands." if part else "this count is exact."))


def _lab(label: str) -> str:
    return re.sub(r"\s+", "", label) if "/" in label else re.sub(r"\s*–\s*", "–", label)


def _who(b, allb, R=None, d=None) -> str:
    par, plab = _parent(b, allb)
    if par:
        if R is not None and d is not None:  # evidence for the denominator block, with its count
            cnt = next((c for lab, c, _ in par["rows"] if lab == plab), None)
            R.ev(d.sid_pdf, f"page {par['page']}, Table {par['table']}, block '{par['heading']}'",
                 f"{par['heading']} (n = {par['n']}): {plab} {cnt}")
        return f"the {b['n']:,} respondents who answered '{plab}' to '{par['heading']}'"
    return f"all {b['n']:,} respondents"


def _compose(top, allb, text, pcts, R, d=None):
    """Final-answer sentences for the frequency-table question types (only when the computation is complete)."""
    t = norm(text)
    b = top[0]
    rows = [r for r in b["rows"] if r[1] is not None]
    if not rows or not b["n"]:
        return
    n, tot = b["n"], sum(c for _, c, _ in rows)
    head = f"Table {b['table']}, '{b['heading']}'"
    pb = [x for x in top if any(p is not None and round(p, 1) in pcts for _, _, p in x["rows"])]
    if len(pb) >= 2 and has(text, r"same"):
        descs = []
        for x in pb[:2]:
            l, c, p = next(r for r in x["rows"] if r[2] is not None and round(r[2], 1) in pcts)
            descs.append(f"{p:g}% is the '{l}' share in Table {x['table']} ('{x['heading']}'), {c:,} of {_who(x, allb, R, d)}")
        same = pb[0]["heading"] == pb[1]["heading"] and pb[0]["n"] == pb[1]["n"]
        R.answer(f"{'Yes' if same else 'No'}. {descs[0]}, whereas {descs[1]}.")
        if not same:
            R.answer("They answer different survey questions over different denominators, so they are not two estimates "
                     "of the same rate.")
        return
    if tot < n and (pcts or has(text, r"reconcil|add up|total across|unaccounted|gap")):
        gap = n - tot
        blank = [l for l, c, _ in b["rows"] if c is None]
        par, plab = _parent(b, allb)
        lead = head
        if par:  # the block's n is itself a count in an earlier block (e.g. the 'Yes' households); cite that block too
            _who(b, allb, R, d)
            lead = (f"{n:,} households answered '{plab}' to '{par['heading']}' (Table {par['table']}, n = {par['n']:,}), "
                    f"but {head}")
            R.answer(f"{lead} has {len(rows)} rows (" + ", ".join(f"{_lab(l)} {c:,}" for l, c, _ in rows)
                     + f") that sum to {tot:,}, so {gap:,} {'response is' if gap == 1 else 'responses are'} unaccounted for"
                     + (f" (the {blank[0]} row has no count)" if blank else "") + ".")
        else:
            R.answer(f"{head} gives n = {n:,}, but its {len(rows)} rows (" + ", ".join(f"{_lab(l)} {c:,}" for l, c, _ in rows)
                     + f") sum to {tot:,}, so {gap:,} {'response is' if gap == 1 else 'responses are'} unaccounted for"
                     + (f" (the {blank[0]} row has no count)" if blank else "") + ".")
        fits = [x for x in (n, tot) if all(round(c / x * 100, 1) == p for _, c, p in rows)]
        l0, c0, _ = rows[0]
        if fits and fits[0] != n:
            R.answer(f"The printed percentages are consistent with a denominator of {tot:,} ({_lab(l0)} {c0:,} / {tot:,} "
                     f"= {fmt(c0 / tot * 100, 2)}%), not {n:,} ({c0:,} / {n:,} = {fmt(c0 / n * 100, 2)}%).")
        if has(text, r"reconcil|flag|invent"):
            R.answer("The paper does not explain the gap, so it should be reported as unexplained rather than assigned to "
                     "another category.")
        return
    m = re.search(r"(?:less than|under|below|within)\s+(\d+)\s*(?:m\b|metres|meters)", t)
    if m and getattr(_band_bounds, "last", None):
        lo_sum, hi_sum, full, part = _band_bounds.last
        thr = int(m.group(1))
        below = ", ".join(f"{_lab(l)} {c}" for l, c in full)
        if part:
            R.answer(f"No exact count is possible from the published distance bands ({head}, n = {n}).")
            R.answer(f"The bands entirely below {thr} m ({below}) give a minimum of {lo_sum}, and the "
                     f"{_join(_lab(l) for l, _ in part)} band ({sum(c for _, c in part)} respondents) straddles {thr} m, "
                     f"so the maximum is {hi_sum}.")
        else:
            R.answer(f"Yes: the bands below {thr} m ({below}) give exactly {lo_sum} of {n} ({head}).")
        return
    if re.search(r"week", t) and any("week" in squash(l) for l, _, _ in rows):
        sel = [(l, c) for l, c, _ in rows if re.search(r"week|daily", squash(l))]
        k = sum(c for _, c in sel)
        R.answer(f"{k} of the {n} respondents in {head} ({fmt(k / n * 100, 2)}%) went at least once a week: "
                 + _join(f"{c} {_lab(l)}" for l, c in sel) + ", excluding monthly and occasional visitors.")
        return
    quoted = [squash(x) for x in re.findall(r"[“\"]([^”\"]+)[”\"]", text)]
    qrow = next(((l, c, p) for l, c, p in rows if any(qq and qq in squash(l) for qq in quoted)), None)
    if qrow:
        l, c, p = qrow
        R.answer(f"{c:,} respondents selected '{l}' ({head}).")
        cap = re.search(r"(\d+)[- ]person", t)
        if cap:
            k = int(cap.group(1))
            R.answer(f"Yes, all {c} would fit in a {k}-person pilot, with {k - c} places to spare." if c <= k else
                     f"No, {c} would not fit in a {k}-person pilot; they exceed it by {c - k}.")
        if has(text, r"share|percent|proportion"):
            R.answer(f"They represent {fmt(c / n * 100, 2)}% of {_who(b, allb, R, d)}.")
        return
    par, plab = _parent(b, allb)
    if par and has(text, r"whole|entire|headline|overall|all (households|respondents)|full sample"):
        l, c, p = next((r for r in rows if round(r[2], 1) in pcts), rows[0])
        R.answer(f"{fmt(c / par['n'] * 100, 2)}% of the whole sample ({c:,} of {par['n']:,} respondents) answered '{l}' to "
                 f"'{b['heading']}'.")
        R.answer(f"The {p:g}% in Table {b['table']} uses a smaller denominator: {c:,} of {_who(b, allb, R, d)}.")
        return
    labs = {squash(l): (c, p) for l, c, p in rows}
    if has(text, r"how many") and set(labs) == {"yes", "no"}:
        (yc, yp), (nc, np_) = labs["yes"], labs["no"]
        R.answer(f"{yc} of the {n} respondents said yes ({yp:g}%) and {nc} said no ({np_:g}%) ({head}).")


def _join(xs) -> str:
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
