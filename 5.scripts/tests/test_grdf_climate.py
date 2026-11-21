"""Calculator checks for the grdf_climate family on the real files (skip when 2.data is absent)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, load_questions, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _sids():
    for q in load_questions("Test"):
        if any(manifest()[s]["Original_File"] == "correction_climatique_definitions_v2_pdf.pdf" for s in q.source_ids):
            return q.source_ids
    pytest.skip("no GRDF question in Test.csv")


def _ask(text):
    from mqa.families import grdf_climate
    q = Question("t", "c", "d", text, "", _sids())
    assert grdf_climate.match(q)
    R = Retrieval()
    grdf_climate.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def _path(sid):
    return str(DATA / manifest()[sid]["File"])


def test_roles_by_content_and_json_matches_csv():
    from mqa.families import _grdf_climate_data as D
    r = D.roles(_sids())
    assert {("climate", "csv"), ("climate", "json"), ("annual", "csv"), ("annual", "json"), ("pdf",)} <= set(r)
    assert r[("climate", "csv")] != r[("annual", "csv")]
    js = D.json_obj(_path(r[("climate", "json")]))
    ms = D.months(_path(r[("climate", "csv")]))
    assert len(js) == len(ms)
    for row in js:
        assert D.num(row["consommation_brute_grdf"]) == ms[(int(row["annee"]), int(row["mois"]))]["consommation_brute_grdf"]


def test_toulouse_records_not_claimed():
    from mqa.families import grdf_climate
    for q in load_questions("Test"):
        pubs = {manifest()[s]["Publisher"] for s in q.source_ids}
        assert grdf_climate.match(q) == ("GRDF" in pubs)


def test_month_reconciliation_and_year_rollup():
    out = _ask("Reconcile the July 2026 row: corrected minus raw versus the published correction.")
    assert "+56 GWh" in out and "+55 GWh" in out and "mismatch of +1 GWh" in out
    from mqa.families import _grdf_climate_data as D
    ms = D.months(_path(D.roles(_sids())[("climate", "csv")]))
    raw = sum(r["consommation_brute_grdf"] for k, r in ms.items() if k[0] == 2024)
    assert f"{raw:,.0f} GWh" in _ask("Roll up all twelve months of 2024 in TWh.")


def test_per_point_and_baseline_region():
    out = _ask("Residential gas use per delivery point, Île-de-France vs Bretagne in 2023, with Bretagne as the baseline?")
    assert "10,676.2 kWh" in out and "7,725.6 kWh" in out and "BRETAGNE baseline" in out


def test_unknown_question_falls_back():
    assert "Climate-correction table" in _ask("Describe these files.")
