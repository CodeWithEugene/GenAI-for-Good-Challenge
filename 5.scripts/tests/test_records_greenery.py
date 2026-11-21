import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from mqa.core import DATA, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _path(name):
    sid = next(s for s, r in manifest().items() if r["Original_File"] == name and "Toulouse" in r["Publisher"])
    return DATA / manifest()[sid]["File"]


def test_csv_and_json_agree_and_flows_add_up():
    from mqa.families import records_greenery as G
    rows = G.load_csv(_path("records.csv"))
    assert rows == G.load_json(_path("records.json"))
    for r in rows:
        assert r["plantes_annuel"] + r["abattus_annuel"] == r["solde_net_annuel"]
        assert r["abattus_annuel"] <= 0
    p, a, net = G.totals(rows)
    assert net == rows[-1]["solde_net_cumule"] == sum(r["solde_net_annuel"] for r in rows)


def test_match_is_publisher_specific():
    from mqa.core import Question
    from mqa.families import records_greenery as G
    grdf = [s for s, r in manifest().items() if r["Original_File"] == "records.csv" and r["Publisher"] == "GRDF"]
    tls = [s for s, r in manifest().items() if r["Original_File"] == "records.csv" and "Toulouse" in r["Publisher"]]
    assert not G.match(Question("x", "c", "d", "q", "", tuple(grdf[:1])))
    assert G.match(Question("x", "c", "d", "q", "", tuple(tls)))
