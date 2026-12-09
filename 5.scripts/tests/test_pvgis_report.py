"""Reader and calculator checks for the pvgis_report family on the real PDF (skip when 2.data is absent)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")
NAME = "PVGIS_Status_Report_2024.pdf"


def _sid():
    sid = next((s for s, r in manifest().items() if r["Original_File"] == NAME), None)
    if not sid:
        pytest.skip("PVGIS report missing")
    return sid


def _ask(text):
    from mqa.families import pvgis_report
    q = Question("t", "c", "d", text, "", (_sid(),))
    assert pvgis_report.match(q)
    R = Retrieval()
    pvgis_report.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def test_index_sections_pages_and_tables():
    from mqa.families._pvgis_report_doc import find, load, table
    D = load(Sources((_sid(),)).path(NAME))
    s = find(D, r"was released on")
    assert s.section.startswith("3.3") and int(s.printed) == s.page - 2
    t = table(D, r"email topic")
    assert t.rows[0][-1] == "2024" and any(r[0] == "Total" for r in t.rows)


def test_nan_percentages_recomputed():
    out = _ask("What missing-data percentages do the worst-case SID counts give for SARAH-3 and SARAH-2?")
    assert "1300 / 166536 x 100 = 0.78%" in out and "8670 / 140232 x 100 = 6.18%" in out


def test_table2_year_counts_inclusive():
    out = _ask("How many calendar years are in the old and new Table 2 ranges, counting both end years?")
    assert "= 16 calendar years" in out and "= 19 calendar years" in out and "18.75% longer" in out


def test_traffic_changes_and_direction():
    out = _ask("From 2023 to 2024, what were the percentage changes in requests and unique visitors?")
    assert "-18.10%" in out and "23.33%" in out and "NOT the same direction" in out


def test_share_uses_question_numbers():
    out = _ask("The European share goes from 69% to 54%; give percentage points and relative change.")
    assert "-15.00 percentage points" in out and "-21.74%" in out


def test_email_share_and_coastal_threshold():
    assert "33 / 194 x 100 = 17.01%" in _ask("What share of the 2024 assistance emails is in the API row?")
    out = _ask("Sites 10 km and 30 km seaward of the coastline: which falls inside the coastal extension?")
    assert "10 km seaward: INSIDE" in out and "30 km seaward: OUTSIDE" in out


def test_calibration_cites_rollout_sentence():
    out = _ask("Is less than 1% error a fair reading of the calibration study, and had the updated coefficients "
               "been rolled into the online model?")
    assert "sentence 'Once published, the online PV performance model" in out and "less than 1%" in out


def test_unknown_question_falls_back_to_passages():
    out = _ask("How many scientific publications referenced the tool?")
    assert "40 scientific publications" in out
