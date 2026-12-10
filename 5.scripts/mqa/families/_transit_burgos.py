"""Elorduy et al. (2025), accessibility of 431 Burgos bus stops: Table 3 checklist, quoted results, checks."""
from __future__ import annotations

import re

from ..core import fmt, has, norm

PREFIX = {"CA": "critical, access to stop", "CS": "critical, stop itself",
          "NCA": "non-critical, access to stop", "NCS": "non-critical, stop itself"}

# topic trigger -> sentence patterns to quote (wording-based routing; every quoted value is read at run time)
TOPICS = [
    (r"fully accessible|all critical|critical[- ]access|meet all|\d+(\.\d+)?% of .*stops",
     [r"meet all critical requirements for access", r"none of the \d+ bus stops met all", r"not fully met at any bus stop"]),
    (r"flow|identification|full checklist|unidentified|without any",
     [r"lacked any form of identification", r"not entirely excluded", r"remaining \d+ stops, all requirements"]),
    (r"shelter.*(legislat|absence|presence|break)|(absence|presence) of (a )?shelter", [r"bus shelter \(CS2\)", r"If a stop has a bus shelter", r"% of the stops had a bus shelter"]),
    (r"20\d\d survey|period|fieldwork|carried out|when\b|date",
     [r"Conducted between", r"focus group discussions conducted in", r"primary limitation of this study"]),
    (r"seat height|seat", [r"seat height requirement \(NCS7\)"]),
    (r"tree|manhole|grating|grille", [r"manhole covers, grilles, and gratings that are flush", r"percentage of tree surrounds"]),
    (r"glass|stripe|marking|transparent|horizontal",
     [r"transparent enclosure signage", r"five horizontal bands", r"required standard of two horizontal lines"]),
    (r"braille|audio|optional|unimportant",
     [r"Critical requirements must always be met", r"Non-critical requirements, while important",
      r"guided by the question", r"deemed essential for people with other disabilities", r"these requirements were retained",
      r"significantly impact the experience of individuals with visual", r"in Braille \(NCS4"]),
    (r"display|audible|announcement|information panel", [r"bus information displays \(NCS8\)", r"audible announcement"]),
    (r"how many .*requirement|requirements .*(critical|split)|critical and non-critical",
     [r"total of \d+ critical requirements", r"assigned a unique identifier"]),
]
MEASURES = [  # question wording near a measurement -> checklist id
    (r"pavement|sidewalk", r"width|wide", "CA.4"), (r"crossing|kerb|curb|ford", r"", "CA.5"),
    (r"shelter entrance|entrance|step access", r"", "CS.3"), (r"clear width", r"", "CS.4"),
    (r"headroom|clearance height", r"", "CS.6"), (r"tactile|strip", r"", "NCS.1"),
]


def requirements(d) -> dict:
    """{id: (text, group, page)} from Table 3 'Requirements analysed'."""
    out, cur, group = {}, None, []
    for page, ln in d.table_lines(3)[1:]:
        ln = ln.strip()
        if "doi.org" in ln.replace(" ", "") or ln.startswith(("Type Id", "Type")):
            continue
        m = re.match(r"^((?:N?C)[AS])\.(\d+)\s+(.*)$", ln)
        if m:
            cur = f"{m.group(1)}.{m.group(2)}"
            out[cur] = [m.group(3), PREFIX.get(m.group(1), ""), page]
        elif re.match(r"^(Critical|Noncritical|Non-critical|Access to stop|access to stop|Stop|stop)$", ln):
            cur = None
        elif cur:
            out[cur][0] += " " + ln
    return {k: tuple(v) for k, v in out.items()}


def handle(q, d, R) -> bool:
    text = q.question
    reqs = requirements(d)
    done = False
    for trig, pats in TOPICS:
        if has(text, trig):
            for p in pats:
                hit = d.find(p)
                if hit and not any(hit[0] in f for f in R.facts):
                    R.fact(f"\"{hit[0]}\" (p. {hit[3]}, {hit[1]}) [{d.cite(R, hit, _claim(hit[0]))}]")
                    done = True
    for fn in (_counts, _measures, _pct_pair, _flow, _seat, _complements):
        done = fn(text, d, R, reqs) or done
    found = re.findall(r"\b(N?C[AS])\.?(\d+)", text + " " + " ".join(
        f for f in R.facts if not f.startswith("Table 3 counts")))
    _show_reqs(R, d, reqs, list(dict.fromkeys(f"{a}.{b}" for a, b in found))[:3])
    if has(text, r"20\d\d|date|period|when") and d.published():
        R.fact(f"The article was published on {d.published()} "
               f"[{R.ev(d.sid_pdf, 'page 1, citation box', f'Published {d.published()}')}]; that is the publication "
               f"date, not the fieldwork date.")
    if not R.answers:
        _compose(text, d, R, reqs)
    return done


def _claim(s: str) -> str:
    return s[:85] + ("…" if len(s) > 85 else "")


def _show_reqs(R, d, reqs, ids):
    for i in ids:
        if i in reqs:
            txt, grp, page = reqs[i]
            tag = R.ev(d.sid_pdf, f"page {page}, Table 3, requirement {i}", f"{i} ({grp}): {txt[:55]}")
            R.fact(f"Table 3 requirement {i} ({grp}): \"{txt}\" [{tag}]")


def _counts(text, d, R, reqs) -> bool:
    if not has(text, r"how many (checklist )?(requirements|criteria|items)|requirements are critical|split between"):
        return False
    by = {}
    for i in reqs:
        by.setdefault(i.split(".")[0], []).append(i)
    if not by:
        return False
    page = next(iter(reqs.values()))[2]
    tag = R.ev(d.sid_pdf, f"page {page}, Table 3 (Requirements analysed)",
               "ids listed: " + ", ".join(f"{k} {len(by.get(k, []))}" for k in PREFIX))
    crit = len(by.get("CA", [])) + len(by.get("CS", []))
    non = len(by.get("NCA", [])) + len(by.get("NCS", []))
    R.fact(f"Table 3 counts: critical = {crit} (CA access to stop {len(by.get('CA', []))}: {', '.join(by.get('CA', []))}; "
           f"CS stop itself {len(by.get('CS', []))}: {', '.join(by.get('CS', []))}); non-critical = {non} (NCA access "
           f"to stop {len(by.get('NCA', []))}: {', '.join(by.get('NCA', []))}; NCS stop itself "
           f"{len(by.get('NCS', []))}: {', '.join(by.get('NCS', []))}); total {crit + non} [{tag}].")
    if crit and non:
        k = {x: len(by.get(x, [])) for x in PREFIX}
        R.answer(f"The checklist has {crit} critical and {non} non-critical requirements ({crit + non} in all).")
        R.answer(f"The critical ones split into {k['CA']} for access to the stop (CA) and {k['CS']} for the stop itself "
                 f"(CS); the non-critical ones split into {k['NCA']} for access to the stop (NCA) and {k['NCS']} for the "
                 f"stop itself (NCS).")
    return True


def _threshold(i, reqs, d):
    """(value in metres, 'min'|'max', source text) for a checklist id, from Table 3 or a results sentence."""
    srcs = [reqs[i][0]] if i in reqs else []
    srcs += [s for s, _, _ in d.sents if re.search(rf"\({re.escape(i.replace('.', ''))}\)", s)]
    for s in srcs:
        m = re.search(r"(\d+(?:[.,]\d+)?)\s*(m|metres|meters|cm)\b", s)
        if m:
            v = float(m.group(1).replace(",", ".")) / (100 if m.group(2) == "cm" else 1)
            kind = "max" if re.search(r"less than|distance|within|up to|maximum", s, re.I) else "min"
            return v, kind, s
    return None


def _measures(text, d, R, reqs) -> bool:
    t = norm(text)
    found, meta = [], []
    for m in re.finditer(r"(\d+(?:\.\d+)?)\s*(m|cm|metres|meters)\b", t):
        before = t[max(0, m.start() - 60):m.start()]
        after = t[m.end():m.end() + 25]
        win = before.split(",")[-1] + " " + after.split(",")[0]
        for kw, kw2, rid in MEASURES:
            if re.search(kw, win) and (not kw2 or re.search(kw2, win)):
                label = re.sub(r"^.*?\b(the|a|an|is)\b\s+", "", before.split(",")[-1]).strip()
                found.append((float(m.group(1)) / (100 if m.group(2) == "cm" else 1), rid,
                              f"{label} {m.group()} {after.split(',')[0].split('.')[0].strip()}".strip()))
                meta.append((m.group(), re.search(kw, win).group(), win))
                break
    if not found:
        return False
    parts, verdicts = [], []
    for (v, rid, win), (raw, kwm, w) in zip(found, meta):
        thr = _threshold(rid, reqs, d)
        if not thr:
            parts = None
            continue
        tv, kind, src = thr
        ok = v >= tv if kind == "min" else v < tv
        rule = f"at least {fmt(tv, 2)} m" if kind == "min" else f"less than {fmt(tv, 0)} m"
        hit = d.find(re.escape(src[:40])) if src not in (reqs.get(rid) or ("",))[0] else None
        tag = d.cite(R, hit, f"{rid}: {rule}") if hit else R.ev(
            d.sid_pdf, f"page {reqs[rid][2]}, Table 3, requirement {rid}", f"{rid}: {rule}")
        R.fact(f"Hypothetical '{win}': {fmt(v, 2)} m vs {rid} ({rule}): {'PASS' if ok else 'FAIL'} [{tag}].")
        if parts is not None:
            kind_word = "distance" if kind == "max" else "height" if re.search(r"height|headroom", w) else "width"
            parts.append(f"the {kwm} {kind_word} of {raw} {'passes' if ok else 'fails'} {rid} ({rule})")
            verdicts.append((rid, ok))
    if any(rid == "CA.4" for _, rid, _ in found) and "CA.3" in reqs:
        hit = d.find(r"sidewalk slope \(CA3\)")
        if hit:
            R.note(f"Table 3 labels CA.3 '{reqs['CA.3'][0]}', but the results describe CA3 as the sidewalk slope "
                   f"(\"{hit[0][:90]}…\" [{d.cite(R, hit, 'CA3 = sidewalk slope')}]); the pavement-width criterion is CA4.")
    if parts:
        txt = "; ".join(parts) + "."
        R.answer(txt[0].upper() + txt[1:])
        ok_ids = [r for r, ok in verdicts if ok]
        bad_ids = [r for r, ok in verdicts if not ok]
        if ok_ids and bad_ids:
            R.answer(f"So {_join(ok_ids)} {'is' if len(ok_ids) == 1 else 'are'} met and {_join(bad_ids)} "
                     f"{'is' if len(bad_ids) == 1 else 'are'} not.")
    return True


def _totals(d):
    a = d.find(r"total of \d+ bus stops in Burgos were assessed")
    b = d.find(r"remaining \d+ stops")
    if not (a and b):
        return None
    return (int(re.search(r"total of (\d+)", a[0]).group(1)), a), (int(re.search(r"remaining (\d+)", b[0]).group(1)), b)


def _pct_pair(text, d, R, reqs) -> bool:
    ps = [float(x) for x in re.findall(r"(\d+\.\d+)\s*%", norm(text))]
    if len(ps) < 2 or not has(text, r"count|whole|denominator|number"):
        return False
    tt = _totals(d)
    if not tt:
        return False
    (n1, h1), (n2, h2) = tt
    lo, hi = sorted(ps[:2])
    ks = [k for k in range(0, n2 + 1) if fmt(k / n1 * 100, 2) == fmt(lo, 2) and fmt(k / n2 * 100, 2) == fmt(hi, 2)]
    for pat, val, claim in ((r"meet all critical requirements for access", lo,
                             f"{fmt(lo, 2)}% of {n1} stops meet all critical access requirements (CA)"),
                            (r"increases to [\d.]+%", hi,
                             f"{fmt(hi, 2)}% when the {n1 - n2} unidentified stops are excluded ({n2} stops)")):
        hp = d.find(pat)  # the printed percentage sentences, so each figure has evidence that states its value
        if hp and f"{val:g}" in hp[0]:
            d.cite(R, hp, claim, merge=True)
    R.fact(f"Denominators: {n1} stops assessed "
           f"[{d.cite(R, h1, f'{n1} stops assessed', merge=True)}] and {n2} fully reviewed stops "
           f"[{d.cite(R, h2, f'{n2} stops with all requirements reviewed', merge=True)}].")
    if ks:
        k = ks[0]
        R.fact(f"Whole-number count consistent with both: {k} ({k} / {n1} = {fmt(k / n1 * 100, 4)}% -> {fmt(lo, 2)}%; "
               f"{k} / {n2} = {fmt(k / n2 * 100, 4)}% -> {fmt(hi, 2)}%)"
               + (f"; it is the only integer that fits both." if len(ks) == 1 else f"; other fits: {ks[1:]}."))
        if len(ks) == 1:
            R.answer(f"{k} is the only whole number consistent with both rounded percentages: {k} / {n1} = "
                     f"{fmt(k / n1 * 100, 2)}% and {k} / {n2} = {fmt(k / n2 * 100, 2)}%.")
            R.answer(f"The two denominators are the {n1} bus stops assessed and the {n2} stops reviewed against all "
                     f"requirements, which leaves out the {n1 - n2} stops without identification.")
    else:
        R.fact(f"No whole number k gives both {lo}% of {n1} and {hi}% of {n2} after rounding to two decimals.")
    return True


def _flow(text, d, R, reqs) -> bool:
    if not has(text, r"flow|full checklist|identification"):
        return False
    tt = _totals(d)
    h = d.find(r"(\d+) lacked any form of identification")
    if not (tt and h):
        return False
    lack = int(re.search(r"(\d+) lacked", h[0]).group(1))
    R.fact(f"Flow: {tt[0][0]} stops assessed − {lack} without identification = {tt[0][0] - lack} with the full checklist "
           f"(paper: {tt[1][0]}).")
    if tt[0][0] - lack == tt[1][0]:
        R.answer(f"{tt[1][0]} stops received the full checklist ({tt[0][0]} assessed minus {lack} without any "
                 f"identification).")
        if d.find(r"not entirely excluded") and d.find(r"both elements classified as"):
            R.answer(f"The {lack} stops without identification were not excluded: only the presence of a line post "
                     f"and/or a shelter was assessed for them, and both were recorded as 'No'.")
    return True


def _seat(text, d, R, reqs) -> bool:
    if not has(text, r"seat height|0\.45") or "NCS.7" not in reqs:
        return False
    txt = reqs["NCS.7"][0]
    m = re.search(r"(\d*\.\d+)\s*cm.*?\+/-\s*(\d+(?:\.\d+)?)\s*cm", txt)
    if m:
        nom, tol = float(m.group(1)), float(m.group(2))
        R.fact(f"Unit check on NCS.7: the printed nominal {m.group(1)} cm is smaller than its own ±{m.group(2)} cm "
               f"tolerance (range {fmt(nom - tol, 2)} to {fmt(nom + tol, 2)} cm, i.e. negative at the low end), so the "
               f"value as printed is not a usable specification; {m.group(1)} m (= {fmt(nom * 100, 0)} cm) would be "
               f"plausible, but the paper never states the corrected unit.")
        hm = d.find(r"seat height requirement \(NCS7\) is met")
        pm = re.search(r"\((\d+(?:\.\d+)?)%\)", hm[0]) if hm else None
        if nom < tol and pm:
            R.answer(f"No. The paper's checklist item NCS.7 reads '{txt}', and a ±{m.group(2)} cm tolerance that is larger "
                     f"than the {m.group(1)} cm value shows the unit is wrong ({m.group(1)} m, i.e. {fmt(nom * 100, 0)} cm, "
                     f"would be plausible), but the paper never corrects it.")
            R.answer(f"NCS.7 is a non-critical assessment item reported only as compliance (met in the majority of cases, "
                     f"{pm.group(1)}%), not a construction specification, and the full S1 checklist is not supplied, so the "
                     f"governing regulation should be checked before using the figure.")
    R.note("NCS.7 is a non-critical checklist item in an accessibility assessment (and the S1 Appendix checklist is not "
           "among the supplied files); the paper reports compliance, not construction specifications, so the governing "
           "regulation would have to be checked before using the figure.")
    return True


def _complements(text, d, R, reqs) -> bool:
    if not has(text, r"tree|manhole"):
        return False
    h = d.find(r"(\d+(?:\.\d+)?)% of the stops have manhole covers")
    h2 = d.find(r"tree surrounds \((\d+(?:\.\d+)?)%\)")
    if not (h and h2):
        return False
    a = float(re.search(r"(\d+(?:\.\d+)?)% of the stops have manhole", h[0]).group(1))
    b = float(re.search(r"tree surrounds \((\d+(?:\.\d+)?)%\)", h2[0]).group(1))
    R.fact(f"Not the same condition: manhole covers/grilles/gratings flush at {a}% of stops (NCA.1), whereas {b}% of "
           f"tree surrounds are either not covered or not flush (NCA.2). The tree figure is phrased as a share of tree "
           f"surrounds, the manhole figure as a share of stops; the remainder of NCA.2 is not a compliance figure "
           f"(Fig 12 shows most of it as not applicable), so it is not stated as a compliant share.")
    same = abs(a - (100 - b)) < 1
    R.answer(f"{'Yes' if same else 'No'}. Manhole covers, grilles and gratings were flush with the pavement at {a:g}% of "
             f"stops (NCA1), whereas {b:g}% of tree surrounds were uncovered or not flush, i.e. about "
             f"{fmt(100 - b, 1)}% compliant (NCA2)" + (", so tree pits were in clearly worse condition." if not same
                                                    else "."))
    return True


WORDNUM = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen "
                                      "fourteen fifteen sixteen seventeen eighteen nineteen".split())}
WORDNUM.update({w: 10 * i for i, w in enumerate("x x twenty thirty forty fifty sixty seventy eighty ninety".split())
                if i >= 2})


def _num(word: str):
    if word.isdigit():
        return int(word)
    parts = word.lower().split("-")
    return sum(WORDNUM[p] for p in parts) if all(p in WORDNUM for p in parts) else None


def _join(xs) -> str:
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _compose(text, d, R, reqs):
    """Final-answer sentences for the quote-based question types (each only when its sentences are found)."""
    if has(text, r"display|audible|announcement"):
        h, h2 = d.find(r"bus information displays \(NCS8\)"), d.find(r"audible announcement system")
        m = re.match(r"([\w-]+) bus stops \((\d+(?:\.\d+)?)%\)", h[0]) if h else None
        n = _num(m.group(1)) if m else None
        if n is not None and h2 and re.match(r"None of these", h2[0]):
            R.answer(f"{n} stops ({m.group(2)}%) had a digital information display (NCS8), and none of those displays "
                     f"offered audible announcements (NCS9).")
        return
    if has(text, r"glass|stripe|marking"):
        txt = reqs.get("CS.5", ("",))[0]
        mm = re.search(r"(\d+) horizontal stripes of ([\d.]+\s*[–-]\s*[\d.]+\s*cm) in width and at a height of between "
                       r"([\d.]+) to ([\d.]+) m and ([\d.]+\s*[–-]\s*[\d.]+) m", txt)
        hb = d.find(r"have \w+ horizontal bands of smaller width")
        wb = re.search(r"have (\w+) horizontal bands", hb[0]) if hb else None
        if mm and wb and d.find(r"None of the installed bus shelters meet"):
            R.answer(f"Because requirement CS.5 calls for {mm.group(1)} horizontal contrasting stripes {mm.group(2)} wide, "
                     f"placed at {mm.group(3)}–{mm.group(4)} m and {mm.group(5)} m above the floor, whereas the Burgos "
                     f"shelters have {wb.group(1)} bands that are narrower than required.")
            R.answer("The authors found that none of the installed shelters met this requirement, so the number of "
                     "stripes alone does not make them compliant.")
        return
    if has(text, r"braille|audio") and has(text, r"important|optional"):
        if d.find(r"Non-critical requirements, while important according to regulations") and d.find(
                r"deemed essential for people with other disabilities"):
            R.answer("Neither. In this paper 'non-critical' means that people with physical disabilities can manage "
                     "without the feature without significantly affecting their autonomy and safety, and the authors "
                     "describe these requirements as important according to regulations.")
            tail = (", and they found that no signpost or bus shelter in Burgos offered Braille information"
                    if d.find(r"None of the signposts and bus shelters provide information") else "")
            R.answer(f"They kept them in the checklist because they are essential for people with visual or hearing "
                     f"impairments{tail}.")
        return
    if has(text, r"fully accessible|fully"):
        h1 = d.find(r"(\d+(?:\.\d+)?)% of the bus stops meet all critical requirements for access")
        h2 = d.find(r"none of the \d+ bus stops met all \w+ requirements")
        m1 = re.search(r"(\d+(?:\.\d+)?)% of the bus stops", h1[0]) if h1 else None
        m2 = re.search(r"none of the (\d+) bus stops met all (\w+) requirements", h2[0]) if h2 else None
        if m1 and m2 and d.find(r"not fully met at any bus stop"):
            R.answer(f"No. The {m1.group(1)}% figure covers only the critical requirements for access to the stop (CA); "
                     f"none of the {m2.group(1)} stops met all {m2.group(2)} critical requirements for the stop itself "
                     f"(CS), and no stop fully met the non-critical requirements.")
            R.answer("So the percentage cannot be described as the share of fully accessible stops.")
        return
    if has(text, r"shelter") and has(text, r"legislat"):
        h = d.find(r"bus shelter \(CS2\)[^.]*not a legislative requirement")
        hp = d.find(r"(\d+(?:\.\d+)?)% of the stops had a bus shelter")
        mp = re.search(r"(\d+(?:\.\d+)?)% of the stops had", hp[0]) if hp else None
        if h and mp and "CS.2" in reqs and d.find(r"If a stop has a bus shelter, it must meet"):
            R.answer("No. The authors state that the presence of a bus shelter (CS2) is not a legislative requirement, "
                     "although a shelter that is installed must meet specific requirements.")
            R.answer(f"In their own evaluation they nevertheless listed '{reqs['CS.2'][0]}' as critical stop requirement "
                     f"CS.2, and {mp.group(1)}% of stops had a shelter.")
        return
    if has(text, r"period|fieldwork|carried out|when"):
        h = d.find(r"Conducted between")
        per = re.search(r"Conducted between (.+?), the", h[0]) if h else None
        fg = d.find(r"focus group discussions conducted in \w+ \d{4}")
        fgm = re.search(r"conducted in (\w+ \d{4})", fg[0]) if fg else None
        pub = d.published()
        py = re.search(r"(20\d\d)", pub or "")
        qy = re.search(r"\b(20\d\d)\b", text)
        if per and py:
            years = re.findall(r"20\d\d", per.group(1))
            verdict = ("Yes. " if qy.group(1) in years else "No. ") if qy else ""
            R.answer(f"{verdict}The fieldwork was carried out between {per.group(1)}"
                     + (f", starting with focus groups in {fgm.group(1)}" if fgm else "")
                     + f"; {py.group(1)} is the publication year (published {pub}).")
