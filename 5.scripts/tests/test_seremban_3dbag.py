"""Behaviour tests for the seremban_3dbag toolkit on the real files (skipped when 2.data is absent)."""
import os
import re
import sys
from dataclasses import replace
from datetime import date

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from mqa.core import DATA, Retrieval, Sources, load_questions  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


@pytest.fixture(scope="module")
def ctx():
    from mqa.families import seremban_3dbag
    q = next(q for q in load_questions("Test") if seremban_3dbag.match(q))
    return seremban_3dbag, q, Sources(q.source_ids)


@pytest.fixture(scope="module")
def bldg(ctx):
    from mqa.families import _seremban_3dbag_city as city
    _, _, S = ctx
    pages = [(n, str(S.path(n))) for n in ("3dbag_page_a.json", "3dbag_page_b.json")]
    return city, city.features(pages)


def test_unit_cube_geometry():
    from mqa.families import _seremban_3dbag_city as city
    V = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]], float)
    shell = [[[0, 3, 2, 1]], [[4, 5, 6, 7]], [[0, 1, 5, 4]], [[1, 2, 6, 5]], [[2, 3, 7, 6]], [[3, 0, 4, 7]]]
    feat = {"verts": V + [85000, 446000, 0], "parts": [{"geometry": [{"lod": "2.2", "type": "Solid", "boundaries": [shell]}]}]}
    assert abs(city.volume(feat, "2.2") - 1.0) < 1e-9
    tilted = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 1], [0, 1, 1]], float)
    assert abs(city.face_area([tilted]) - 2 ** 0.5) < 1e-12
    assert abs(city.face_area_xy([tilted]) - 1.0) < 1e-12


def test_duplicate_building_decodes_identically_across_page_transforms(bldg):
    city, feats = bldg
    d = city.distinct(feats)
    dup = [f for f in d.values() if f.get("copies")]
    assert len(d) < len(feats) and dup
    for f in dup:
        assert np.allclose(f["verts"], f["copies"][0]["verts"], atol=1e-6)


def test_volumes_track_published_fields(bldg):
    city, feats = bldg
    for f in city.distinct(feats).values():
        a = f["building"]["attributes"]
        for lod in ("1.2", "2.2"):
            assert abs(city.volume(f, lod) - a[f"b3_volume_lod{lod.replace('.', '')}"]) < 0.5


def test_projected_roof_matches_footprint(bldg):
    city, feats = bldg
    for f in city.distinct(feats).values():
        rf = city.roof_faces(f)
        assert abs(sum(city.face_area_xy(x["rings"]) for x in rf) - f["building"]["attributes"]["b3_opp_grond"]) < 1.0


def test_gtfs_service_day_and_overnight_times(ctx):
    from mqa.families import _seremban_3dbag_gtfs as gt
    _, _, S = ctx
    f = gt.feed(str(S.path("seremban_a.zip")))
    sd = f["calendar"].start_date.iloc[0]
    d = date(int(sd[:4]), int(sd[4:6]), int(sd[6:]))
    assert gt.active_services(f, d) and not gt.active_services(f, date.fromordinal(d.toordinal() + 1))
    assert gt.mins("24:06:00") == 1446


def test_transfer_rule_rejects_short_connection(ctx):
    from mqa.families import _seremban_3dbag_gtfs as gt
    _, _, S = ctx
    feeds = {n: str(S.path(n)) for n in ("seremban_a.zip", "seremban_b.zip")}
    a, b, c = {"TERMINAL PORT DICKSON"}, {"TERMINAL ONE", "TERMINAL1"}, {"NILAI SENTRAL"}
    for arr, lgs in gt.plan(feeds, a, b, c, date(2026, 11, 3), 7 * 60, 8)[:5]:
        if len(lgs) == 2:
            assert lgs[1]["dep"] - lgs[0]["arr"] >= 8


def test_unknown_question_does_not_crash(ctx):
    mod, q, S = ctx
    for text, dom in (("Tell me something about these files.", "transport"),
                      ("Summarise the buildings please.", "buildings_energy")):
        R = Retrieval()
        mod.retrieve(replace(q, question=text, context="", domain=dom), S, R)
        assert R.facts


def test_window_evidence_states_every_listed_departure_time(ctx):
    mod, q, S = ctx
    R = Retrieval()
    mod.retrieve(replace(q, question="How many N57 departures leave Nilai Sentral from 07:00 up to, but not including, "
                         "09:00?", context="3 November 2026, Asia/Kuala_Lumpur.", domain="transport"), S, R)
    times = re.findall(r"\b\d\d:\d\d\b", R.draft().rsplit(": ", 1)[1])
    assert times and all(t in " | ".join(e[3] for e in R.evidence) for t in times)


def test_evidence_covers_counters_and_shared_stops(ctx):
    mod, q, S = ctx
    R = Retrieval()
    mod.retrieve(replace(q, question="How many different buildings did we download? The object and page counters "
                         "do not agree.", context="", domain="buildings_energy"), S, R)
    locs = [e[2] for e in R.evidence]
    assert any("CityObjects" in x for x in locs) and any(x.endswith(".id") for x in locs)
    assert "CityObjects in all" in R.draft()
    R = Retrieval()
    mod.retrieve(replace(q, question="How many different stop IDs is that, and is it the number of physical stops?",
                         context="", domain="transport"), S, R)
    claims = " | ".join(e[3] for e in R.evidence)
    assert "shared stop_ids" in claims and "parent_station empty" in claims and "share stop_lat" in claims
