"""Calculator checks for the lidar_ftus family on the real files (skip when 2.data is absent)."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")

NAMES = ("Survey.laz", "SurveyMetadata.xml", "LidarQualityReport.txt", "CatalogueItem.json",
         "class2_min_elevation_ftUS.tif", "eligible_max_elevation_ftUS.tif")


def _sids():
    m = manifest()
    sids = [next((s for s, r in m.items() if r["Original_File"] == nm), None) for nm in NAMES]
    if not all(sids):
        pytest.skip("lidar_ftus files not in the manifest")
    guide = next((s for s, r in m.items() if r["Original_File"] == "ReadingGuide.md"
                  and "King County" in (DATA / r["File"]).read_text(errors="replace")), None)
    return tuple(sids + ([guide] if guide else []))


def _ask(text):
    from mqa.families import lidar_ftus
    q = Question("t", "c", "d", text, "", _sids())
    assert lidar_ftus.match(q)
    R = Retrieval()
    lidar_ftus.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def test_header_count_matches_records_and_union_logic():
    from mqa.families import _lidar_ftus_data as D
    L = D.las(str(Sources(_sids()).path("Survey.laz")))
    assert L["count"] == L["n"]
    first, last = L["rn"] == 1, L["rn"] == L["nr"]
    assert first.sum() == L["by_return"][0]
    assert (first | last).sum() == first.sum() + last.sum() - (first & last).sum()


def test_grids_rebuild_from_points():
    """The supplied max grid equals a recomputation from eligible records on the raster's own cell edges."""
    from mqa.families import _lidar_ftus_data as D
    S = Sources(_sids())
    L = D.las(str(S.path("Survey.laz")))
    G = D.raster(str(S.path("eligible_max_elevation_ftUS.tif")))
    el = ~L["wh"] & ~np.isin(L["cls"], [7, 18])
    row, col = D.cell_index(L, G)
    m = np.full(G["shape"], -np.inf)
    np.maximum.at(m, (row[el], col[el]), L["z"][el])
    m[np.isinf(m)] = np.nan
    assert np.array_equal(np.isnan(m), np.isnan(G["a"]))
    assert np.nanmax(np.abs(m - G["a"])) < 1e-9


def test_cell_area_us_survey_feet():
    out = _ask("The teaching grid has a cell size of 10. How much area does one cell cover in square metres?")
    assert "9.29 m²" in out and "100.00 ftUS²" in out


def test_screen_union_not_sum():
    out = _ask("Drop anything marked withheld or assigned class 7 or 18. How many records are removed?")
    assert "removed" in out and "counted twice" in out


def test_class2_answer_leads_with_metres():
    out = _ask("For bare-earth returns only, how many class-2 records are there, and what are their minimum "
               "and maximum elevations in metres?")
    ans = out.split("FACTS")[0]
    assert " m to " in ans and "US survey feet as recorded" in ans


def test_unknown_question_falls_back():
    assert "Survey.laz" in _ask("Tell me something about this dataset.")
