import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mqa.core import DATA, Question, Retrieval, Sources, fmt, manifest  # noqa: E402
from mqa.families import _dublin_certificates_data as D  # noqa: E402
from mqa.families import dublin_certificates as fam  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def sid(name):
    return next(k for k, r in manifest().items() if r["Original_File"] == name)


def rows(name):
    return D.load_certs(str(DATA / manifest()[sid(name)]["File"]))


def test_proxy_and_weighted_mean_match_manual_formula():
    civic = D.by_name(rows("certificates-2025.csv"))["Civic Offices"]
    a, h, e = (float(civic[c]) for c in (D.AREA, D.HEAT, D.ELEC))
    assert D.proxy(civic, "both") == pytest.approx(a * (h + e))
    rr = rows("certificates-2023.csv")
    manual = sum(float(r[D.AREA]) * float(r[D.ELEC]) for r in rr) / sum(float(r[D.AREA]) for r in rr)
    assert D.weighted_mean(rr) == pytest.approx(manual)


def test_common_cohort_is_names_in_every_snapshot():
    snaps = {y: rows(f"certificates-{y}.csv") for y in (2022, 2023, 2025)}
    common = D.common_names(snaps)
    assert set(common) == set.intersection(*(set(D.by_name(r)) for r in snaps.values()))
    assert len(common) <= min(len(r) for r in snaps.values())


def test_excel_serial_convention():
    assert D.excel_date(1).isoformat() == "1899-12-31"
    assert D.excel_date(45658).isoformat() == "2025-01-01"


def test_monthly_sum_matches_totals_row_for_full_years():
    mon = D.load_monthly(str(DATA / manifest()[sid("historic-monthly.csv")]["File"]))
    for y in mon["years"]:
        s = D.year_summary(mon, y)
        if not s["blank"]:
            assert s["sum"] == s["totals_row"]
    assert D.month_index("Febuary") == 1


def test_retrieve_does_not_crash_on_unknown_question():
    ids = (sid("certificates-2022.csv"), sid("certificates-2025.csv"), sid("historic-monthly.csv"))
    q = Question("x", "c", "buildings_energy", "Tell me about these files.", "", ids)
    R = Retrieval()
    assert fam.match(q)
    fam.retrieve(q, Sources(ids), R)
    assert R.facts and fmt(1.005) == "1.01"
