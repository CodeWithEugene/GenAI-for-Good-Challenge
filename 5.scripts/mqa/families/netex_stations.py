"""SNCF Gares & Connexions station family: NeTEx accessibility XML editions plus station CSVs.

NeTEx: StopPlace id = <country>:<code>:LMO:<station GUID>:LOC (mostly FR:); equipment (Lift/Escalator/Travelator) sits in
StopPlace/equipmentPlaces/EquipmentPlace (own Centroid) with an XML status attribute. The station GUID is
Id_Gare in passenger-stations.csv and equipment-status.csv; equipment ids equal Id_equipement.
station-hours.csv keys on a 10-digit UIC (passenger-stations Code_UIC without the leading zeros).
"""
import json
import re

from ..core import DATA, Question, Retrieval, Sources, fmt, manifest, norm
from . import _netex_stations_data as D

XML_RE = re.compile(r"NeTEx_(\d{8})\.xml$")
CSVS = ("passenger-stations.csv", "equipment-status.csv", "station-hours.csv", "status-metadata.json")
DAYS = {"monday": "Lundi", "tuesday": "Mardi", "wednesday": "Mercredi", "thursday": "Jeudi",
        "friday": "Vendredi", "saturday": "Samedi", "sunday": "Dimanche"}
KIND = {"LiftEquipment": "lift", "EscalatorEquipment": "escalator", "TravelatorEquipment": "travelator"}
STATE = {"OK": "OK (fonctionnel, working)", "KO": "KO (non fonctionnel, not working)",
         "INCONNU": "INCONNU (état inconnu, unknown)"}


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return any(XML_RE.search(n) for n in S.names()) or any(S.has(n) for n in CSVS)


def _n(v, word):
    """Count with a correctly pluralised noun: (1, 'removal') -> '1 removal'."""
    return f"{v:,} {word}{'' if v == 1 else 's'}"


def _path(S, name):
    """Listed source first; otherwise the family file of that name from the manifest (guides/metadata)."""
    if S.has(name):
        return S.sid(name), S.path(name)
    for sid, r in manifest().items():
        if r["Original_File"] == name:
            return sid, DATA / r["File"]
    return None, None


def _editions(S):
    return sorted((XML_RE.search(n).group(1), n) for n in S.names() if XML_RE.search(n))


def _main_edition(q, S):
    eds = _editions(S)
    m = re.search(r"use xml edition (\d{8})", norm(q.context))
    if m and any(e == m.group(1) for e, _ in eds):
        return next(n for e, n in eds if e == m.group(1))
    if m and not eds:
        return f"NeTEx_{m.group(1)}.xml"
    return eds[-1][1] if eds else None


def _find_name(text, names):
    """Longest name occurring in text as a whole phrase."""
    t, best = norm(text), None
    for n in names:
        if n and re.search(r"(?<!\w)" + re.escape(norm(n)) + r"(?!\w)", t) and (best is None or len(n) > len(best)):
            best = n
    return best


def _status_rows(S):
    sid, p = _path(S, "equipment-status.csv")
    return (sid, {r["Id_equipement"]: r for r in D.equipment_status(p)}) if p else (None, {})


def _metadata_notes(S, R):
    sid, p = _path(S, "status-metadata.json")
    if not p:
        return None
    meta = json.loads(p.read_text(encoding="utf-8"))
    m = meta["metas"]["default"]
    desc = re.sub(r"<[^>]+>", " ", m["description"]).replace("\xa0", " ")
    states = re.search(r"OK\s*:.*?état inconnu", desc, re.I)
    tag = R.ev(sid, "metas.default.description", "OK = fonctionnel, KO = non fonctionnel, Inconnu = état inconnu"
               + ("; state updated every hour, not contractual for availability" if "toutes les heures" in desc else ""))
    R.note(f"status-metadata.json defines Etat de fonctionnement: {states.group() if states else 'see description'}; "
           "the state is computed from technical parameters reported by the equipment and maintenance updates, "
           "is updated every hour and is not contractual for availability [" + tag + "]. "
           f"Dataset '{m['title']}', data_processed {m['data_processed']}, update_frequency {m['update_frequency']}.")
    return tag


def _state_def(S, state):
    """Definition of an Etat de fonctionnement code in status-metadata.json ('KO' -> 'non fonctionnel'), else None."""
    m = re.search(rf"\b{re.escape(state)}\s*:\s*(\w+(?:\s+\w+)?)", _meta_desc(S), re.I) if state else None
    return m.group(1) if m else None


def _meta_desc(S):
    """Plain-text dataset description of status-metadata.json ('' when the file is absent)."""
    _, p = _path(S, "status-metadata.json")
    if not p:
        return ""
    desc = json.loads(p.read_text(encoding="utf-8"))["metas"]["default"]["description"]
    return re.sub(r"<[^>]+>", " ", desc).replace("\xa0", " ")


def _equip_line(e, xml_sid, R, st_sid, rows, centre=None, cite_all=True):
    """One equipment item; cite_all=False registers evidence only for items not OK in the status CSV."""
    r = rows.get(e["id"])
    bad = not r or r["Etat de fonctionnement"] != "OK"
    s = f"{e['type']} '{e['name']}' (location: {e['desc']}; id {e['id']}): XML status=\"{e['status']}\""
    if cite_all:
        s += " [" + R.ev(xml_sid, f"{KIND[e['type']].title()}Equipment id={e['id']} (line {e['line']})",
                         f"{e['name']}: status={e['status']}") + "]"
    if r:
        ct = R.ev(st_sid, f"Id_equipement={e['id']} (line {r['_line']}), Etat de fonctionnement",
                  f"{e['name']}: {r['Etat de fonctionnement']}") if cite_all or bad else None
        s += f"; equipment-status.csv state {STATE.get(r['Etat de fonctionnement'], r['Etat de fonctionnement'])}"
        s += f" [{ct}]" if ct else ""
    elif st_sid:
        s += "; not listed in equipment-status.csv"
    if centre and e["lat"] is not None:
        s += f"; {fmt(D.geodesic_m(centre[1], centre[0], e['lat'], e['lon']))} m from the StopPlace centroid"
    elif centre:
        s += "; no coordinates"
    return s


def _voies(text):
    """Track/platform tokens named in an equipment location ('Voies 52 et 54 / ...' -> {'52', '54'})."""
    out = set()
    for m in re.finditer(r"\b(?:voies?|quais?)\s+((?:\d{1,3}|[A-Z])\b(?:\s*(?:,|et|-)\s*(?:\d{1,3}|[A-Z])\b)*)", text or "", re.I):
        out |= set(re.findall(r"\b(\d{1,3}|[A-Z])\b", m.group(1)))
    return out


def station_coverage(q, S, R, xml_name):
    xml_sid, n = S.sid(xml_name), D.netex(S.path(xml_name))
    st_sid, p = _path(S, "passenger-stations.csv")
    rows = D.stations(p)
    ids = [r["Id_Gare"] for r in rows]
    cs, xs = set(ids), set(n["stops"])
    dups = len(ids) - len(cs)
    shared, c_only, x_only = cs & xs, sorted(cs - xs), sorted(xs - cs)
    t1 = R.ev(st_sid, f"column Id_Gare, rows 2-{rows[-1]['_line']}", f"{len(rows)} station rows, {len(cs)} distinct Id_Gare")
    t2 = R.ev(xml_sid, "StopPlace elements (station GUID embedded in @id, e.g. "
              f"{next(iter(n['stops'].values()))['id']})", f"{len(xs)} StopPlaces")
    verdict = "Yes" if not c_only and not x_only and not dups else "No"
    R.fact(f"{verdict}, the passenger-station CSV is {'' if verdict == 'Yes' else 'not '}a complete one-to-one copy of "
           f"{xml_name}'s StopPlaces. Matching Id_Gare to the StopPlace GUID: {len(shared):,} GUIDs shared, "
           f"{len(c_only):,} only in the CSV, {len(x_only):,} only in the XML "
           f"(CSV {len(rows):,} rows / {len(cs):,} distinct GUIDs, {dups} duplicates [{t1}]; XML {len(xs):,} StopPlaces [{t2}]); "
           f"{len(c_only) + len(x_only):,} GUIDs occur on only one side.")
    if x_only:
        lst = "; ".join(f"{n['stops'][g]['name']} ({n['stops'][g]['id']})" for g in x_only[:12])
        tx = R.ev(xml_sid, "StopPlace ids " + "; ".join(f"{n['stops'][g]['id']} (line {n['stops'][g]['line']})" for g in x_only),
                  f"{_n(len(x_only), 'StopPlace')} whose GUID is not an Id_Gare in passenger-stations.csv: "
                  + ", ".join(n["stops"][g]["name"] for g in x_only))
        R.fact(f"StopPlaces in the XML with no passenger-stations.csv row [{tx}]: {lst}.")
    if c_only:
        cr = [r for r in rows if r["Id_Gare"] in set(c_only)]
        tc = R.ev(st_sid, "Id_Gare " + "; ".join(f"{r['Id_Gare']} (line {r['_line']})" for r in cr),
                  f"{_n(len(c_only), 'Id_Gare value')} matching no StopPlace GUID in {xml_name}")
        R.fact(f"CSV stations absent from the XML [{tc}]: " + "; ".join(
            f"{r['Nom_Gare']} ({r['Id_Gare']}, line {r['_line']})" for r in cr[:12]))
    if shared and not dups:
        R.note("Among the shared GUIDs the match is one-to-one (each GUID appears once on each side); the gap is coverage, "
               "so the CSV is a subset of the XML station list, not a full copy.")
    if dups:
        return  # duplicate CSV keys need a judgement the template does not make; leave to the model
    R.answer(f"{verdict}. Matching passenger-stations.csv Id_Gare to the station GUID inside each StopPlace id of {xml_name}, "
             f"{len(shared):,} GUIDs are shared, {len(c_only):,} occur only in the CSV and {len(x_only):,} occur only in the "
             f"XML ({len(rows):,} CSV rows versus {len(xs):,} StopPlaces), so {len(c_only) + len(x_only):,} GUIDs are on one "
             "side only.")
    if verdict == "No":
        gap = []
        if x_only:
            names = ", ".join(n["stops"][g]["name"] for g in x_only) if len(x_only) <= 10 else ""
            gap.append(f"lacks {len(x_only):,} XML StopPlaces" + (f" ({names})" if names else ""))
        if c_only:
            gap.append(f"has {len(c_only):,} stations that are not StopPlaces in the XML")
        R.answer(f"The shared GUIDs match one-to-one, but the CSV {' and '.join(gap)}, so it is "
                 + ("a subset of the XML's StopPlaces, not a complete copy." if not c_only else "not a complete copy."))


def equipment_diff(q, S, R):
    (e_old, n_old), (e_new, n_new) = _editions(S)[0], _editions(S)[-1]
    a, b = D.netex(S.path(n_old)), D.netex(S.path(n_new))
    A, B = set(a["equip"]), set(b["equip"])
    added, gone = sorted(B - A), sorted(A - B)
    to, tn = (R.ev(S.sid(n), "placeEquipments (Lift/Escalator/TravelatorEquipment @id)", f"{len(x['equip']):,} equipment ids")
              for n, x in ((n_old, a), (n_new, b)))
    R.fact(f"Equipment ids: {n_old} has {len(A):,} [{to}], {n_new} has {len(B):,} [{tn}]. Added (in {e_new} only): "
           f"{len(added)}; disappeared (in {e_old} only): {len(gone)}; present in both: {len(A & B):,}. "
           f"Net change = {len(added)} - {len(gone)} = {len(B) - len(A):+d}; gross id turnover = {len(added) + len(gone)}.")
    renamed = [i for i in A & B if (a["equip"][i]["name"], a["equip"][i]["desc"]) != (b["equip"][i]["name"], b["equip"][i]["desc"])]
    if renamed:
        R.fact(f"{len(renamed)} ids present in both editions changed name or location text (same id, not new equipment).")
    R.note(f"A net change of {len(B) - len(A):+d} hides {_n(len(added), 'addition')} and {_n(len(gone), 'removal')}. An id entering the "
           "file shows it was added to the published inventory; the XML carries no installation or commissioning date, "
           "so these counts are inventory ids, not proof of newly built installations.")
    R.answer(f"Between {n_old} ({len(A):,} equipment IDs) and {n_new} ({len(B):,}), {len(added):,} equipment "
             f"ID{' was' if len(added) == 1 else 's were'} added and {len(gone):,} disappeared, so the net change is "
             f"{len(B) - len(A):+,d} while {_n(len(added) + len(gone), 'ID')} differ{'s' if len(added) + len(gone) == 1 else ''} "
             "between the editions.")
    for label, ids, src, n_in, n_out in (("added", added, b, n_new, n_old), ("disappeared", gone, a, n_old, n_new)):
        if not ids:
            continue
        eq = [src["equip"][i] for i in ids]
        tag = R.ev(S.sid(n_in), "; ".join(f"{e['type']} id={e['id']} (line {e['line']}, StopPlace {e['stop_name']})" for e in eq),
                   f"{_n(len(ids), 'equipment id')} present in {n_in} and absent from {n_out}")
        R.fact(f"{label.title()} ids [{tag}]: " + "; ".join(
            f"{KIND[e['type']]} '{e['name']}' at {e['stop_name']} ({e['id']})" for e in eq))
        groups, kinds = {}, {}
        for e in eq:
            kinds[KIND[e["type"]]] = kinds.get(KIND[e["type"]], 0) + 1
            groups.setdefault(e["stop_name"], []).append(
                KIND[e["type"]] + (f" '{e['name']}'," if len(ids) <= 3 else "") + f" {e['id']}")
        # shortcut: above 20 ids the answer gives counts by type only (the evidence line still locates every id)
        R.answer(f"The {_n(len(ids), label + ' ID')}, by station: " + "; ".join(f"{s} ({', '.join(v)})" for s, v in groups.items())
                 + "." if len(ids) <= 20 else
                 f"The {len(ids):,} {label} IDs are " + ", ".join(_n(v, k) for k, v in kinds.items()) + ".")
    R.answer(f"The {len(B) - len(A):+,d} is a net count of inventory IDs, not a number of installations: it hides "
             f"{_n(len(added), 'addition')} and {_n(len(gone), 'removal')}, and the XML carries no installation date, so an ID "
             "appearing in the newer file does not prove newly built equipment.")


def equipment_check(q, S, R, xml_name, station):
    xml_sid, n = S.sid(xml_name), D.netex(S.path(xml_name))
    st_sid, rows = _status_rows(S)
    quoted = re.findall(r"[“\"‘']([^”\"’']{4,})[”\"’']", q.question)
    pool = [n["equip"][i] for i in n["stops"][station]["equip"]] if station else list(n["equip"].values())
    hits = [e for e in pool if any(norm(e["name"]) == norm(x) or e["id"] in q.question for x in quoted)] or \
           [e for e in pool if e["id"] in q.question]
    statuses = {}
    for e in n["equip"].values():
        statuses[e["status"]] = statuses.get(e["status"], 0) + 1
    for e in hits:
        r = rows.get(e["id"])
        working = r and r["Etat de fonctionnement"] == "OK"
        R.fact(("Yes" if working else "No") + f", not on the XML flag alone: at {e['stop_name']}, "
               + _equip_line(e, xml_sid, R, st_sid, rows)
               + (". Only the CSV operating state says whether it works." if not working else "."))
    sm = ", ".join(f'status="{k}" on {v:,}' for k, v in statuses.items())
    ts = R.ev(xml_sid, "status attribute of every Lift/Escalator/TravelatorEquipment element",
              f"{sm} of {len(n['equip']):,} equipment items")
    R.fact(f"In {xml_name} (published {n['timestamp']}) every equipment status attribute counts as: {sm} of "
           f"{len(n['equip']):,} items [{ts}], so 'active' marks an inventoried item, not a live working state.")
    _metadata_notes(S, R)
    if len(hits) != 1 or not rows.get(hits[0]["id"]):
        return
    e = hits[0]
    state = rows[e["id"]]["Etat de fonctionnement"]
    gloss = {"OK": "working", "KO": "not working", "INCONNU": "unknown"}.get(state.upper(), state)
    meaning = _state_def(S, state)
    xml_cnt = statuses.get(e["status"], 0)
    flag = (f"every one of the {len(n['equip']):,} equipment items in that file is \"{e['status']}\", so the flag marks an "
            "inventoried item rather than a working state" if xml_cnt == len(n["equip"]) else
            f"{xml_cnt:,} of the {len(n['equip']):,} items in that file carry the same flag, which is an inventory "
            "attribute rather than the operating state")
    R.answer(f"{'No' if state.upper() != 'OK' else 'Not on its own'}. {e['stop_name']}'s {KIND[e['type']]} \"{e['name']}\" "
             f"({e['desc']}) carries status=\"{e['status']}\" in {xml_name}, but {flag}.")
    R.answer(f"The supplied equipment-status.csv gives this {KIND[e['type']]} (id {e['id']}, {e['stop_name']}) the state {state}"
             + (f", which status-metadata.json defines as \"{meaning}\" ({gloss})" if meaning else f" ({gloss})")
             + (f", so it should not be recommended as a working {KIND[e['type']]} in the frozen snapshot."
                if state.upper() != "OK" else
                f", so the snapshot does support it as working, on the strength of the CSV state rather than the XML flag.")
             + (" The metadata adds that this state is updated every hour and is not contractual for availability."
                if "toutes les heures" in _meta_desc(S) and "pas contractuel" in _meta_desc(S) else ""))


def station_access(q, S, R, xml_name, station):
    xml_sid, n = S.sid(xml_name), D.netex(S.path(xml_name))
    st = n["stops"][station]
    st_sid, rows = _status_rows(S)
    acc = st["access"]
    ta = R.ev(xml_sid, f"StopPlace {st['id']} AccessibilityAssessment (line {st['line']})",
              f"WheelchairAccess={acc.get('WheelchairAccess')}, StepFreeAccess={acc.get('StepFreeAccess')}, "
              f"MobilityImpairedAccess={acc.get('MobilityImpairedAccess')}")
    R.fact(f"{st['name']} StopPlace: WheelchairAccess={acc.get('WheelchairAccess')}, StepFreeAccess={acc.get('StepFreeAccess')}, "
           f"MobilityImpairedAccess={acc.get('MobilityImpairedAccess')} [{ta}]; a station-level flag, not a per-route check.")
    eq = [n["equip"][i] for i in st["equip"]]
    lifts = [e for e in eq if e["type"] == "LiftEquipment"]
    ko = [e for e in lifts if rows.get(e["id"], {}).get("Etat de fonctionnement") != "OK"]
    same = [qq for qq in st["quays"] if (qq["lon"], qq["lat"]) == (st["lon"], st["lat"])]
    links = sorted(t for t in n["tags"] if re.search(r"PathLink|NavigationPath|AccessSpace|PathJunction", t, re.I))
    tl = R.ev(xml_sid, f"StopPlace {st['id']} equipmentPlaces: LiftEquipment ids "
              + ", ".join(f"{e['id']} (line {e['line']})" for e in lifts),
              f"{_n(len(lifts), 'lift')} among {_n(len(eq), 'equipment item')}: " + ", ".join(e["name"] for e in lifts))
    tp = R.ev(xml_sid, "element names used anywhere in the file",
              f"{_n(len(links), 'path-link or access-space element type')} (PathLink, NavigationPath, AccessSpace, "
              f"PathJunction) among the file's {len(n['tags'])} element types" + (f": {', '.join(links)}" if links else ""))
    reasons = ([f"{len(ko)} of its {len(lifts)} lifts are not OK in equipment-status.csv ("
                + " and ".join(f"{e['name']} [{e['desc']}]" for e in ko) + ")"] if ko else []) + \
              ([f"{len(same)} of {len(st['quays'])} quays carry the station centroid as their coordinates"] if same else []) + \
              ([] if links else ["the XML publishes no path links between lifts and quays"])
    R.fact(("No, an end-to-end working step-free route to each quay cannot be promised: " + "; ".join(reasons) + "."
            if reasons else "The sources show no blocking lift state or geometry gap for this station."))
    R.fact(f"{len(lifts)} lifts at {st['name']} [{tl}] ({len(ko)} not OK in equipment-status.csv):\n  " + "\n  ".join(
        _equip_line(e, xml_sid, R, st_sid, rows, (st["lon"], st["lat"]), cite_all=False) for e in lifts))
    others = [e for e in eq if e["type"] != "LiftEquipment"]
    if others:
        oko = sum(1 for e in others if rows.get(e["id"], {}).get("Etat de fonctionnement") != "OK")
        R.fact(f"Also {len(others)} escalators/travelators ({oko} not OK); escalators are not step-free for wheelchairs.")
    if st["quays"]:
        descs = sorted({qq["desc"] for qq in same if qq["desc"]})
        tq = R.ev(xml_sid, f"Quay elements of {st['id']} (lines {st['quays'][0]['line']}-{st['quays'][-1]['line']}), "
                  "Centroid and Description",
                  f"{len(same)} of {len(st['quays'])} quay centroids = station centroid ({st['lat']}, {st['lon']})"
                  + (f"; Description: {descs[0]}" if descs else ""))
        R.fact(f"{len(st['quays'])} quays ({', '.join(qq['name'] for qq in st['quays'])}); {len(same)} of them have exactly "
               f"the StopPlace centroid as coordinates" + (f", Description: '{descs[0]}'" if descs else "")
               + f" [{tq}]. Quay geometry therefore cannot show which lift reaches which quay.")
        for qq in st["quays"]:
            tok = re.findall(r"\b(\d{1,3}|[A-Z])\b", qq["code"] or qq["name"] or "")
            serving = [e for e in lifts if tok and tok[-1] in _voies(e["desc"])]
            if serving:
                R.fact(f"{qq['name']}: lifts whose location text names it: " + "; ".join(
                    f"{e['name']} = {rows.get(e['id'], {}).get('Etat de fonctionnement', 'not in CSV')}" for e in serving))
    R.note("The NeTEx file holds only StopPlace, Quay and EquipmentPlace data: "
           + (f"path elements present: {links}." if links else "no SitePathLink, NavigationPath or AccessSpace elements, so "
              "no lift-to-quay route connectivity is published.")
           + f" [{tp}]" + " The equipment-status state is an hourly, non-contractual snapshot.")
    _metadata_notes(S, R)
    if not reasons or not st["quays"]:
        return
    R.answer(f"No. {st['name']}'s WheelchairAccess={acc.get('WheelchairAccess')} (with StepFreeAccess="
             f"{acc.get('StepFreeAccess')} and MobilityImpairedAccess={acc.get('MobilityImpairedAccess')}) in {xml_name} is a "
             "single station-level flag, not a check of each route.")
    if ko:
        states = {e["id"]: rows.get(e["id"], {}).get("Etat de fonctionnement", "missing") for e in ko}
        R.answer(f"In the supplied equipment-status.csv, {len(ko)} of the station's {len(lifts)} lifts are not working: "
                 + " and ".join(f"{e['name']} ({e['desc']}, state {states[e['id']]})" for e in ko) + ".")
    geo = []
    if same:
        descs = sorted({qq["desc"] for qq in same if qq["desc"]})
        geo.append(f"{'all' if len(same) == len(st['quays']) else f'{len(same)} of the'} {len(st['quays'])} quays ("
                   + ", ".join(qq["name"] for qq in st["quays"]) + ") carry exactly the StopPlace centroid as their "
                   "coordinates" + (f" (\"{descs[0]}\")" if descs else ""))
    if not links:
        geo.append("the XML publishes no path links between lifts and quays")
    if geo:
        R.answer(f"The geometry cannot close the gap, because {' and '.join(geo)}, so no source shows a working lift "
                 "reaching each quay.")


def proximity(q, S, R, xml_name, station, radius):
    xml_sid, n = S.sid(xml_name), D.netex(S.path(xml_name))
    st = n["stops"][station]
    st_sid, rows = _status_rows(S)
    near, nocoord = [], 0
    for e in n["equip"].values():
        if e["lat"] is None:
            nocoord += 1
            continue
        d = D.geodesic_m(st["lat"], st["lon"], e["lat"], e["lon"])
        if d <= radius:
            near.append((d, e))
    near.sort(key=lambda x: x[0])
    R.fact(f"{len(near)} equipment items within {fmt(radius, 0) if radius == int(radius) else radius} m (boundary included) of "
           f"{st['name']} centroid ({st['lat']}, {st['lon']}), WGS84 ellipsoidal distance; {nocoord} items without coordinates "
           "omitted:\n  " + "\n  ".join(f"{fmt(d)} m: " + _equip_line(e, xml_sid, R, st_sid, rows, cite_all=False)
                                     for d, e in near[:25]))
    states = {}
    for _, e in near:
        k = rows.get(e["id"], {}).get("Etat de fonctionnement", "not in CSV")
        states[k] = states.get(k, 0) + 1
    tag = R.ev(xml_sid, f"StopPlace {st['id']} Centroid and EquipmentPlace Centroids", f"{len(near)} items within {radius:g} m")
    R.fact(f"Equipment-status states of those {len(near)} items: {states} [{tag}].")
    if len(near) <= 10:
        R.answer(f"{len(near)} equipment item{'' if len(near) == 1 else 's'} lie within {radius:g} m of {st['name']}'s "
                 f"StopPlace centroid in {xml_name} (WGS84 ellipsoidal distance, boundary included; {nocoord} items without "
                 "coordinates omitted)" + (": " + "; ".join(
                     f"{KIND[e['type']]} '{e['name']}' at {fmt(d)} m, state "
                     f"{rows.get(e['id'], {}).get('Etat de fonctionnement', 'not in equipment-status.csv')}"
                     for d, e in near) if near else "") + ".")


def hours_compare(q, S, R):
    sid, p = _path(S, "station-hours.csv")
    rows = D.hours(p)
    name = _find_name(q.question, {r["Gare"] for r in rows})
    if not name:
        return False
    t = norm(q.question)
    days = [fr for en, fr in DAYS.items() if en in t] or sorted({r["Jour de la semaine"] for r in rows if r["Gare"] == name})
    cols = ("Horaire en jour normal", "Horaire en jour férié")
    composed = []
    for day in days:
        rs = [r for r in rows if r["Gare"] == name and r["Jour de la semaine"] == day]
        if not rs:
            continue
        lines = ", ".join(str(r["_line"]) for r in rs)
        res = {}
        for c in cols:
            iv = [x for r in rs for x in D.intervals(r[c])]
            raw = " / ".join(r[c] or "(blank)" for r in rs)
            res[c] = (iv, D.union_minutes(iv), raw)
        tag = R.ev(sid, f"Gare={name}, UIC {rs[0]['UIC']}, Jour={day} (line {lines}), columns {cols[0]} and {cols[1]}",
                   f"{day}: normal {res[cols[0]][2]}, holiday {res[cols[1]][2]}")
        parts = []
        for c in cols:
            iv, m, raw = res[c]
            span = f"opens {min(s for s, _ in iv) // 60:02d}:{min(s for s, _ in iv) % 60:02d}, closes " \
                   f"{(max(e for _, e in iv) % 1440) // 60:02d}:{max(e for _, e in iv) % 60:02d}; " if iv else ""
            parts.append(f"{'normal day' if c == cols[0] else 'public holiday'} {raw}: {span}open {m // 60} h {m % 60:02d} min "
                         f"= {m} min = {fmt(m / 60)} h")
        diff = res[cols[1]][1] - res[cols[0]][1]
        R.fact(f"{name}, {day} [{tag}]: " + "; ".join(parts) + f". Holiday minus normal = {diff:+d} min = {fmt(diff / 60)} h "
               f"({'longer' if diff > 0 else 'shorter' if diff < 0 else 'same length'} on the holiday).")
        ans = _hours_answer(q, name, day, res, cols)
        if ans:
            composed.append(ans)
        a, b = res[cols[0]][0], res[cols[1]][0]
        if a and b:
            open_shift, close_shift = min(s for s, _ in b) - min(s for s, _ in a), max(e for _, e in b) - max(e for _, e in a)
            R.fact(f"On the holiday it opens {abs(open_shift)} min {'later' if open_shift > 0 else 'earlier'} and closes "
                   f"{abs(close_shift)} min {'later' if close_shift > 0 else 'earlier'}, so a later closing time "
                   f"{'does not' if diff <= 0 else 'does'} mean longer opening.")
    R.note("Interval length is the union of all listed intervals for that station and day (closing minus opening, "
           "minutes); 'Fermé' means closed. Horaire en jour férié gives the hours when a public holiday falls on that weekday.")
    if len(days) == 1 and len(composed) == 1:
        for s in composed[0]:
            R.answer(s)
    return True


def _hm(m):
    return f"{m // 60} h {m % 60:02d} min"


def _hours_answer(q, name, day, res, cols):
    """Answer sentences comparing normal-day and holiday hours for one station/day, or None if incomplete."""
    (a, ma, ra), (b, mb, rb) = res[cols[0]], res[cols[1]]
    if not a or not b:
        return None
    en = next((k for k, v in DAYS.items() if v == day), day).capitalize()
    diff = mb - ma
    out = []
    lead = ""
    if re.search(r"open(ed)? longer|longer", norm(q.question)):
        lead = "Yes. " if diff > 0 else "No. "
    out.append(f"{lead}On a normal {en}, {name} is open {ra}, i.e. {_hm(ma)} ({ma} min, {fmt(ma / 60)} h), while on a public-holiday "
               f"{en} it is open {rb}, i.e. {_hm(mb)} ({mb} min, {fmt(mb / 60)} h).")
    o, c = min(s for s, _ in b) - min(s for s, _ in a), max(e for _, e in b) - max(e for _, e in a)
    shifts = []
    if c:
        shifts.append(f"closes {_hm(abs(c))} {'later' if c > 0 else 'earlier'}")
    if o:
        shifts.append(f"opens {_hm(abs(o))} {'later' if o > 0 else 'earlier'}")
    verdict = (f"the holiday opening is {_hm(abs(diff))} ({abs(diff)} minutes, {fmt(abs(diff) / 60)} h) "
               f"{'longer' if diff > 0 else 'shorter'}" if diff else "both days are open for the same length of time")
    out.append((f"On the holiday it {' but '.join(shifts)}, so " if shifts else "So ") + verdict + ".")
    return out


def overview(q, S, R, xml_name):
    if xml_name and S.has(xml_name):
        n = D.netex(S.path(xml_name))
        kinds = {}
        for e in n["equip"].values():
            kinds[e["type"]] = kinds.get(e["type"], 0) + 1
        tag = R.ev(S.sid(xml_name), "PublicationDelivery", f"{len(n['stops'])} StopPlaces, {len(n['equip'])} equipment")
        R.fact(f"{xml_name} (published {n['timestamp']}): {len(n['stops']):,} StopPlaces, "
               f"{sum(len(s['quays']) for s in n['stops'].values()):,} quays, equipment by type {kinds} [{tag}].")
    sid, rows = _status_rows(S)
    if rows:
        cnt = {}
        for r in rows.values():
            cnt[r["Etat de fonctionnement"]] = cnt.get(r["Etat de fonctionnement"], 0) + 1
        R.fact(f"equipment-status.csv: {len(rows):,} equipment rows, states {cnt} "
               f"[{R.ev(sid, 'column Etat de fonctionnement', f'state counts {cnt}')}].")
    _metadata_notes(S, R)


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    t = norm(q.question)
    xml = _main_edition(q, S)
    if xml and not S.has(xml):
        xml = None
    n = D.netex(S.path(xml)) if xml else None
    station = None
    if n:
        name = _find_name(q.question, {s["name"] for s in n["stops"].values()})
        station = next((g for g, s in n["stops"].items() if s["name"] == name), None)
    if len(_editions(S)) >= 2 and re.search(r"added|disappear|removed|new ids?|net (change|count)|between the two editions", t):
        return equipment_diff(q, S, R)
    if xml and _path(S, "passenger-stations.csv")[1] and S.has("passenger-stations.csv") and \
            re.search(r"stopplace|one-to-one|shared|only one side|complete|coverage|match", t):
        return station_coverage(q, S, R, xml)
    if S.has("station-hours.csv") and re.search(r"open|clos|hours|interval|holiday", t) and hours_compare(q, S, R):
        return
    if station and re.search(r"[“\"‘'][^”\"’']{4,}[”\"’']", q.question) and re.search(r"lift|escalator|equipment|active|working", t):
        return equipment_check(q, S, R, xml, station)
    dist = re.search(r"(\d+(?:\.\d+)?)\s*(?:m|metres|meters)\b", t)
    if station and dist and re.search(r"within|proximity|near|distance|radius", t):
        return proximity(q, S, R, xml, station, float(dist.group(1)))
    if station and re.search(r"step-free|wheelchair|route|quay|accessib", t):
        return station_access(q, S, R, xml, station)
    overview(q, S, R, xml)
