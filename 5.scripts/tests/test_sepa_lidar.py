"""Calculator checks for the sepa_lidar family on the real files (skip when 2.data is absent)."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _D():
    from mqa.families import _sepa_lidar_data as D
    if not all(D.family_sid(f) for f in (D.GEOJSON, D.DSM, D.DTM)):
        pytest.skip("SEPA LiDAR files not in the manifest")
    return D


def _ask(text, context=""):
    from mqa.families import sepa_lidar
    D = _D()
    sids = tuple(s for s in (D.family_sid(f) for f in (D.GEOJSON, D.LAZ, D.DSM, D.DTM, D.ANALYSIS, D.COSTS)) if s)
    q = Question("t", "c", "d", text, context, sids)
    assert sepa_lidar.match(q)
    R = Retrieval()
    sepa_lidar.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def test_centre_mask_matches_gdal_rasterisation():
    D = _D()
    g, s, t = D.family_sid(D.GEOJSON), D.family_sid(D.DSM), D.family_sid(D.DTM)
    d, tr, _ = D.grid(s, t)
    for fid, _, poly, _ in D.studies(g)[1]:
        assert np.array_equal(D.centre_mask(poly, tr, d.shape), D.gdal_centre_mask(poly, tr, d.shape))


def test_hole_excluded_and_threshold_inclusive():
    D = _D()
    g, s, t = D.family_sid(D.GEOJSON), D.family_sid(D.DSM), D.family_sid(D.DTM)
    st = next(x for x in D.studies(g)[1] if x[2].interiors)
    holed, filled = D.study_stats(g, st[0], s, t, 6.0), D.study_stats(g, st[0], s, t, 6.0, True)
    assert filled["n"] > holed["n"] and filled["n_thr"] >= holed["n_thr"]
    d, tr, _ = D.grid(s, t)
    v = d[D.study_mask(g, st[0], s, t)]
    assert holed["n_thr"] == int(np.sum(v >= 6.0)) and holed["area"] == holed["n"] * 0.0625
    assert holed["n_adm"] + holed["n_fail"] == holed["n"]


def test_union_counts_overlap_once():
    D = _D()
    g, s, t = D.family_sid(D.GEOJSON), D.family_sid(D.DSM), D.family_sid(D.DTM)
    a, b = D.studies(g)[1][:2]
    _, k = D.union_thr(g, (a[0], b[0]), s, t, 6.0)
    assert k <= D.study_stats(g, a[0], s, t, 6.0)["n_thr"] + D.study_stats(g, b[0], s, t, 6.0)["n_thr"]


def test_audit_costs_follow_formula():
    D = _D()
    g = D.family_sid(D.GEOJSON)
    areas = {fid: p.area for fid, _, p, _ in D.studies(g)[1]}
    for fid, _, cost in D.audit_costs(D.family_sid(D.COSTS)):
        assert abs(round(5000 + 0.08 * areas[fid], 2) - cost) < 0.005


def test_point_header_and_class_totals_agree():
    D = _D()
    sid = D.family_sid(D.LAZ)
    assert sum(D.class_counts(sid).values()) == D.las_header(sid)["count"]
    assert abs(D.max_z_record(sid)["z"] - D.las_header(sid)["maxs"][2]) < 0.0011


def test_answer_number_formatting():
    from mqa.families._sepa_lidar_study import area_s, exact_s, money
    assert exact_s(81307.125 - 81306.89000000188) == "0.235"
    assert area_s(43, 0.0625, with_px=True) == "2.69 m² (exactly 2.6875 m², 43 pixels)"
    assert area_s(314470, 0.0625, plain=True) == "19,654.38 m²"
    assert money(23000.0) == "23,000" and money(17538.88) == "17,538.88"


def test_header_and_flight_answers_are_plain():
    D = _D()
    meta = D.family_sid(D.META)
    if not meta:
        pytest.skip("publisher metadata absent")
    from mqa.families import sepa_lidar
    sids = tuple(s for s in (D.family_sid(f) for f in (D.LAZ, D.DSM, D.DTM, D.ANALYSIS)) if s) + (meta,)
    for text, want in (("How many point records does the LAZ header declare, and does it embed a coordinate "
                        "reference system?", "LASzip compression record"),
                       ("When was this survey flown? Is the LAZ header date the flight date?", "between")):
        q = Question("t", "c", "d", text, "", sids)
        R = Retrieval()
        sepa_lidar.retrieve(q, Sources(q.source_ids), R)
        assert want in (R.draft() if want != "between" else R.render()), R.render()
        assert "encoded/" not in R.draft()


def test_retrieval_routes_without_crashing():
    out = _ask("Which of the six study areas has the highest share of raw differences >=6 m?")
    assert "Ranking of all" in out
    out = _ask("Under the two-area audit rule, which pair should we choose?",
               "Hypothetical budget: 23,000 units; choose exactly two distinct StudyAreas. 5,000 + 0.08 per geometric m²")
    assert "Best 2-area choice" in out and "all equal" in out
    assert "FACTS" in _ask("Tell me something about this tile.")
