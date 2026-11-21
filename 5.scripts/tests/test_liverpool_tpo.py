"""Calculator checks for the liverpool_tpo family on the real files (skip when 2.data is absent)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _sids():
    from mqa.families import _liverpool_tpo_data as D
    sids = [D.family_sid(f) for f in D.FILES]
    if not all(sids):
        pytest.skip("Liverpool TPO files not in the manifest")
    guide = next((s for s, r in manifest().items() if r["Original_File"] == "SourceGuide.txt"
                  and "liverpool" in (DATA / r["File"]).read_text(errors="replace").lower()), None)
    return tuple(sids + ([guide] if guide else []))


def _ask(text):
    from mqa.families import liverpool_tpo
    q = Question("t", "c", "d", text, "", _sids())
    assert liverpool_tpo.match(q)
    R = Retrieval()
    liverpool_tpo.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def _shoelace_bng(ring):
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 27700, always_xy=True)
    xy = [tr.transform(x, y) for x, y in ring]
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(xy, xy[1:]))) / 2


def test_zone_area_matches_independent_shoelace():
    from mqa.families import _liverpool_tpo_data as D
    sid = D.family_sid(D.ZONES_GJ)
    feats = json.loads((DATA / manifest()[sid]["File"]).read_text())["features"]
    f = next(x for x in feats if x["geometry"]["type"] == "Polygon" and len(x["geometry"]["coordinates"]) == 1)
    ref = f["properties"]["reference"]
    rows = D.find_rows(sid, ref)
    area = D.geom_report(sid, rows.index[0])["area"]
    assert abs(area - _shoelace_bng(f["geometry"]["coordinates"][0])) < 0.01
    out = _ask(f"What is the area of zone {ref} in hectares, to two decimal places?")
    assert f"properties.reference={ref}" in out and "ha" in out


def test_reference_comparison_and_duplicates():
    from mqa.families import _liverpool_tpo_data as D
    r = D.compare_refs(D.family_sid(D.TREES_CSV), D.family_sid(D.GPKG))
    assert r["a"]["rows"] == r["a"]["distinct"] + r["a"]["nulls"] + sum(v - 1 for v in r["a"]["dup_values"].values())
    out = _ask("Before joining the point CSV to the GeoPackage, are any references in only one file? Any duplicates?")
    assert "tpo-trees.csv" in out and "trees.gpkg" in out and "only in" in out


def test_date_interval_excludes_start_day():
    from mqa.families import _liverpool_tpo_data as D
    sid = D.family_sid(D.REGISTER)
    df = D.load(sid)
    row = df.dropna(subset=["reference", "made_date", "confirmed_date"]).iloc[0]
    days = (D.parse_date(row["confirmed_date"]) - D.parse_date(row["made_date"])).days
    out = _ask(f"In trees-dataset-2026-06-23.csv, what were the made and confirmed dates of {row['reference']} "
               f"and how many calendar days elapsed between them, excluding the starting day?")
    assert f": {days} calendar days, excluding the starting day" in out
    assert D.parse_date("24/01/1973 00:00:00").isoformat() == "1973-01-24"


def test_unknown_question_falls_back_to_overview():
    out = _ask("Tell me something about these files.")
    assert "records" in out and "EVIDENCE" in out
