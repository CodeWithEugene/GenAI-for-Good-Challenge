# sepa_lidar audit findings

All numeric values are NEEDS RUN (rasters and LAZ cannot be read here); logic, routing, wording and evidence were checked by hand. The polygon area for 2d348a43 (81,306.89 m²) and the cost sums were recomputed by hand and match.

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 1253846b | EVIDENCE | 85% | Answer complete (names, cost 17,538.88, area 20,871.13 m²). Area had no raster/polygon evidence line: added feature + surface/terrain window evidence for both chosen studies. Optimum depends on the NQ+IC union (checks.py). |
| 3c58d4ae | OK | 92% | 11,504.55 + 12,492.46 = 23,997.01, over by 997.01 (hand-checked). Unrelated Inspection corridor cost evidence line is harmless. |
| 29d0ff6c | OK | 88% | Count/share need the run (checks.py 29d0ff6c). Negatives kept, not zeroed. |
| 8dfeceb1 | OK | 92% | Count and no-embedded-CRS verdict with Analysis.md provenance. |
| ac280272 | RISK | 75% | Correct No plus max Z. Extra "code 7 = low point/noise" and "outlier" claims are outside-packet inference (Analysis.md says not to infer labels for unexplained codes); left unchanged, below 80% sure of a better wording. |
| b0c7ef9d | OK | 95% | 0.0625 m². |
| c7c8644a | OK | 90% | Window June-Sept 2019, header date is file creation, no exact flight day. |
| e386822f | OK | 85% | 24.05 records/m², does not prove 16 ppm wrong; extra first-return figure is computed. |
| 01711f46 | OK | 88% | 15,779.44 m² (needs run to confirm). |
| 53949fcf | OK | 85% | p95 Z 9.86 (9.859) and admissible p95 11.56; No, not both heights above ground. |
| f66e1f41 | OK | 88% | Raw max 415.25, 2,148 fail (2,145 + 3), admissible p95 11.56. |
| ffb2961c | OK | 90% | Hole 2,366.19 m² (hand-checked 54.9 x 43.1), overstatement 2.69 m². |
| 539eea94 | OK | 88% | Harbour-crossing 712,739 vs Northern pocket 282,068, not converted to m². |
| 97eb78f5 | EVIDENCE | 88% | Values consistent with the audit answer. Union evidence covered only North quay window; now cites both studies. |
| c55d7801 | OK | 90% | Inspection corridor 29.02%, 3,752.50 m²; area-ranking caveat present. |
| f1a37565 | OK | 88% | Both metrics given with both values. |
| 9a1a2f89 | EVIDENCE | 88% | Area and No verdict fine; hypothetical-geometry caveat had no source line. Added Analysis.md paragraph 2 evidence. |
| 191501a2 | OK | 90% | 727,810 records, cannot rename; grounded in Analysis.md. |
| 6705ba92 | OK | 92% | Counts and 38.55%; the share sentence is a harmless repeat. |
| 045f80fd | WORDING | 87% | 0.83% and No were right, but "Analysis.md says not to infer a semantic label the data do not give" overstated the guide (it concerns classification codes). Reworded to the Analysis.md statement on organiser-authored hypothetical geometry, with evidence. |
| 0c038a49 | OK | 85% | Raw 2.9065, admissible 2.9143, difference 0.0078 given with both signs. |
| 2d348a43 | OK | 90% | 81,306.89 vs 81,307.125, difference 0.235 (hand-checked polygon area). |
| da72f4f8 | OK | 90% | 19,654.38 m², 24.17%. |
| ee3dff0a | OK | 90% | 3,050,313 records, 1,152,209 (37.77%) code 2. |

## Open questions
1. ac280272: the code-7 "low point / noise" and "outlier" statements are not in the packet and could be read as breaking the "do not infer a semantic label" rule. Settled by: checks.py "CHECK ac280272" (class of the max-Z record) and a judgement on the reference.
2. 1253846b: the winner assumes the NQ+IC union (20,871.125 m²) beats NQ+NP (19,872.5625 m²). Settled by: checks.py "CHECK 1253846b".
3. 29d0ff6c / raster questions: GeoTIFF AREA_OR_POINT could shift the grid by half a pixel. Settled by: checks.py "CHECK grid AREA_OR_POINT" (GDAL rasterisation is used independently there, so any mismatch with the answers shows in the "CHECK <study>" lines).

## Changes made
1. `5.scripts/mqa/families/_sepa_lidar_study.py`, `do_audit`: when the pair is chosen (not named in the question), register evidence for each chosen study's polygon and raster window with the union pixel count. Affects 1253846b only.
2. `5.scripts/mqa/families/_sepa_lidar_study.py`, `do_union`: grid evidence for every study in the union, not only the first. Affects 97eb78f5.
3. `5.scripts/mqa/families/sepa_lidar.py`, `_caveats`: canopy answer reworded to cite the Analysis.md hypothetical-geometry statement instead of overstating it; canopy and obstruction caveats now register Analysis.md paragraph 2 evidence. Affects 045f80fd and 9a1a2f89.

No calculator changed, so no new test was added.

## Needs a run
- `python dev/audit/sepa_lidar.checks.py`: compare each "CHECK <study>" line with the packet figures (n, ge6, means, p95, max, fail), "CHECK 29d0ff6c", "CHECK ffb2961c", "CHECK 97eb78f5", "CHECK 1253846b", "CHECK 53949fcf", class and point counts, header count/VLR. Any difference decides a change in `_sepa_lidar_data.py`.
- `pytest 5.scripts/tests/test_sepa_lidar.py` to confirm the evidence edits did not break retrieval (the f-strings in `do_audit` and `do_union` were checked by reading only).
