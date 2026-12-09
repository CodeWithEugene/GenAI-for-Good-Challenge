import dataclasses
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mqa.core import DATA, Retrieval, Sources, load_questions  # noqa: E402
from mqa.families import _trees_gml_data as D  # noqa: E402
from mqa.families import _trees_gml_geo as G  # noqa: E402
from mqa.families import trees_gml as fam  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


@pytest.fixture(scope="module")
def q0():
    return next(q for q in load_questions("Test") if fam.match(q))


def test_gml_geojson_gpkg_hold_identical_records(q0):
    S = Sources(q0.source_ids)
    for lay in D.LAYERS:
        gml = {r["gisid"]: r for r in D.layer_records(S, lay)}
        gj = {f["properties"]["gisid"]: f for f in D.read_geojson(S.path(D.fname(lay, "geojson")))["features"]}
        gp = {r["gisid"]: r for r in D.read_gpkg(S.path(D.fname(lay, "gpkg")))["rows"]}
        assert set(gml) == set(gj) == set(gp)
        for gid, r in gml.items():
            assert [r["x"], r["y"]] == gj[gid]["geometry"]["coordinates"]  # GML pos read as easting, northing
            for k in ("pflanzjahr", "standalter", "gattung_deutsch", "kronedurch"):
                assert (r[k] is None) == (gj[gid]["properties"][k] is None) == (gp[gid][k] is None)


def test_axis_order_follows_crs_definition():
    assert D._axis_swap("urn:ogc:def:crs:EPSG::4326")  # lat, lon
    assert not D._axis_swap("urn:ogc:def:crs:EPSG::25833")  # easting, northing


def test_lens_area_matches_shapely():
    from shapely.geometry import Point
    for r1, r2, d in ((11, 11, 8.9211), (3, 1.75, 2.0), (2, 2, 5), (5, 1, 1)):
        a, b = Point(0, 0).buffer(r1, quad_segs=1024), Point(d, 0).buffer(r2, quad_segs=1024)
        assert D.lens_area(r1, r2, d) == pytest.approx(a.intersection(b).area, rel=1e-4, abs=1e-6)


def test_box_and_radius_agree_with_geopandas(q0):
    import geopandas as gpd
    import pandas as pd
    S = Sources(q0.source_ids)
    allp = pd.concat([gpd.read_file(S.path(D.fname(lay, "gpkg"))) for lay in D.LAYERS])
    x0, x1, y0, y1 = 391000, 392000, 5819500, 5820500
    q = dataclasses.replace(q0, question=f"keep {x0} ≤ easting ≤ {x1} and {y0} ≤ northing ≤ {y1}")
    assert G._box(q) == (x0, x1, y0, y1)
    inside = ((allp.geometry.x.between(x0, x1)) & (allp.geometry.y.between(y0, y1))).sum()
    R = Retrieval()
    G.box(q, S, R)
    assert f"Total: {inside} records remain" in " ".join(R.facts)
    c = D.layer_records(S, "anlagenbaeume")[0]
    n = (allp.distance(gpd.points_from_xy([c["x"]], [c["y"]])[0]) <= 20).sum()
    R = Retrieval()
    G.radius(dataclasses.replace(q0, question=f"points within 20 metres of {c['gisid']}"), S, R, [c["gisid"]])
    assert f": {n} including the centre tree" in R.facts[0]


def test_lonlat_is_in_berlin():
    lon, lat = D.to_lonlat(391969.38, 5820205.05, 25833)
    assert 13.0 < lon < 13.8 and 52.3 < lat < 52.7


def test_unknown_question_falls_back_to_overview(q0):
    R = Retrieval()
    fam.retrieve(dataclasses.replace(q0, question="Tell me about this dataset."), Sources(q0.source_ids), R)
    assert R.facts and R.evidence and "SourceGuide.txt" in R.render()


def test_hybrid_example_carries_the_mark_and_both_layers_are_cited(q0):
    S = Sources(q0.source_ids)
    R = Retrieval()
    fam.retrieve(dataclasses.replace(q0, question="How many distinct art_bot labels? Is that a species count?"), S, R)
    hyb = [c for _, _, _, c in R.evidence if "hybrid-marked" in c]
    assert all(" x " in c for c in hyb) and ("hybrid mark" in R.draft()) == bool(hyb)
    c = D.layer_records(S, "anlagenbaeume")[0]
    for text in (f"points within 20 metres of {c['gisid']}", "smallest distance between a park and a street tree, positive crown"):
        R = Retrieval()
        fam.retrieve(dataclasses.replace(q0, question=text), S, R)
        files = {S.name(s) for _, s, loc, _ in R.evidence if loc.startswith("all ")}
        assert files == {D.src_file(S, lay) for lay in D.LAYERS}


def test_genus_evidence_states_the_counted_values(q0):
    R = Retrieval()
    fam.retrieve(dataclasses.replace(q0, question="Is Tilia equally common in the park and street layers?"),
                 Sources(q0.source_ids), R)
    claims = [c for _, _, loc, c in R.evidence if loc.endswith(", gattung")]
    assert len(claims) == 2 and all(c.startswith("Tilia: ") and " of " in c for c in claims)
