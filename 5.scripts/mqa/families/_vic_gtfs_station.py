"""vic_gtfs handlers on stops, levels, pathways (directed routing) and wheelchair inheritance."""
from __future__ import annotations

import re

from ..core import fmt, norm
from ._vic_gtfs_data import (LOCTYPE, MODES, STEP_FREE, dur, geodist, graph, gtfs_secs, hms, mode_name, say_dur,
                              shortest)

WB_ANS = {"1": "1 (wheelchair boarding possible)", "2": "2 (no wheelchair boarding)"}
WB = {"": "blank (no value)", "0": "0 (no information / inherit)", "1": "1 (wheelchair boarding possible)",
      "2": "2 (no wheelchair boarding)"}


def ltype(v: str) -> str:
    return "0" if v == "" else v


def label(g, sid: str) -> str:
    s = g.stops.loc[sid]
    pc = f", platform {s.platform_code}" if s.platform_code and ltype(s.location_type) == "0" else ""
    return f"{sid} ({s.stop_name}{pc}; {LOCTYPE.get(ltype(s.location_type), s.location_type)})"


def plat(g, sid: str) -> str:
    """Answer wording for a stop: 'platform 1 (stop 10920)'."""
    s = g.stops.loc[sid]
    return f"platform {s.platform_code} (stop {sid})" if s.platform_code else f"stop {sid} ({s.stop_name})"


def ent(g, sid: str) -> str:
    return f"the {g.stops.loc[sid].stop_name} entrance ({sid})"


def find_station(g, *texts):
    """Parent-station rows (location_type 1) whose base name appears in the text."""
    st = g.stops[g.stops.location_type == "1"]
    for txt in texts:
        t = norm(txt)
        hits = [(len(b), sid) for sid, n in zip(st.stop_id, st.stop_name)
                if (b := re.sub(r" (railway )?station$", "", n.lower())) and re.search(rf"\b{re.escape(b)}\b", t)]
        if hits:
            return max(hits)[1]
    return None


def ctx_stop_ids(g, text: str) -> list[str]:
    ids = re.findall(r"\bstop (\d+)\b|\b(vic:rail:\w+)", text)
    return [i for i in dict.fromkeys(a or b for a, b in ids) if i in g.stops.index]


def children(g, station: str):
    return g.stops[g.stops.parent_station == station]


def platform_from(g):
    """First stop/platform id in the own Context, then the case Contexts; else station + 'platform N'."""
    for txt in (g.own, g.case):
        for sid in ctx_stop_ids(g, txt):
            if ltype(g.stops.loc[sid].location_type) == "0":
                return sid
    stn = find_station(g, g.q.question, g.own)
    m = re.search(r"platform (\w+)", g.text)
    if stn and m:
        ch = children(g, stn)
        hit = ch[(ch.platform_code == m.group(1)) & (ch.location_type.isin(["", "0"]))]
        if len(hit):
            return hit.stop_id.iloc[0]
    return None


def h_inherit(g) -> None:
    stn = find_station(g, g.q.question)
    if not stn:
        return
    s = g.stops.loc[stn]
    ch = children(g, stn)
    base = re.sub(r" (railway )?station$", "", s.stop_name.lower())
    named = [c for c in ch.itertuples() if c.stop_name.lower() != base and
             re.search(rf"\b{re.escape(c.stop_name.lower())}\b", g.text.replace(base, " "))]
    rows = named or [c for c in ch.itertuples() if ltype(c.location_type) == "0"]
    ep = g.ev("stops.txt", f"stop_id={stn}, wheelchair_boarding", f"parent station wheelchair_boarding={s.wheelchair_boarding or 'blank'}")
    g.R.fact(f"Parent station {stn} ({s.stop_name}, location_type 1) has wheelchair_boarding = "
             f"{WB.get(s.wheelchair_boarding, s.wheelchair_boarding)} [{ep}].")
    for c in rows:
        e = g.ev("stops.txt", f"stop_id={c.stop_id}, location_type, parent_station, wheelchair_boarding",
                 f"location_type={c.location_type or 'blank'}; wheelchair_boarding={c.wheelchair_boarding or 'blank'}")
        own = c.wheelchair_boarding
        if own in ("", "0"):
            res = (f"inherits the parent value {WB.get(s.wheelchair_boarding)}" if s.wheelchair_boarding not in ("", "0")
                   else "inherits from the parent, which itself gives no information, so access is unspecified")
        else:
            res = f"its own explicit value applies: {WB[own]}"
        lt = c.location_type or "blank (counted as 0, stop/platform)"
        g.R.fact(f"{c.stop_id} \"{c.stop_name}\"{' platform ' + c.platform_code if c.platform_code else ''}: "
                 f"location_type {lt}, parent_station {stn}, wheelchair_boarding = "
                 f"{WB.get(own, own)} -> {res} [{e}].")
    if not named and s.wheelchair_boarding in ("", "0"):
        g.R.fact(f"So no: the station-level value {s.wheelchair_boarding or 'blank'} gives no information and does not "
                 "settle access; each child's own explicit value (1 or 2) decides, and only children with 0/blank "
                 "would fall back to the parent.")
    if named and all(c.wheelchair_boarding in ("", "0") for c in named):
        g.R.fact("So do not label it inaccessible: a blank value is not 2 (no boarding); it is a child record and "
                 "takes its parent's value.")
    if len(named) == 1 and named[0].wheelchair_boarding in ("", "0") and s.wheelchair_boarding == "1":
        c = named[0]
        g.R.answer(f"Do not label it inaccessible: {c.stop_name} ({c.stop_id}) is a child of {s.stop_name} ({stn}), so "
                   "under the reading guide its blank wheelchair_boarding inherits the parent's value instead of "
                   "meaning no access.")
        g.R.answer(f"The parent record has wheelchair_boarding = {WB_ANS['1']}.")
    explicit = [c for c in rows if c.wheelchair_boarding in WB_ANS]
    if not named and s.wheelchair_boarding in ("", "0") and explicit and len(rows) <= 6:
        def who(c):
            if re.search("replacement", f"{c.stop_name} {c.platform_code}", re.I):
                return f"the replacement-bus stop {c.stop_id}"
            return f"platform {c.platform_code} (stop {c.stop_id})" if c.platform_code else f"{c.stop_name} ({c.stop_id})"
        parts = [f"{who(c)} has {WB_ANS[c.wheelchair_boarding]}" if c.wheelchair_boarding in WB_ANS
                 else f"{who(c)} is blank, so it inherits the station's uninformative value" for c in rows]
        g.R.answer(f"No. The station-level wheelchair_boarding of {s.wheelchair_boarding or 'blank'} for {s.stop_name} "
                   "gives no information, and each child stop's own explicit value takes precedence.")
        txt = "; ".join(parts[:-1]) + "; and " + parts[-1] if len(parts) > 1 else parts[0]
        g.R.answer(txt[0].upper() + txt[1:] + ".")
    g.note_guide(r"child boarding flag", r"Empty numeric")


def _within(g, sid: str, radius: float):
    c = g.stops.loc[sid]
    st = g.stops
    d = [geodist(c.stop_lat, c.stop_lon, la, lo) for la, lo in zip(st.stop_lat, st.stop_lon)]
    return st.assign(dist=d)[lambda x: x.dist <= radius].sort_values("dist")


def h_radius(g) -> None:
    sid = next(iter(ctx_stop_ids(g, g.own)), None) or platform_from(g)
    m = re.search(r"within (\d+(?:\.\d+)?) ?(m|metres|meters)\b", g.text)
    if not sid or not m:
        return
    r = float(m.group(1))
    w = _within(g, sid, r)
    sp = w[w.location_type.isin(["", "0"])]
    keys = sorted(set(p if p else s for s, p in zip(sp.stop_id, sp.parent_station)))
    by = w.location_type.map(ltype).value_counts().sort_index()
    c = g.stops.loc[sid]
    e = g.ev("stops.txt", f"stop_lat/stop_lon of all rows within {m.group(1)} m of stop_id={sid}",
             f"{len(w)} records within {m.group(1)} m; {len(sp)} stop/platform; {len(keys)} station keys")
    g.R.fact(f"Centre {label(g, sid)} at ({c.stop_lat}, {c.stop_lon}). WGS84 ellipsoidal distance <= {m.group(1)} m "
             f"(boundary included, centre itself included): {len(w)} location records in total [{e}].")
    g.R.fact("By location_type: " + ", ".join(f"{LOCTYPE.get(k, k)} ({k}): {v}" for k, v in by.items()) + ".")
    g.R.fact(f"Stop/platform-coded (location_type 0 or blank): {len(sp)}; collapsing them by parent_station "
             f"(own stop_id when parentless) leaves {len(keys)} station key{'s' if len(keys) != 1 else ''}: "
             f"{', '.join(keys)}.")
    g.R.fact("Records found: " + "; ".join(f"{x.stop_id} {x.stop_name} (type {x.location_type or 'blank'}, "
                                             f"{fmt(x.dist)} m)" for x in w.itertuples()) + ".")
    kl = f" ({', '.join(keys)})" if len(keys) <= 5 else ""
    g.R.answer(f"Within {m.group(1)} metres of {plat(g, sid)}, {c.stop_name}, there are {len(w)} location records in "
               "total (WGS84 ellipsoidal distance, boundary included, counting the centre itself).")
    g.R.answer(f"{len(sp)} of them are stop/platform-coded (location_type 0 or blank), and collapsing those by "
               f"parent_station leaves {len(keys)} station key{'s' if len(keys) != 1 else ''}{kl}.")
    g.note_guide(r"geodesic", r"Location types")


def h_nearest(g) -> None:
    pid = platform_from(g)
    if not pid:
        return
    p = g.stops.loc[pid]
    ent = children(g, p.parent_station)
    ent = ent[ent.location_type == "2"]
    d = ent.assign(dist=[geodist(p.stop_lat, p.stop_lon, a, b) for a, b in zip(ent.stop_lat, ent.stop_lon)]).sort_values("dist")
    best = d.iloc[0]
    e = g.ev("stops.txt", f"stop_id={best.stop_id} and stop_id={pid}, stop_lat/stop_lon",
             f"{best.stop_id} {best.stop_name} is {fmt(best.dist)} m from {pid}")
    g.R.fact(f"Closest entrance/exit to {label(g, pid)} in a straight line (WGS84 ellipsoidal): {best.stop_id} "
             f"\"{best.stop_name}\" at {fmt(best.dist)} m [{e}]. Compared: all {len(d)} location_type 2 records of "
             f"parent station {p.parent_station}.")
    same = d[d.stop_name == best.stop_name]
    if len(same) > 1:
        g.R.fact(f"The name \"{best.stop_name}\" is shared by {len(same)} entrances "
                 f"({', '.join(same.stop_id)}), so cite the stop_id {best.stop_id}.")
    g.R.fact("Next closest: " + "; ".join(f"{x.stop_id} \"{x.stop_name}\" {fmt(x.dist)} m" for x in d.iloc[1:4].itertuples()) + ".")
    g.R.note("A straight-line distance is not a walking route: it ignores the directed pathway links, levels and modes.")
    g.R.answer(f"The closest entrance to {plat(g, pid)} at {g.stops.loc[p.parent_station].stop_name} in a straight line "
               f"is {best.stop_id} (\"{best.stop_name}\"), {fmt(best.dist)} m away by WGS84 ellipsoidal distance, among "
               f"the {len(d)} entrance/exit records of {p.parent_station}.")
    if len(same) > 1:
        g.R.answer(f"Cite the stop_id {best.stop_id}, because {len(same)} entrances share the name \"{best.stop_name}\".")
    g.note_guide(r"geodesic")


def h_levels(g) -> None:
    stn = find_station(g, g.q.question)
    if not stn:
        return
    lv = g.t("levels.txt").set_index("level_id")
    ch = children(g, stn)
    picks = [c for c in ch.itertuples() if c.location_type == "2" and c.stop_name.lower() in g.text]
    m = re.search(r"platform (\w+)", g.text)
    if m:
        picks += [c for c in ch.itertuples() if ltype(c.location_type) == "0" and c.platform_code == m.group(1)]
    idx = []
    for c in picks:
        li = lv.loc[c.level_id].level_index if c.level_id in lv.index else ""
        e = g.ev("stops.txt", f"stop_id={c.stop_id}, level_id", f"level_id={c.level_id}")
        g.R.fact(f"{label(g, c.stop_id)}: level_id \"{c.level_id}\" -> level_index {li} in levels.txt [{e}].")
        idx.append(float(li))
    if idx:
        e = g.ev("levels.txt", "columns level_id, level_index, level_name", "no height or elevation field")
        g.R.fact(f"Absolute difference of the level indices = |{max(idx):g} - ({min(idx):g})| = {max(idx) - min(idx):g} "
                 f"levels apart [{e}].")
        g.R.fact(f"No, it cannot be called a {max(idx) - min(idx):g}-metre drop: levels.txt has only level_id, "
                 "level_index and level_name (names blank) and no height, elevation or metre field, so the index "
                 "difference is an order of levels, not a vertical distance.")
        if len(idx) >= 2 and max(idx) != min(idx):
            hi = next(c for c, i in zip(picks, idx) if i == max(idx))
            lo = next(c for c, i in zip(picks, idx) if i == min(idx))
            desc = lambda c: ent(g, c.stop_id) if c.location_type == "2" else plat(g, c.stop_id)
            g.R.answer(f"The absolute difference between level index {max(idx):g} ({desc(hi)}) and level index "
                       f"{min(idx):g} ({desc(lo)}) is {max(idx) - min(idx):g}.")
            if re.search(r"metre|meter|drop|height|deep", g.text):
                g.R.answer(f"No, it cannot be called a {max(idx) - min(idx):g}-metre drop: the reading guide says level "
                           "indices order levels and do not measure height, and levels.txt has no height or elevation "
                           "field.")
    g.note_guide(r"Level indices")


def h_stops(g) -> None:
    st = g.stops
    vc = st.location_type.value_counts()
    t0 = st[st.location_type.isin(["", "0"])]
    e = g.ev("stops.txt", "column location_type, all rows", ", ".join(f"{k or 'blank'}: {v}" for k, v in vc.sort_index().items()))
    g.R.fact(f"stops.txt has {len(st):,} location records [{e}]: stop/platform-coded (location_type 0 or blank) "
             f"{len(t0):,} (explicit 0: {int(vc.get('0', 0))}, blank: {int(vc.get('', 0))}); stations (1): "
             f"{int(vc.get('1', 0))}; entrances/exits (2): {int(vc.get('2', 0))}; generic nodes (3): {int(vc.get('3', 0))}"
             + (f"; boarding areas (4): {int(vc['4'])}" if "4" in vc else "") + ".")
    repl = t0[t0.stop_name.str.contains("replacement", case=False) | t0.platform_code.str.contains("replacement", case=False)]
    rail = t0[t0.platform_code.str.fullmatch(r"\d+\w?")]
    other = t0[~t0.stop_id.isin(repl.stop_id) & ~t0.stop_id.isin(rail.stop_id)]
    g.R.fact(f"Of the {len(t0):,} stop/platform-coded rows: {len(rail):,} have a numbered platform_code (train "
             f"platforms), {len(repl):,} are rail replacement bus stops, and {len(other)} others have no numbered "
             "platform_code.")
    nodes = t0[[s.startswith(p + "_") and not lt for s, p, lt in zip(t0.stop_id, t0.parent_station, t0.location_type)]]
    if len(nodes):
        g.R.fact(f"{len(nodes)} rows with blank location_type (so counted as stop/platform) are named like station "
                 "nodes: " + "; ".join(f"{x.stop_id} \"{x.stop_name}\"" for x in nodes.head(5).itertuples()) + ".")
    used = set(g.t("stop_times.txt").stop_id)
    e = g.ev("stop_times.txt", "column stop_id, distinct values", f"{len(used):,} distinct stop_ids served")
    g.R.fact(f"stop_times.txt uses {len(used):,} distinct stop_ids [{e}]; {int((~t0.stop_id.isin(used)).sum()):,} of the "
             f"stop/platform-coded rows never appear in it. So the {len(st):,}-row count of stops.txt is not a count of "
             "boarding platforms: it mixes stations, entrances/exits, generic pathway nodes, replacement-bus stops and "
             "platforms.")
    zero = f"all {len(t0):,} are blank here" if not int(vc.get("0", 0)) else f"{int(vc.get('0', 0)):,} explicit 0"
    extra = f", {int(vc['4']):,} boarding areas" if "4" in vc else ""
    g.R.answer(f"stops.txt has {len(st):,} rows: {len(t0):,} stop/platform-coded rows (location_type 0 or blank; "
               f"{zero}), {int(vc.get('1', 0)):,} stations, {int(vc.get('2', 0)):,} entrances/exits and "
               f"{int(vc.get('3', 0)):,} generic nodes{extra}.")
    g.R.answer("Its row count is not a count of boarding platforms because it mixes stations, entrances and pathway "
               f"nodes with the stop/platform rows, and even those {len(t0):,} rows include {len(repl):,} rail "
               f"replacement bus stops; only {len(rail):,} carry a numbered platform code.")
    g.note_guide(r"Location types")


def h_zero(g) -> None:
    p = g.t("pathways.txt")
    z = p[p.traversal_time == "0"]
    blank = int((p.traversal_time == "").sum())
    e = g.ev("pathways.txt", "rows with traversal_time=0" + (f": pathway_id {', '.join(z.pathway_id.head(3))}" if len(z) <= 3 else ""),
             f"{len(z)} record(s) with traversal_time 0")
    g.R.fact(f"pathways.txt has {len(p):,} link records; {len(z)} of them have traversal_time = 0 [{e}], so a loader "
             f"that drops zero-time links would remove {len(z)} source link record{'s' if len(z) != 1 else ''}"
             + (f" ({int((z.is_bidirectional == '1').sum())} bidirectional, i.e. {len(z) + int((z.is_bidirectional == '1').sum())} directed links)" if len(z) else "")
             + f". Blank traversal_time: {blank}.")
    for r in z.head(5).itertuples():
        g.R.fact(f"Zero-time link: {r.pathway_id}: {label(g, r.from_stop_id)} -> {label(g, r.to_stop_id)}, "
                 f"mode {r.pathway_mode} ({MODES.get(r.pathway_mode)}), is_bidirectional {r.is_bidirectional}.")
    g.R.fact("It should not drop them: the study rule routes on recorded traversal times including 0. A 0 is a "
             "recorded schedule-model value, not proof of physically instantaneous travel; the feed holds no "
             "measured walking times.")
    nb = int((z.is_bidirectional == "1").sum())
    one = ""
    if len(z) == 1:
        r = z.iloc[0]
        one = (f" ({r.from_stop_id} to {r.to_stop_id}, a {mode_name(r.pathway_mode)}"
               f"{', bidirectional, so 2 directed links' if r.is_bidirectional == '1' else ''})")
    elif len(z):
        one = f" ({nb} of them bidirectional, so {len(z) + nb} directed links)"
    g.R.answer(f"A loader that drops zero traversal_time links would remove {len(z)} source link record"
               f"{'s' if len(z) != 1 else ''} from pathways.txt{one}.")
    g.R.answer("It should not do that: the study rule routes on native traversal seconds, including 0. A recorded 0 does "
               "not prove physically instantaneous travel; it is a modelled value, and the reading guide says model "
               "routes are not physical-accessibility or real-time guarantees.")
    g.note_guide(r"native traversal seconds", r"not physical-accessibility")


def _path_text(g, legs) -> str:
    return " -> ".join([legs[0][0]] + [f"{b} ({MODES.get(m, m)}, {t} s{', reversed bidirectional record' if rev else ''})"
                                       for a, b, t, m, pid, rev in legs])


def _route(g, src, dst, name, modes, all_bidir=False, cite=False):
    secs, legs = shortest(graph(g.path("pathways.txt"), modes, all_bidir), src, dst)
    if secs is None:
        g.R.fact(f"{name}: {label(g, src)} -> {label(g, dst)}: NO route exists in the supplied graph.")
        return None
    tag = ""
    if cite:
        tag = " [" + g.ev("pathways.txt", "pathway_id " + ", ".join(l[4] for l in legs),
                          f"{src} -> {dst} legs total {secs} s") + "]"
    g.R.fact(f"{name}: {src} -> {dst} minimum {dur(secs)}; path {_path_text(g, legs)}{tag}.")
    lifts = [l for l in legs if l[3] not in ("1", "6", "7")]
    if lifts and modes is not None and re.search(r"walk", g.text):
        g.R.fact(f"Not walking-only: leg(s) " + "; ".join(f"{a} -> {b} is pathway_mode {m} ({MODES.get(m)}), "
                                                           f"traversal_time {t} s ({pid})" for a, b, t, m, pid, _ in lifts) + ".")
    return secs


def _links(g, sid):
    p = g.t("pathways.txt")
    r = p[(p.from_stop_id == sid) | (p.to_stop_id == sid)]
    e = g.ev("pathways.txt", f"rows with from_stop_id or to_stop_id={sid}", f"{len(r)} links touch {sid}")
    g.R.fact(f"All pathway records touching {sid} [{e}]: " + "; ".join(
        f"{x.from_stop_id} -> {x.to_stop_id} mode {x.pathway_mode} ({MODES.get(x.pathway_mode)}), "
        f"bidirectional {x.is_bidirectional}, {x.traversal_time} s" for x in r.itertuples()) + ".")


def h_route(g) -> None:
    pid = platform_from(g)
    if not pid:
        return
    stn = g.stops.loc[pid].parent_station
    ents = children(g, stn)
    ents = ents[ents.location_type == "2"]
    nofl = frozenset(STEP_FREE - {"5"})
    sf, allm = frozenset(STEP_FREE), None
    if re.search(r"which entrance|entrance wins|any entrance", g.text):
        return _rank(g, pid, ents, sf)
    ctx_ents = [s for s in ctx_stop_ids(g, g.own + " " + g.case) if s in set(ents.stop_id)]
    named = [s for s in ctx_ents if g.stops.loc[s].stop_name.lower() in g.text]
    src = (named or ctx_ents or list(ents.stop_id))[0]
    both = re.search(r"return|back|direction|bidirectional|walking-only|out to", g.text)
    g.R.fact(f"Entrance {label(g, src)}; platform {label(g, pid)}; parent station {stn}. Routing follows the "
             "directed pathway records (reversing only is_bidirectional = 1) with native traversal_time seconds.")
    pairs = [(pid, src, "Out (platform -> entrance)"), (src, pid, "Return (entrance -> platform)")] if both else [(src, pid, "Entrance -> platform")]
    res = {}
    for a, b, nm in pairs:
        if re.search(r"mode restrictions|unrestricted|without stairs|lift links", g.text):
            res[(nm, "all")] = _route(g, a, b, f"{nm}, unrestricted model (all modes)", allm, cite=True)
        res[(nm, "sf")] = _route(g, a, b, f"{nm}, step-free model (modes 1,5,6,7)", sf, cite=True)
        if re.search(r"lift", g.text) and not re.search(r"walking-only", g.text):
            res[(nm, "nolift")] = _route(g, a, b, f"{nm}, step-free model without lifts (modes 1,6,7)", nofl)
        if re.search(r"bidirectional", g.text):
            res[(nm, "bi")] = _route(g, a, b, f"{nm}, WRONG model with every record made bidirectional (step-free modes)",
                                     sf, all_bidir=True)
    if both and res.get((pairs[0][2], "sf")) and res.get((pairs[1][2], "sf")):
        o, r = res[(pairs[0][2], "sf")], res[(pairs[1][2], "sf")]
        g.R.fact(f"Step-free minimum out = {o} s, return = {r} s: {'the same' if o == r else f'not the same; they differ by {abs(o - r)} s'}"
                 ", because links are directed.")
    if re.search(r"bidirectional", g.text):
        for nm in [p[2] for p in pairs]:
            if res.get((nm, "sf")) and res.get((nm, "bi")) is not None:
                g.R.fact(f"{nm}: all-bidirectional model gives {res[(nm, 'bi')]} s versus the correct directed {res[(nm, 'sf')]} s, "
                         f"understating it by {res[(nm, 'sf')] - res[(nm, 'bi')]} s.")
    if any(v is None for k, v in res.items() if k[1] in ("sf", "nolift")):
        _links(g, src)
        g.R.fact("A missing model route only means the supplied directed pathway records contain no link sequence "
                 "allowed by that rule; it cannot by itself establish that the real station or entrance is closed or "
                 "physically inaccessible (static model, no real-time lift or station status).")
        if re.search(r"accessible|marked", g.text):
            s = g.stops.loc[src]
            e = g.ev("stops.txt", f"stop_id={src}, wheelchair_boarding", f"wheelchair_boarding={s.wheelchair_boarding}")
            g.R.fact(f"{src} has wheelchair_boarding = {WB.get(s.wheelchair_boarding)} [{e}], but the supplied pathway "
                     "graph gives no stairs-free route from it under the rule; the two sources disagree, and the model "
                     "result alone does not prove the physical entrance is inaccessible.")
    g._route_pair = (src, pid)
    _budget(g, res)
    if not getattr(g, "_budget_done", False):
        if both:
            _answer_both(g, src, pid, pairs, res)
        else:
            _answer_one(g, src, pid, pairs[0][2], res)
    g.note_guide(r"directed links", r"hypothetical model without stairs", r"not physical-accessibility")


def _answer_both(g, src, pid, pairs, res) -> None:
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
        g.R.answer("Only records with is_bidirectional = 1 may be reversed; reversing one-way records creates a "
                   "shortcut the source does not allow.")
        return
    if o == r:
        g.R.answer(f"Yes: on the step-free model both directions between {plat(g, pid)} and {ent(g, src)} take "
                   f"{say_dur(o)}.")
    else:
        g.R.answer(f"No. On the step-free model, going out from {plat(g, pid)} to {ent(g, src)} takes a minimum of "
                   f"{say_dur(o)}, but coming back takes {say_dur(r)}.")
        g.R.answer("The times differ because pathway records are directed and only is_bidirectional = 1 records can be "
                   "used in reverse.")


def _answer_one(g, src, pid, nm, res) -> None:
    """Answers for entrance -> platform questions (unrestricted, step-free, step-free without lifts)."""
    allt, sft, nol = res.get((nm, "all")), res.get((nm, "sf")), res.get((nm, "nolift"))
    route = f"from {ent(g, src)} to {plat(g, pid)}"
    if (nm, "nolift") in res and sft is not None:
        lifts = [l for l in shortest(graph(g.path("pathways.txt"), frozenset(STEP_FREE)), src, pid)[1] if l[3] == "5"]
        if nol is None:
            g.R.answer(f"With all lift links also excluded there is no route at all {route}: the {sft}-second route "
                       f"without stairs depends on {len(lifts)} lift leg{'s' if len(lifts) != 1 else ''} ("
                       + ", ".join(f"{l[0]} to {l[1]}, {l[2]} s" for l in lifts) + ").")
        else:
            g.R.answer(f"With all lift links also excluded the route {route} takes {say_dur(nol)}, instead of "
                       f"{say_dur(sft)} on the model without stairs.")
        if re.search(r"closed|establish|prove", g.text):
            g.R.answer(f"No, that result alone cannot establish that the real station is closed: it only reflects the "
                       "supplied static pathway records under the modelling rule, and the reading guide says model "
                       "routes are not physical-accessibility or real-time guarantees.")
        return
    if sft is None and re.search(r"accessible|marked|without stairs|step-free", g.text):
        s = g.stops.loc[src]
        pw = g.t("pathways.txt")
        links = pw[(pw.from_stop_id == src) | (pw.to_stop_id == src)]
        how = ("its only pathway records are stairs" if len(links) and (links.pathway_mode == "2").all()
               else "none of its pathway links leads to the platform without stairs")
        flag = f" is marked wheelchair_boarding = {s.wheelchair_boarding}, but" if s.wheelchair_boarding else ""
        g.R.answer(f"No. {ent(g, src)[0].upper() + ent(g, src)[1:]}{flag} {how}, so the supplied graph has no route "
                   f"without stairs (modes 1, 5, 6 and 7) to {plat(g, pid)}"
                   + (f"; with all modes allowed the route takes {say_dur(allt)} and uses stairs." if allt else "."))
        g.R.answer("We can conclude only that the modelled pathway graph gives no step-free route from that entrance"
                   + (", which conflicts with its accessible flag" if s.wheelchair_boarding == "1" else "")
                   + "; it does not prove the physical entrance is inaccessible, because model routes are not "
                   "physical-accessibility guarantees.")
        return
    if allt is not None and sft is not None and re.search(r"mode restrictions|unrestricted", g.text):
        g.R.answer(f"The minimum modelled time {route} is {say_dur(allt)} without mode restrictions and "
                   f"{say_dur(sft)} on the model without stairs (modes 1, 5, 6 and 7).")


def _budget(g, res) -> None:
    m = re.search(r"\b(\d{1,2}:\d\d(?::\d\d)?)\b", g.q.question)
    b = re.search(r"(\d+)[- ]second (boarding )?buffer|buffer of (\d+)", g.text)
    sf = next((v for k, v in res.items() if k[1] == "sf" and v), None)
    if not (m and sf):
        return
    dep = gtfs_secs(m.group(1) + (":00" if m.group(1).count(":") == 1 else ""))
    buf = int(b.group(1) or b.group(3)) if b else 0
    tot = sf + buf
    g.R.fact(f"Time budget = step-free route {sf} s + {buf} s buffer = {dur(tot)}; latest start at the entrance = "
             f"{hms(dep)} - {tot} s = {hms(dep - tot)}.")
    if b and len(res) and getattr(g, "_route_pair", None):
        src, pid = g._route_pair
        g.R.answer(f"On the model without stairs the route from {ent(g, src)} to {plat(g, pid)} takes {say_dur(sf)}; adding "
                   f"the {buf}-second boarding buffer gives a total time budget of {say_dur(tot)}.")
        g.R.answer(f"The latest start at the entrance for the {hms(dep)} departure is therefore {hms(dep - tot)}.")
        g._budget_done = True


def _rank(g, pid, ents, sf) -> None:
    p = g.stops.loc[pid]
    adj = graph(g.path("pathways.txt"), sf)
    rows = []
    for e in ents.itertuples():
        secs, legs = shortest(adj, e.stop_id, pid)
        rows.append((secs if secs is not None else 10**9, e.stop_id, e.stop_name, legs,
                     geodist(p.stop_lat, p.stop_lon, e.stop_lat, e.stop_lon)))
    rows.sort()
    secs, sid, nm, legs, dist = rows[0]
    if secs >= 10**9:
        g.R.fact(f"No entrance of {p.parent_station} reaches {label(g, pid)} under the step-free model.")
        return
    e = g.ev("pathways.txt", "pathway_id " + ", ".join(l[4] for l in legs), f"{sid} -> {pid} step-free total {secs} s")
    g.R.fact(f"Fastest step-free (modes 1,5,6,7) entrance to {label(g, pid)}: {sid} \"{nm}\" with {dur(secs)}; path "
             f"{_path_text(g, legs)} [{e}].")
    g.R.fact("Next fastest: " + "; ".join(f"{s} \"{n}\" {t} s" for t, s, n, _, _ in rows[1:4] if t < 10**9)
             + f". Unreachable step-free: {sum(r[0] >= 10**9 for r in rows)} of {len(rows)} entrances.")
    near = min(rows, key=lambda r: r[4])
    nt = f"{near[0]} s" if near[0] < 10**9 else "no step-free route"
    g.R.fact(f"For comparison, the straight-line closest entrance is {near[1]} \"{near[2]}\" ({fmt(near[4])} m), "
             f"whose step-free route time is {nt}; the winner {sid} is {fmt(dist)} m away in a straight line.")
    if len(rows) < 2 or rows[1][0] > secs:
        legs_txt = ", ".join(f"{mode_name(l[3])} {l[2]} s" for l in legs)
        g.R.answer(f"The fastest modelled route without stairs (modes 1, 5, 6 and 7) to {plat(g, pid)} starts at "
                   f"{ent(g, sid)} and takes {say_dur(secs)} ({legs_txt}).")
        if near[1] == sid:
            g.R.answer("That entrance is also the closest one in a straight line.")
        else:
            g.R.answer(f"The straight-line closest entrance, {near[1]} ({near[2]}, {fmt(near[4])} m), needs "
                       + (f"{say_dur(near[0])} on the same model." if near[0] < 10**9 else "a route with stairs, as it has no step-free route."))
    g.note_guide(r"directed links", r"hypothetical model without stairs", r"not physical-accessibility")
