"""Readers for the SNCF station family: NeTEx XML editions, station / equipment / hours CSVs."""
import csv
import re
from functools import lru_cache

from lxml import etree
from pyproj import Geod

_GEOD = Geod(ellps="WGS84")

NS = "{http://www.netex.org.uk/netex}"
EQUIP_TAGS = ("LiftEquipment", "EscalatorEquipment", "TravelatorEquipment")
_ID = re.compile(r'<\w+ id="([^"]+)"')
_TAG = re.compile(r"<([A-Za-z][\w.-]*)")
GUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")


def _t(el, tag):
    x = el.find(NS + tag)
    return x.text.strip() if x is not None and x.text else None


def _centroid(el):
    loc = el.find(f"{NS}Centroid/{NS}Location")
    if loc is None:
        return None, None
    return float(_t(loc, "Longitude")), float(_t(loc, "Latitude"))


def _access(el):
    aa = el.find(NS + "AccessibilityAssessment")
    if aa is None:
        return {}
    out = {"MobilityImpairedAccess": _t(aa, "MobilityImpairedAccess"), "Comment": _t(aa, "Comment")}
    lim = aa.find(f"{NS}limitations/{NS}AccessibilityLimitation")
    if lim is not None:
        for c in lim:
            out[etree.QName(c).localname] = (c.text or "").strip()
    return out


@lru_cache(maxsize=4)
def netex(path):
    """{'timestamp', 'stops': {guid: stop}, 'equip': {equipment id: equipment}, 'tags'} for one XML edition.

    tags = every element name used anywhere in the file (not only inside StopPlace).

    stop = {id, guid, name, lon, lat, access, line, quays: [...], equip: [ids]}
    equipment = {id, type, name, desc, status, lon, lat, place, stop_guid, stop_name, line}
    """
    stops, equip, ts, tags = {}, {}, None, set()
    # lxml sourceline drifts under iterparse, so take 1-based line numbers from a plain scan of id attributes
    lines = {}
    with open(path, encoding="utf-8") as f:
        for i, ln in enumerate(f, 1):
            tags.update(_TAG.findall(ln))
            m = _ID.search(ln)
            if m:
                lines.setdefault(m.group(1), i)
    for _, el in etree.iterparse(str(path), events=("end",), tag=(NS + "StopPlace", NS + "PublicationTimestamp")):
        if el.tag == NS + "PublicationTimestamp":
            ts = el.text
            continue
        sid = el.get("id")
        guid = GUID.search(sid).group()
        lon, lat = _centroid(el)
        st = {"id": sid, "guid": guid, "name": _t(el, "Name"), "lon": lon, "lat": lat, "access": _access(el),
              "line": lines.get(sid), "type": _t(el, "StopPlaceType"), "quays": [], "equip": []}
        for q in el.iterfind(f"{NS}quays/{NS}Quay"):
            qlon, qlat = _centroid(q)
            st["quays"].append({"id": q.get("id"), "name": _t(q, "Name"), "code": _t(q, "PublicCode"),
                                "desc": _t(q, "Description"), "lon": qlon, "lat": qlat, "access": _access(q),
                                "line": lines.get(q.get("id"))})
        for ep in el.iterfind(f"{NS}equipmentPlaces/{NS}EquipmentPlace"):
            elon, elat = _centroid(ep)
            for e in ep.iterfind(f"{NS}placeEquipments/*"):
                kind = etree.QName(e).localname
                eid = e.get("id")
                equip[eid] = {"id": eid, "type": kind, "name": _t(e, "Name"), "desc": _t(e, "Description"),
                              "status": e.get("status"), "lon": elon, "lat": elat, "place": ep.get("id"),
                              "stop_guid": guid, "stop_name": st["name"], "line": lines.get(eid)}
                st["equip"].append(eid)
        stops[guid] = st
        el.clear()
    return {"timestamp": ts, "stops": stops, "equip": equip, "tags": tags}


def _rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f, delimiter=";"))
    hdr = [h.lstrip("﻿").strip() for h in rows[0]]
    # data row n sits on file line n + 1 (header = line 1)
    return [dict(zip(hdr, r), _line=i + 2) for i, r in enumerate(rows[1:]) if any(r)]


@lru_cache(maxsize=4)
def stations(path):
    return _rows(path)


@lru_cache(maxsize=4)
def equipment_status(path):
    return _rows(path)


@lru_cache(maxsize=4)
def hours(path):
    return _rows(path)


def minutes(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def intervals(text):
    """'06:00-12:00 / 13:00-21:45' -> [(360, 720), (780, 1305)]; an end at or before the start crosses midnight."""
    out = []
    for a, b in re.findall(r"(\d{1,2}:\d{2})\s*-\s*(\d{1,2}:\d{2})", text or ""):
        s, e = minutes(a), minutes(b)
        out.append((s, e + 1440 if e <= s else e))
    return out


def union_minutes(iv):
    total, cur = 0, None
    for s, e in sorted(iv):
        if cur and s <= cur[1]:
            cur[1] = max(cur[1], e)
        else:
            if cur:
                total += cur[1] - cur[0]
            cur = [s, e]
    return total + (cur[1] - cur[0] if cur else 0)


def geodesic_m(lat1, lon1, lat2, lon2):
    """WGS84 ellipsoidal distance in metres (pyproj geodesic, Karney)."""
    return _GEOD.inv(lon1, lat1, lon2, lat2)[2]
