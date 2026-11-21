"""Behaviour tests for the vic_gtfs toolkit on the real feed files (skipped when 2.data is absent)."""
import os
import sys
from dataclasses import replace
from datetime import date

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from mqa.core import DATA, Retrieval, Sources, load_questions  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


@pytest.fixture(scope="module")
def ctx():
    from mqa.families import vic_gtfs
    q = next(q for q in load_questions("Test") if vic_gtfs.match(q))
    return vic_gtfs, q, Sources(q.source_ids)


def test_service_day_applies_removal_exceptions(ctx):
    from mqa.families._vic_gtfs_data import services_on, table
    _, _, S = ctx
    cal, cd = table(str(S.path("calendar.txt"))), table(str(S.path("calendar_dates.txt")))
    d = date(2026, 12, 26)
    sv = services_on(cal, cd, d)
    removed = set(cd[(cd.date == "20261226") & (cd.exception_type == "2")].service_id)
    assert removed and removed <= sv["base"]
    assert sv["final"] == sv["base"] - removed


def test_gtfs_time_past_midnight_rolls_to_next_civil_date():
    from mqa.families._vic_gtfs_data import civil, gtfs_secs
    loc, utc = civil(date(2026, 11, 7), gtfs_secs("27:49:00"), "Australia/Melbourne")
    assert (loc.date(), loc.hour, loc.minute) == (date(2026, 11, 8), 3, 49)
    assert loc.utcoffset().total_seconds() == 11 * 3600  # AEDT in November
    assert utc.strftime("%Y-%m-%d %H:%M") == "2026-11-07 16:49"


def test_directed_routing_differs_from_all_bidirectional(ctx):
    from mqa.families._vic_gtfs_data import STEP_FREE, graph, shortest
    _, _, S = ctx
    p = str(S.path("pathways.txt"))
    sf = frozenset(STEP_FREE)
    out, _ = shortest(graph(p, sf), "11229", "vic:rail:BON_EN3")
    back, legs = shortest(graph(p, sf), "vic:rail:BON_EN3", "11229")
    wrong, _ = shortest(graph(p, sf, True), "vic:rail:BON_EN3", "11229")
    assert back > out and wrong < back
    assert all(leg[3] in STEP_FREE for leg in legs) and sum(leg[2] for leg in legs) == back


def test_unknown_question_falls_back_without_crashing(ctx):
    mod, q, S = ctx
    R = Retrieval()
    mod.retrieve(replace(q, question="Tell me something about this feed.", context=""), S, R)
    assert R.facts and any("rows" in f for f in R.facts)
