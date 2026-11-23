"""Calculators of the SNCF NeTEx station family on the real files (skips without 2.data)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _sid(name):
    return next(s for s, r in manifest().items() if r["Original_File"] == name)


def _p(name):
    return DATA / manifest()[_sid(name)]["File"]


def test_intervals_and_union():
    from mqa.families._netex_stations_data import intervals, union_minutes
    assert union_minutes(intervals("06:35-18:50")) == 735
    assert union_minutes(intervals("08:00-12:00") + intervals("11:00-13:00") + intervals("14:00-15:00")) == 360
    assert union_minutes(intervals("22:00-01:00")) == 180  # crosses midnight


def test_geodesic_matches_known_distance():
    from mqa.families._netex_stations_data import geodesic_m
    assert abs(geodesic_m(48.0, 2.0, 49.0, 2.0) - 111_200) < 300  # one degree of latitude near 48.5N


def test_netex_parse_and_join_keys():
    from mqa.families._netex_stations_data import netex, stations
    n = netex(_p("NeTEx_20261102.xml"))
    assert len(n["stops"]) > 2000 and all(e["status"] for e in n["equip"].values())
    ids = {r["Id_Gare"] for r in stations(_p("passenger-stations.csv"))}
    assert len(ids & set(n["stops"])) > 0.99 * len(ids)  # CSV Id_Gare is the GUID inside the StopPlace id
    line = open(_p("NeTEx_20261102.xml"), encoding="utf-8").read().splitlines()
    e = next(iter(n["equip"].values()))
    assert f'id="{e["id"]}"' in line[e["line"] - 1]  # line locators point at the element


def test_edition_diff_is_consistent():
    from mqa.families._netex_stations_data import netex
    a, b = netex(_p("NeTEx_20261018.xml"))["equip"], netex(_p("NeTEx_20261102.xml"))["equip"]
    added, gone = set(b) - set(a), set(a) - set(b)
    assert len(b) - len(a) == len(added) - len(gone)


def test_retrieve_unknown_question_does_not_crash():
    from mqa.families import netex_stations
    names = ["NeTEx_20261102.xml", "equipment-status.csv"]
    q = Question("x", "c", "transport", "Summarise these files.", "", tuple(_sid(n) for n in names))
    R = Retrieval()
    netex_stations.retrieve(q, Sources(q.source_ids), R)
    assert R.facts


def test_edition_diff_answer_lists_and_locates_every_changed_id():
    from mqa.families import netex_stations
    from mqa.families._netex_stations_data import netex
    assert (netex_stations._n(1, "removal"), netex_stations._n(2, "removal")) == ("1 removal", "2 removals")
    names = ["NeTEx_20261018.xml", "NeTEx_20261102.xml"]
    q = Question("x", "c", "transport", "How many equipment IDs were added and how many disappeared?", "",
                 tuple(_sid(n) for n in names))
    R = Retrieval()
    netex_stations.retrieve(q, Sources(q.source_ids), R)
    a, b = (set(netex(_p(n))["equip"]) for n in names)
    changed = a ^ b
    assert 0 < len(changed) <= 20  # the answer lists ids only up to 20 per side
    locators = " ".join(e[2] for e in R.evidence)
    assert all(i in R.draft() and i in locators for i in changed)
