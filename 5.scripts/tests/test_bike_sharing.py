"""Behaviour tests for the bike_sharing toolkit on the real files (skipped when 2.data is absent)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, manifest  # noqa: E402
from mqa.families import _bike_sharing_data as B, bike_sharing  # noqa: E402
from mqa.core import Retrieval, Sources  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")
NAMES = ("day.csv", "hour.csv", "Readme.txt", "publisher_metadata.json")


def _src():
    pub = next((r["Publisher"] for r in manifest().values() if r["Original_File"] == "hour.csv"), None)
    ids = {r["Original_File"]: k for k, r in manifest().items() if r["Original_File"] in NAMES and r["Publisher"] == pub}
    if len(ids) < 4:
        pytest.skip("bike sharing sources absent")
    return tuple(ids[n] for n in NAMES)


def _render(text):
    q = Question("t", "c", "transport", text, "", _src())
    R = Retrieval()
    bike_sharing.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def test_parse_dates_ranges_and_holidays():
    assert B.parse_dates("for 29–30 October 2012") == ["2012-10-29", "2012-10-30"]
    assert B.parse_dates("Christmas Day 2012 was a Tuesday") == ["2012-12-25"]
    assert B.parse_dates("January 2, 2011 and 2012-02-29") == ["2011-01-02", "2012-02-29"]
    assert B.parse_dates("31 February 2012") == []


def test_doc_conversions_parsed_from_text():
    assert B.conversion("The values are divided to 67 (max)") == ("div", 67.0)
    kind, p = B.conversion("(t-t_min)/(t_max-t_min), t_min=-8, t_max=+39 (only in hourly scale)")
    assert kind == "minmax" and abs(B.denorm(0.24, kind, p) - 3.28) < 1e-9


def test_missing_hours_are_absent_rows_and_daily_totals_reconcile():
    S = Sources(_src())
    d, h = B.table(str(S.path("day.csv"))), B.table(str(S.path("hour.csv")))
    s = B.missing_summary(d, h)
    assert s["expected"] - s["rows"] == s["absent"] and s["affected"] > 0
    assert (h.groupby("dteday").cnt.sum().reindex(d.dteday).values == d.cnt.values).all()
    cov = B.day_coverage(h, "2012-02-29")
    assert cov["rows"] + len(cov["absent"]) == 24


def test_retrieval_answers_key_questions():
    assert "absent hour label(s): 4" in _render("Check 29 February 2012: how many hourly rows and which hour label is absent?")
    assert "64.88%" in _render("How much did recorded annual rentals grow from 2011 to 2012?")
    assert "280.30" in _render("Budget for 29–30 October 2012: 0.50 credits per casual rental, 0.20 per registered "
                               "rental, plus 15 credits for each of those dates with at least one recorded rental.")
    t = _render("For the first hourly record, work out temp in Celsius under each convention.")
    assert "9.84" in t and "3.28" in t


def test_unknown_question_falls_back_to_overview():
    assert "daily rows" in _render("Tell me about this dataset.")


def test_denominator_verdict_leads_and_absent_date_has_locators():
    q = Question("t", "c", "transport", "At hour 17 on working days, should the mean use the number of recorded rows "
                 "or every working date? Treat an absent hour as zero in the second.", "", _src())
    R = Retrieval()
    bike_sharing.retrieve(q, Sources(q.source_ids), R)
    assert R.draft().startswith("Use the recorded rows")
    assert any("no row with hr=17" in e[3] for e in R.evidence) and any("workingday = 1" in e[3] for e in R.evidence)


def test_closure_reason_cites_minimum_cnt_not_the_event_note():
    t = _render("Which supplied date has the lowest daily cnt? Are the missing hourly rows proof the service was closed?")
    assert "cannot distinguish closure" in t and "minimum cnt" in t and "Event and Anomaly" not in t
