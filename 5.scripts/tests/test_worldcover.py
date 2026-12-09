"""Calculator checks for the worldcover family on the real files (skip when 2.data is absent)."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _sid(name):
    sids = [s for s, r in manifest().items() if r["Original_File"] == name]
    if not sids:
        pytest.skip(f"{name} not in manifest")
    return sids[0]


def _paths():
    from mqa.families import _worldcover_data as D
    return D, {n: D.data_path(_sid(n)) for n in
               ("cape_town_2020.tif", "cape_town_2021.tif", "ethekwini_north_2021.tif", "municipalities.geojson")}


def test_geodesic_cell_areas_match_closed_form_ellipsoid_zone():
    D, p = _paths()
    a, b = D.row_areas(p["cape_town_2021.tif"]), D.row_areas_zone(p["cape_town_2021.tif"])
    assert np.max(np.abs(a - b) / b) < 1e-6
    assert 60 < a.mean() < 80  # 1/12000 degree at ~34 S is far below the nominal 100 m²


def test_pixel_total_matches_vector_boundary_area():
    D, p = _paths()
    r, g = p["cape_town_2021.tif"], p["municipalities.geojson"]
    f = D.feature_for(r, g)
    t = D.tab(r, g, f["i"])["in"]
    area = sum(v[1] for k, v in t.items() if k != 0)
    assert abs(area - f["area"]) / f["area"] < 1e-3
    assert sum(v[0] for v in D.tab(r, g, f["i"])["rect"].values()) > sum(v[0] for v in t.values())


def test_tree_label_flows_balance_count_difference():
    D, p = _paths()
    a, b, g = p["cape_town_2020.tif"], p["cape_town_2021.tif"], p["municipalities.geojson"]
    fi = D.feature_for(a, g)["i"]
    xt = D.xtab(a, b, g, fi)
    gain = sum(v[0] for (x, y), v in xt.items() if y == 10 and x != 10)
    loss = sum(v[0] for (x, y), v in xt.items() if x == 10 and y != 10)
    assert gain - loss == D.tab(b, g, fi)["in"][10][0] - D.tab(a, g, fi)["in"][10][0]


def test_tile_naming_and_partial_coverage():
    D, p = _paths()
    assert D.tile_name(31.0, -30.5) == "S33E030" and D.tile_name(31.0, -29.0) == "S30E030"
    f = D.find_feature(p["municipalities.geojson"], "Durban")[0]
    cov = D.coverage(p["ethekwini_north_2021.tif"], f)
    assert 50 < cov["pct"] < 99


def test_compare_evidence_states_each_edition_value():
    from mqa.families import worldcover
    names = ("cape_town_2020.tif", "cape_town_2021.tif", "municipalities.geojson", "ProductNotes.txt",
             "ReadingGuide.md", "metadata.json", "DERIVATION.json")
    sids = tuple(_sid(n) for n in names)
    q = Question("t", "c", "d", "How much larger is the Tree cover area in the 2021 edition than in the 2020 edition?",
                 "Compare 2020 v100 and 2021 v200 windows within the same Cape Town boundary.", sids)
    R = Retrieval()
    worldcover.retrieve(q, Sources(sids), R)
    claims = [e[3] for e in R.evidence]
    assert any("Tree cover (10) in 2020" in x and "km²" in x for x in claims)
    assert any("Tree cover (10) in 2021" in x and "km²" in x for x in claims)


def test_retrieve_reads_question_parameters():
    from mqa.families import worldcover
    sids = tuple(_sid(n) for n in ("ethekwini_north_2021.tif", "municipalities.geojson", "ProductNotes.txt",
                                   "ReadingGuide.md", "metadata.json"))
    q = Question("t", "c", "d", "What Mangroves area does eThekwini have? Two decimal places.", "", sids)
    assert worldcover.match(q)
    R = Retrieval()
    worldcover.retrieve(q, Sources(sids), R)
    text = R.render()
    assert "Mangroves (95)" in text and "covers" in text and "boundary" in text
