"""Seremban GTFS question handlers: journeys, timetable windows, feed scope (stops, routes, calendar, fares, access)."""
from __future__ import annotations

import re
from datetime import date, timedelta

from ..core import has, norm
from . import _seremban_3dbag_gtfs as gt

FEEDS = ("seremban_a.zip", "seremban_b.zip")
GUIDE = "SourceGuide.md"
MONTHS = ("january february march april may june july august september october november december").split()
WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen "
                                    "fourteen fifteen sixteen seventeen eighteen nineteen twenty".split())}


def key(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower()).replace("one", "1")


def num(tok: str) -> int:
    return int(tok) if tok.isdigit() else WORDS.get(tok, 0)


class Bus:
    def __init__(self, q, S, R):
        self.q, self.S, self.R = q, S, R
        self.qt, self.ct = norm(q.question), norm(q.context)
        self.feeds = {n: str(S.path(n)) for n in FEEDS if S.has(n)}
        self.names = sorted({n.strip().upper() for p in self.feeds.values() for n in gt.feed(p)["stops"].stop_name})
        m = re.search(r"(\d{1,2}) (" + "|".join(MONTHS) + r") (20\d\d)", self.qt + " " + self.ct)
        if m:
            self.day = date(int(m.group(3)), MONTHS.index(m.group(2)) + 1, int(m.group(1)))
        else:
            s = min(gt.feed(p)["calendar"].start_date.min() for p in self.feeds.values())
            self.day = date(int(s[:4]), int(s[4:6]), int(s[6:]))
        m = re.search(r"at least (\w+) minutes?", self.ct)
        self.transfer = num(m.group(1)) if m else 0

    def ev(self, name, loc, claim):
        return self.R.ev(self.S.sid(name), loc, claim)

    def group(self, label: str) -> set:
        """Stop names equal (after spacing/'ONE'->'1' folding) to any '/'-separated alternative in label."""
        ks = {key(x) for x in label.split("/") if x.strip()}
        return {n for n in self.names if key(n) in ks}

    def places(self, text: str) -> list[set]:
        """Stop-name groups mentioned in text, in order of appearance (longest match wins)."""
        t, found = key(text), []
        variants = {}
        for n in self.names:
            variants.setdefault(key(n), set()).add(n)
            m = re.match(r"terminal (.+)", n.lower())
            if m:
                variants.setdefault(key(m.group(1) + " terminal"), set()).add(n)
        taken = [False] * len(t)
        for k in sorted(variants, key=len, reverse=True):
            if len(k) < 4:
                continue
            for m in re.finditer(re.escape(k), t):
                if not any(taken[m.start():m.end()]):
                    taken[m.start():m.end()] = [True] * len(k)
                    found.append((m.start(), variants[k]))
        return [g for _, g in sorted(found, key=lambda x: x[0])]

    def times(self) -> list[int]:
        return [int(h) * 60 + int(m) for h, m in re.findall(r"\b(\d{1,2}):(\d{2})\b", self.qt)]

    def routes(self) -> list[str]:
        return [r.upper() for r in re.findall(r"\b(n\d{2,3}[a-z]?)\b", self.qt)]

    def leg_ev(self, lg) -> str:
        return self.ev(lg["feed"], f"stop_times.txt, trip_id={lg['trip']}, stop_sequence {lg['o_seq']} ({lg['o_stop']}) "
                                   f"to {lg['d_seq']} ({lg['d_stop']})",
                       f"{lg['route']} dep {gt.hhmm(lg['dep'])} {lg['o_name']}, arr {gt.hhmm(lg['arr'])} {lg['d_name']}")

    def leg_txt(self, lg, late=0) -> str:
        a = f"{gt.hhmm(lg['arr'] + late)}" + (f" ({late} min late; scheduled {gt.hhmm(lg['arr'])})" if late else "")
        return (f"{lg['route']} (trip {lg['trip']}) departs {lg['o_name']} [{lg['o_stop']}] {gt.hhmm(lg['dep'])}, "
                f"arrives {lg['d_name']} [{lg['d_stop']}] {a} [{self.leg_ev(lg)}]")

    def day_txt(self) -> str:
        return f"{self.day:%A} {self.day.day} {self.day:%B %Y}"


def nice(name: str) -> str:
    return " ".join(w if any(ch.isdigit() for ch in w) else w.title() for w in name.split())


def leg_plain(lg, late=0) -> str:
    return (f"the {gt.hhmm(lg['dep'])} {lg['route']} from {nice(lg['o_name'])} ({lg['o_stop']}), arriving "
            f"{nice(lg['d_name'])} at {gt.hhmm(lg['arr'] + late)}")


def it_plain(lgs, late) -> str:
    return ", then ".join(leg_plain(lg, late.get((lg["route"], lg["dep"]), 0)) for lg in lgs)


def _it_txt(bus, arr, its, late) -> str:
    parts = [bus.leg_txt(lg, late.get((lg["route"], lg["dep"]), 0)) for lg in its]
    if len(its) == 2:
        wait = its[1]["dep"] - (its[0]["arr"] + late.get((its[0]["route"], its[0]["dep"]), 0))
        parts.insert(1, f"wait {wait} min at the interchange")
    return " -> ".join(parts) + f"; final arrival {gt.hhmm(arr)}"


def journey(bus: Bus):
    m = re.search(r"legs?:\s*([^.]+?)\.(?:\s|$)", bus.q.context, re.I)
    labels = [x.strip() for x in re.split(r"→|->", m.group(1))]
    a, b, c = (bus.group(x) for x in (labels[0], labels[1], labels[-1])) if len(labels) >= 3 else \
        (bus.group(labels[0]), set(), bus.group(labels[-1]))
    R, tr, T = bus.R, bus.transfer, bus.times()
    R.fact(f"Service day {bus.day_txt()}; interchange group {sorted(b)}; minimum transfer {tr} min (onward departure "
           f">= arrival + {tr}); all stop_times have pickup_type/drop_off_type 0, so no boarding restrictions apply.")
    late = {}
    lm = re.search(r"(\d{1,2}:\d{2}) (n\d+\w?)\b.*?\b(\w+) minutes? late", bus.qt)
    if lm:
        late[(lm.group(2).upper(), gt.mins(lm.group(1)))] = num(lm.group(3))
    deadline = re.search(r"by (\d{1,2}:\d{2})", bus.qt)
    if len(T) >= 2 and has(bus.qt, r"reach|arriv") and has(bus.qt, r"leav|depart") and not lm:
        rs = bus.routes()
        l1 = next((x for x in gt.legs(bus.feeds, a, b, bus.day) if x["arr"] == T[0] and (not rs or x["route"] == rs[0])), None)
        l2 = next((x for x in gt.legs(bus.feeds, b, c, bus.day) if x["dep"] == T[1] and (len(rs) < 2 or x["route"] == rs[1])), None)
        if l1 and l2:
            gap = l2["dep"] - l1["arr"]
            ok = gap >= tr
            R.fact(f"Arriving leg: {bus.leg_txt(l1)}. Onward leg: {bus.leg_txt(l2)}.")
            R.fact(f"Verdict: {'Yes' if ok else 'No'}. The gap is {gap} min, {'meeting' if ok else 'below'} the "
                   f"{tr}-minute minimum transfer, so this connection {'is' if ok else 'is not'} valid.")
            t0 = l1["dep"]
            its = gt.plan(bus.feeds, a, b, c, bus.day, t0, tr)
            nxt = next((it for it in its if it[1][0]["trip"] == l1["trip"]), None)
            if nxt:
                R.fact("Valid onward option from that same arrival: " + _it_txt(bus, nxt[0], nxt[1], {}))
            R.answer(f"{'Yes' if ok else 'No'}. The {l1['route']} (trip {l1['trip']}) reaches {nice(l1['d_name'])} "
                     f"({l1['d_stop']}) at {gt.hhmm(l1['arr'])} and the {l2['route']} (trip {l2['trip']}) leaves "
                     f"{nice(l2['o_name'])} ({l2['o_stop']}) at {gt.hhmm(l2['dep'])}, a {gap}-minute gap, "
                     f"{'which meets' if ok else 'below'} the {tr}-minute minimum transfer.")
            if not ok and nxt and len(nxt[1]) == 2:
                l3 = nxt[1][1]
                R.answer(f"From that arrival the next valid onward bus is the {gt.hhmm(l3['dep'])} {l3['route']}, which "
                         f"reaches {nice(l3['d_name'])} at {gt.hhmm(l3['arr'])}.")
            return
    if deadline or lm:
        dl = gt.mins(deadline.group(1)) if deadline else 10**6
        its = gt.plan(bus.feeds, a, b, c, bus.day, 0, tr, late)
        delayed = []
        for (rt, dep), mins in late.items():
            hit = [it for it in its if it[1][0]["route"] == rt and it[1][0]["dep"] == dep]
            for arr, lgs in hit[:1]:
                delayed.append((arr, lgs, mins))
                R.fact(f"With the delay, the {gt.hhmm(dep)} {rt}: " + _it_txt(bus, arr, lgs, late) +
                       f" -> {'meets' if arr <= dl else 'misses'} the {gt.hhmm(dl)} target.")
        ok = sorted([it for it in its if it[0] <= dl and not any((lg["route"], lg["dep"]) in late for lg in it[1])],
                    key=lambda it: -it[1][0]["dep"])
        if ok:
            R.fact(f"Verdict: Yes, arrival by {gt.hhmm(dl)} is still possible. Latest-leaving valid connection: "
                   + _it_txt(bus, ok[0][0], ok[0][1], late))
            if deadline and len(delayed) == 1 and delayed[0][0] > dl and len(delayed[0][1]) == 2:
                arr, lgs, mins = delayed[0]
                d1 = lgs[0]
                R.answer(f"Yes, you can still reach {nice(ok[0][1][-1]['d_name'])} by {gt.hhmm(dl)}.")
                lost = [x for x in gt.legs(bus.feeds, b, c, bus.day)
                        if d1["arr"] + tr <= x["dep"] < d1["arr"] + mins + tr]
                miss = (f"it would miss the {gt.hhmm(lost[0]['dep'])} {lost[0]['route']} and " if lost else "")
                R.answer(f"The delayed {gt.hhmm(d1['dep'])} {d1['route']} would reach {nice(d1['d_name'])} at "
                         f"{gt.hhmm(d1['arr'] + mins)} instead of {gt.hhmm(d1['arr'])}, so under the {tr}-minute "
                         f"transfer rule {miss}could only connect to the {gt.hhmm(lgs[1]['dep'])} {lgs[1]['route']}, "
                         f"arriving {nice(lgs[1]['d_name'])} at {gt.hhmm(arr)}.")
                R.answer(f"Instead use {it_plain(ok[0][1], late)}.")
        else:
            R.fact(f"Verdict: No itinerary reaches the destination by {gt.hhmm(dl)} under the rules.")
            if deadline and delayed:
                arr, lgs, mins = delayed[0]
                R.answer(f"No. With the delay, the best connection using {it_plain(lgs, late)} arrives only at "
                         f"{gt.hhmm(arr)}, and no other itinerary under the {tr}-minute transfer rule arrives by "
                         f"{gt.hhmm(dl)}.")
        return
    t0 = T[0] if T else 0
    its = gt.plan(bus.feeds, a, b, c, bus.day, t0, tr)
    if not its:
        R.fact(f"No itinerary found departing at or after {gt.hhmm(t0)}.")
        return
    best = [it for it in its if it[0] == its[0][0]]
    seen = set()
    for arr, lgs in best:
        k = tuple(lg["trip"] for lg in lgs)
        if k not in seen:
            seen.add(k)
            R.fact(("Earliest itinerary" if len(seen) == 1 else "Tied alternative (same arrival)") +
                   f" leaving at or after {gt.hhmm(t0)}: " + _it_txt(bus, arr, lgs, {}))
    l1 = best[0][1][0]
    missed = []
    if len(best[0][1]) == 2:
        missed = [x for x in gt.legs(bus.feeds, b, c, bus.day) if l1["arr"] <= x["dep"] < l1["arr"] + tr]
        for x in missed:
            R.fact(f"Not usable: {x['route']} {gt.hhmm(x['dep'])} from {x['o_name']} leaves only "
                   f"{x['dep'] - l1['arr']} min after the {gt.hhmm(l1['arr'])} arrival (< {tr} min) "
                   f"[{bus.leg_ev(x)}].")
    uniq, keys = [], set()
    for arr, lgs in best:
        k = tuple(lg["trip"] for lg in lgs)
        if k not in keys:
            keys.add(k)
            uniq.append(lgs)
    dest = nice(uniq[0][-1]["d_name"])
    R.answer(f"Leaving at or after {gt.hhmm(t0)} on {bus.day_txt()}, the earliest scheduled arrival at {dest} is "
             f"{gt.hhmm(best[0][0])}: take {it_plain(uniq[0], {})}.")
    for lgs in uniq[1:3]:
        if len(lgs) == 2 and len(uniq[0]) == 2 and lgs[1]["trip"] == uniq[0][1]["trip"]:
            R.answer(f"Equally, you can take {leg_plain(lgs[0])} and connect to the same "
                     f"{gt.hhmm(lgs[1]['dep'])} {lgs[1]['route']}.")
        else:
            R.answer(f"Equally, you can take {it_plain(lgs, {})}, which gives the same arrival.")
    if missed:
        R.answer(f"The {' and '.join(sorted({x['route'] for x in missed}))} departing at "
                 f"{', '.join(sorted({gt.hhmm(x['dep']) for x in missed}))} leave only "
                 f"{missed[0]['dep'] - l1['arr']} minutes after the {gt.hhmm(l1['arr'])} arrival, so they break the "
                 f"{tr}-minute transfer rule.")
    first = sorted({lg["dep"] for lg in gt.legs(bus.feeds, a, b | c, bus.day) if lg["dep"] >= t0})[:3]
    R.note(f"First departures from the origin group at or after {gt.hhmm(t0)}: {', '.join(gt.hhmm(x) for x in first)}.")


def direct(bus: Bus):
    pl = bus.places(bus.q.question)
    o, d = pl[0], pl[-1]
    rs, T = set(bus.routes()), bus.times()
    t0 = T[0] if T else 0
    ls = [x for x in gt.legs(bus.feeds, o, d, bus.day, rs or None) if x["dep"] >= t0]
    if not ls:
        bus.R.fact(f"No direct {'/'.join(sorted(rs))} departure from {sorted(o)} to {sorted(d)} at or after {gt.hhmm(t0)}.")
        return
    best = min(x["arr"] for x in ls)
    for r in sorted(rs or {x["route"] for x in ls}):
        x = next((x for x in ls if x["route"] == r), None)
        if x:
            bus.R.fact(f"First {r} at or after {gt.hhmm(t0)}: " + bus.leg_txt(x) + f" (ride {x['arr'] - x['dep']} min).")
    win = [x for x in ls if x["arr"] == best]
    if len({x["dep"] for x in win}) == 1:
        if len(win) > 1:
            bus.R.answer(f"Take the {gt.hhmm(win[0]['dep'])} departure: " + " and ".join(
                f"the {x['route']} (from {x['o_stop']})" for x in win) + f" both leave {nice(win[0]['o_name'])} at "
                f"{gt.hhmm(win[0]['dep'])} and reach {nice(win[0]['d_name'])} at {gt.hhmm(best)}, so they tie.")
        else:
            bus.R.answer(f"Take {leg_plain(win[0])}, the earliest arrival among the direct "
                         f"{' and '.join(sorted(rs)) or 'buses'}.")
        for r in sorted(rs - {x["route"] for x in win}):
            x = next((x for x in ls if x["route"] == r), None)
            if x:
                bus.R.answer(f"The first {r} at or after {gt.hhmm(t0)} leaves at {gt.hhmm(x['dep'])} and arrives only "
                             f"at {gt.hhmm(x['arr'])}.")
    bus.R.fact(f"Earliest arrival {gt.hhmm(best)}: take the {gt.hhmm(win[0]['dep'])} departure ("
               + " or ".join(f"{x['route']}" for x in win) + ("; tied, both arrive at the same time" if len(win) > 1 else "")
               + f"), on {bus.day_txt()}.")


def window(bus: Bus):
    pl, rs, T = bus.places(bus.q.question), set(bus.routes()), bus.times()
    o = pl[0] if pl else set()
    lo, hi = (T + [0, 10**6])[:2]
    excl = has(bus.qt, r"not including|before|exclusive|up to, but")
    out = []
    for fname, path in bus.feeds.items():
        tt = gt.timetable(path)
        tt = tt[tt.service_id.isin(gt.active_services(gt.feed(path), bus.day)) & (not rs or tt.route_id.isin(rs))]
        last = tt.groupby("trip_id").seq.transform("max")
        dep = tt[tt.name.isin(o) & (tt.seq < last) & (tt.pickup_type != "1")]
        for _, r in dep.iterrows():
            if lo <= r.dep and (r.dep < hi if excl else r.dep <= hi):
                end = tt[(tt.trip_id == r.trip_id)].iloc[-1]
                out.append((r.dep, r.trip_id, r.route_id, r.stop_id, end["name"], fname, r.seq))
    out.sort()
    if not out:
        bus.R.fact("No matching departures in that window.")
        return
    dests = sorted({x[4] for x in out})
    times = ", ".join(gt.hhmm(x[0]) for x in out)
    tag = bus.ev(out[0][5], f"stop_times.txt, trip_id {out[0][1]} to {out[-1][1]}, stop_id {out[0][3]} departure_time",
                 f"{len(out)} departures: {times}" if len(times) <= 60
                 else f"{len(out)} departures {gt.hhmm(out[0][0])}-{gt.hhmm(out[-1][0])}")
    bus.R.fact(f"{len(out)} {'/'.join(sorted(rs))} departures from {sorted(o)} toward {', '.join(dests)} between "
               f"{gt.hhmm(lo)} and {'before ' if excl else ''}{gt.hhmm(hi)} on {bus.day_txt()}: "
               f"{', '.join(gt.hhmm(x[0]) for x in out)} [{tag}].")
    bus.R.note("Trips where this stop is the last stop (arrivals in the opposite direction) are excluded.")
    if o and rs:
        bus.R.answer(f"{len(out)} {'/'.join(sorted(rs))} departures toward {', '.join(nice(x) for x in dests)} leave "
                     f"{nice(sorted(o)[0])} from {gt.hhmm(lo)} "
                     f"{'up to, but not including,' if excl else 'up to and including'} {gt.hhmm(hi)} on "
                     f"{bus.day_txt()}: {', '.join(gt.hhmm(x[0]) for x in out)}.")


def first_last(bus: Bus):
    pl = bus.places(bus.q.question)
    o, d = pl[0], pl[-1]
    ls = gt.legs(bus.feeds, o, d, bus.day)
    if not ls:
        bus.R.fact(f"No scheduled trips from {sorted(o)} to {sorted(d)}.")
        return
    f, l = ls[0], ls[-1]
    bus.R.fact(f"First departure {sorted(o)} -> {sorted(d)}: {bus.leg_txt(f)}.")
    bus.R.fact(f"Last departure: {bus.leg_txt(l)}. {len(ls)} trips in that direction on {bus.day_txt()} "
               f"(routes {', '.join(sorted({x['route'] for x in ls}))}).")
    bus.R.note("Opposite-direction trips (toward the origin) are excluded: only trips that call at the origin before the "
               "destination are counted.")
    bus.R.answer(f"On {bus.day_txt()}, the first scheduled departure from {nice(f['o_name'])} to {nice(f['d_name'])} is "
                 f"{leg_plain(f)}, and the last is {leg_plain(l)}.")
    bus.R.answer(f"There are {len(ls)} trips in that direction; buses going the other way are excluded.")


def members(bus: Bus) -> str:
    out = []
    for n, p in bus.feeds.items():
        files = ", ".join(sorted(k + ".txt" for k in gt.feed(p)))
        fare = [k for k in gt.feed(p) if k.startswith("fare")]
        tag = bus.ev(n, "archive member list", f"{len(gt.feed(p))} members; fare files: {', '.join(fare) or 'none'}")
        out.append(f"{n} contains {files} [{tag}]")
    return "; ".join(out)
