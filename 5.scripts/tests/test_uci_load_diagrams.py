"""Calculator checks for the UCI ElectricityLoadDiagrams eight-client family on the real source files."""
import csv
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")
CSV = "EightClients_CompletePeriod.csv"


def _path(name):
    return str(DATA / next(r["File"] for r in manifest().values() if r["Original_File"] == name))


@pytest.fixture(scope="module")
def D():
    from mqa.families import _uci_load_data as D
    return D


@pytest.fixture(scope="module")
def df(D):
    return D.load(_path(CSV))


def _raw_day(client, d):
    """Independent reader: stdlib csv, decimal comma replaced by hand."""
    with open(_path(CSV), newline="") as f:
        r = csv.reader(f, delimiter=";")
        head = next(r)
        i = head.index(client)
        return [float(row[i].replace(",", ".")) for row in r if row[0].startswith(d)]


def test_parse_decimal_comma_and_shape(D, df):
    assert len(D.clients(df)) == 8 and df["timestamp"].is_unique
    first = _raw_day("MT_162", "2011-01-01")
    assert abs(df["MT_162"].iloc[0] - first[0]) < 1e-12 and 100 < first[0] < 1000


def test_daily_energy_matches_independent_reader(D, df):
    d = D.parse_dates("rows labelled 16 January 2012")[0]
    vals = _raw_day("MT_162", d)
    assert len(vals) == 96
    assert abs(D.kwh(D.day(df, d)["MT_162"]) - sum(vals) / 4) < 1e-6


def test_parse_dates_shared_year_and_iso(D):
    assert D.parse_dates("Both 25 March and 28 October 2012 have 96 rows") == ["2012-03-25", "2012-10-28"]
    assert D.parse_dates("at the label 2012-03-25 01:15") == ["2012-03-25"]
    assert D.parse_labels("at the label 2012-03-25 01:15") == ["2012-03-25 01:15:00"]


def test_tariff_bands_cover_day_once(D, df):
    bands = D.parse_tariff("Charge €0.12/kWh for labels before 07:00 and €0.25/kWh for all remaining labels")
    assert bands == [(0.12, "00:00", "07:00"), (0.25, None, None)]
    dd = D.day(df, "2012-01-16")
    out, left = D.tariff_cost(dd, "MT_162", bands)
    assert left == 0 and [o[3] for o in out] == [28, 68]
    vals = _raw_day("MT_162", "2012-01-16")
    assert abs(sum(o[5] for o in out) - (sum(vals[:28]) * 0.12 + sum(vals[28:]) * 0.25) / 4) < 1e-6


def test_cap_and_knapsack(D, df):
    dd = D.day(df, "2012-01-16")
    cs = ["MT_125", "MT_162", "MT_200"]
    s = D.cap_stats(dd, cs, 1e9)
    assert s["n_over"] == 0 and s["removed_kwh"] == 0
    tot = dd[cs].sum(axis=1)
    s = D.cap_stats(dd, cs, 1250)
    assert abs(s["removed_kwh"] - sum(max(0, v - 1250) for v in tot) / 4) < 1e-9
    assert D.parse_cap("cap the combined power at 1250 kW at each label") == 1250
    assert D.parse_cap("would a 1600 kW cap cover") == 1600
    best = D.knapsack([("a", 5, 4), ("b", 4, 3), ("c", 3, 3)], 6)[0]
    assert best[0] == ["b", "c"] and best[3]


def test_positive_profile_and_dst(D, df):
    p = D.positive_profile(df, "MT_370")
    assert p["first"].startswith("2013-01-01") and p["leading_zeros"] > 0
    dst = D.dst_days(df)
    assert dst["2012-03-25"] == ("spring", 96) and dst["2012-10-28"] == ("autumn", 96)
