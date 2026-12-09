"""vic_gtfs composed answers for entrance/platform routing questions (wording helpers shared with stations)."""
from __future__ import annotations

import re

from ._vic_gtfs_data import STEP_FREE, graph, mode_name, say_dur, shortest


def plat(g, sid: str) -> str:
    """Answer wording for a stop: 'platform 1 (stop 10920)'."""
    s = g.stops.loc[sid]
    return f"platform {s.platform_code} (stop {sid})" if s.platform_code else f"stop {sid} ({s.stop_name})"


def ent(g, sid: str) -> str:
    return f"the {g.stops.loc[sid].stop_name} entrance ({sid})"


def answer_both(g, src, pid, pairs, res) -> None:
    """Answers for out-and-back questions (platform -> entrance, entrance -> platform), step-free model."""
    out_nm, back_nm = pairs[0][2], pairs[1][2]
    o, r = res.get((out_nm, "sf")), res.get((back_nm, "sf"))
    if o is None or r is None:
        return
    p = g.path("pathways.txt")
    sf = frozenset(STEP_FREE)
    if re.search(r"walking-only", g.text):
        toks = re.findall(r"\b([A-Z]{2}\d)\b", g.q.question)
        for a, b in ((src, pid), (pid, src)):
            secs, legs = shortest(graph(p, sf), a, b)
            nodes = {x for l in legs for x in l[:2]}
            if toks and all(any(n.endswith("_" + t) for n in nodes) for t in toks):
                bad = [l for l in legs if l[3] not in ("1", "6", "7")]
                if not bad:
                    return
                legs_txt = ", ".join(f"{l[0]} to {l[1]} {mode_name(l[3])} {l[2]} s" for l in legs)
                for l in bad:  # the disproving leg gets its own exact locator stating mode and seconds
                    g.ev("pathways.txt", f"pathway_id {l[4]}",
                         f"{l[0]} to {l[1]}: pathway_mode {l[3]} ({mode_name(l[3])}), traversal_time {l[2]} s")
                g.R.answer(" ".join(f"The leg {l[0]} to {l[1]} disproves it: it is a {mode_name(l[3])} (pathway_mode "
                                    f"{l[3]}) to which pathways.txt assigns a traversal time of {say_dur(l[2])}."
                                    for l in bad))
                g.R.answer(f"The full route is {legs_txt}, {say_dur(secs)} in total.")
                return
        return
    if re.search(r"bidirectional", g.text):
        bi = res.get((back_nm, "bi"))
        m = re.search(r"(\d+)[- ]second", g.text)
        if bi is None or (m and int(m.group(1)) != bi) or r <= bi:
            return
        g.R.answer(f"The correct directed return from {ent(g, src)} to {plat(g, pid)} on the step-free model takes "
                   f"{say_dur(r)}, so the {bi}-second all-bidirectional result understates it by {say_dur(r - bi)}.")
        g.R.answer("The reading guide says to use directed links and reverse only bidirectional records, so one-way "
                   "records (is_bidirectional = 0) must not be reversed.")
        return
    if o == r:
        g.R.answer(f"Yes: on the step-free model both directions between {plat(g, pid)} and {ent(g, src)} take "
                   f"{say_dur(o)}.")
    else:
        g.R.answer(f"No. On the step-free model, going out from {plat(g, pid)} to {ent(g, src)} takes a minimum of "
                   f"{say_dur(o)}, but coming back takes {say_dur(r)}.")
        g.R.answer("The times differ because pathway records are directed and only is_bidirectional = 1 records can be "
                   "used in reverse.")


def answer_one(g, src, pid, nm, res) -> None:
    """Answers for entrance -> platform questions (unrestricted, step-free, step-free without lifts)."""
    allt, sft, nol = res.get((nm, "all")), res.get((nm, "sf")), res.get((nm, "nolift"))
    route = f"from {ent(g, src)} to {plat(g, pid)}"
    if (nm, "nolift") in res and sft is not None:
        lifts = [l for l in shortest(graph(g.path("pathways.txt"), frozenset(STEP_FREE)), src, pid)[1] if l[3] == "5"]
        if nol is None:
            g.R.answer(f"With all lift links also excluded there is no route at all {route}: the {sft}-second route "
                       f"without stairs depends on {len(lifts)} lift leg{'s' if len(lifts) != 1 else ''} ("
                       + "; ".join(f"{l[0]} to {l[1]}, {l[2]} s" for l in lifts) + ").")
        else:
            g.R.answer(f"With all lift links also excluded the route {route} takes {say_dur(nol)}, instead of "
                       f"{say_dur(sft)} on the model without stairs.")
        if re.search(r"closed|establish|prove", g.text):
            g.R.answer("No, that result alone cannot establish that the real station is closed: it only reflects the "
                       "supplied static pathway records under the modelling rule, and the reading guide says model "
                       "routes are not physical-accessibility or real-time guarantees.")
        return
    if sft is None and re.search(r"accessible|marked|without stairs|step-free", g.text):
        s = g.stops.loc[src]
        pw = g.t("pathways.txt")
        links = pw[(pw.from_stop_id == src) | (pw.to_stop_id == src)]
        how = ("its only pathway records are stairs" if len(links) and (links.pathway_mode == "2").all()
               else "none of its pathway links leads to the platform without stairs")
        ulegs = shortest(graph(g.path("pathways.txt"), None), src, pid)[1]
        stairs = " and uses stairs" if any(l[3] == "2" for l in ulegs) else ""
        flag = f" is marked wheelchair_boarding = {s.wheelchair_boarding}, but" if s.wheelchair_boarding else ""
        g.R.answer(f"No. {ent(g, src)[0].upper() + ent(g, src)[1:]}{flag} {how}, so the supplied graph has no route "
                   f"without stairs (modes 1, 5, 6 and 7) to {plat(g, pid)}"
                   + (f"; with all modes allowed the route takes {say_dur(allt)}{stairs}." if allt else "."))
        g.R.answer("We can conclude only that the modelled pathway graph gives no step-free route from that entrance"
                   + (", which conflicts with its accessible flag" if s.wheelchair_boarding == "1" else "")
                   + "; it does not prove the physical entrance is inaccessible, because model routes are not "
                   "physical-accessibility guarantees.")
        return
    if allt is not None and sft is not None and re.search(r"mode restrictions|unrestricted", g.text):
        legs_u = shortest(graph(g.path("pathways.txt"), None), src, pid)[1]
        legs_s = shortest(graph(g.path("pathways.txt"), frozenset(STEP_FREE)), src, pid)[1]
        brk = lambda _ls: " + ".join(f"{mode_name(l[3])} {l[2]}" for l in _ls)  # noqa: E731
        g.R.answer(f"The minimum modelled time {route} is {say_dur(allt)} without mode restrictions "
                   f"({brk(legs_u)}) and {say_dur(sft)} on the model without stairs (modes 1, 5, 6 and 7): "
                   f"{brk(legs_s)}.")
