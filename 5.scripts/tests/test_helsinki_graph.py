"""Behaviour tests for the helsinki_graph toolkit on the real SQLite projection (skipped when 2.data is absent)."""
import math
import os
import sys
from dataclasses import replace

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from mqa.core import DATA, Retrieval, Sources, load_questions  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


@pytest.fixture(scope="module")
def ctx():
    from mqa.families import helsinki_graph
    q = next(q for q in load_questions("Test") if helsinki_graph.match(q))
    S = Sources(q.source_ids)
    return helsinki_graph, q, S, str(S.path("helsinki_graph.sqlite"))


def test_ring_area_and_tilt_of_a_known_plane():
    from mqa.families._helsinki_graph_data import ring_vector_area
    # 10 m x 10 m square in plan, raised 10 m along y: 45 degree plane, sloping area 100 * sqrt(2)
    ring = np.array([[0, 0, 0], [10, 0, 0], [10, 10, 10], [0, 10, 10], [0, 0, 0]], float)
    v = ring_vector_area(ring)
    assert math.isclose(np.linalg.norm(v), 100 * math.sqrt(2)) and math.isclose(abs(v[2]), 100)


def test_exact_label_membership_not_substring(ctx):
    from mqa.families._helsinki_graph_data import label_counts, label_records
    *_, path = ctx
    assert len(label_records(path, "Building")) == label_counts(path)["Building"]
    assert label_counts(path)["OsmBuilding"] != label_counts(path)["Building"]


def test_wgs84_transform_keeps_lon_lat_order():
    from mqa.families._helsinki_graph_data import to_wgs84
    lon, lat = to_wgs84(25497000.0, 6673000.0)  # GK25 false easting 25.5e6 -> just west of 25 E
    assert 24.9 < lon < 25.0 and 60.1 < lat < 60.3


def test_roof_surfaces_from_geometry_subset(ctx):
    from mqa.families._helsinki_graph_data import con, label_records, node, surfaces
    *_, path = ctx
    db = con(path)
    done = 0
    for oid, _ in label_records(path, "Building"):
        ss = surfaces(db, node(db, oid)[0], "RoofSurface", "2")
        for s in ss:
            assert s["plan"] <= s["area3d"] + 1e-6 and 0 <= s["tilt"] <= 90
            if s["props"].get("area") and s["rings"] == 1:  # single polygon: stored area is its rounded area
                assert abs(float(s["props"]["area"]) - s["area3d"]) < 0.06 * s["area3d"] + 0.2
        done += bool(ss)
        if done >= 5:
            break
    assert done >= 5


def test_enrichment_counts_distinct_endpoints(ctx):
    from mqa.families._helsinki_graph_data import edge_stats
    *_, path = ctx
    n, s, e, by = edge_stats(path, "ENRICHED_BY")
    assert n == sum(by.values()) and s < n and e <= n


def test_address_lookup_tolerates_replacement_chars(ctx):
    from mqa.families._helsinki_graph_data import building_by_address, label_records
    *_, path = ctx
    stored = next(p["katuosoite"] for _, p in label_records(path, "Building") if "�" in p.get("katuosoite", ""))
    assert building_by_address(path, stored.replace("�", "ö"))


def test_unknown_question_falls_back_without_crashing(ctx):
    mod, q, S, _ = ctx
    R = Retrieval()
    mod.retrieve(replace(q, question="Tell me something about this graph.", context=""), S, R)
    assert R.facts and any("Building" in f for f in R.facts)
