# lidar_ftus audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 69df102e | OK | 90% | Arithmetic re-added from the class table: 2,178,672 removed, 4,194,400 kept, naive 4,342,474, overlap 2,163,802. Added "every class 7/18 record is also withheld" and union/kept to the evidence claim. |
| 8d950ba0 | WORDING | 85% | Question asks metres but answer led with ftUS and ended with a garbled datum clause. Now leads with m, feet in brackets. Evidence claim now states min/max. |
| 9215659b | OK | 88% | Count, not-buildings reason, guide and no-building-class all present. |
| eb520e72 | OK | 88% | 1,123,896 and the "Processed, but Unclassified" reason present. Evidence claim now includes withheld count. |
| fc2b729f | EVIDENCE | 88% | Answer correct; class-2 range had no evidence line. Added one. |
| 09b82bdd | OK | 85% | 4,499.99 x 4,499.99 ft = 1,881,285.72 m2, 3.39 per m2 (hand-checked); uniform-density caveat present. Header vs point extrema in checks.py. |
| 891eeaf0 | OK | 90% | 99.19% hand-checked. Evidence claim now states the share. |
| 917d20c9 | OK | 90% | 6,321,269 + 6,321,209 - 6,272,808 = 6,369,670 hand-checked. Evidence claim now states both/union counts. |
| 260fc976 | OK | 82% | 202,361 - 12,985 = 189,376; 175.94 ha hand-checked. Water-cell aside is extra but true. |
| ce6bdea1 | EVIDENCE | 85% | 974 needs a run (checks.py). Evidence claims did not state any value; they now state valid-cell counts and the >=30 count. |
| da7eabdb | EVIDENCE | 88% | No evidence for "12,985 of 204,304"; added. Removed unsupported "bridge" (no class 17 in the tile). |
| e4482190 | OK | 92% | 100 ftUS2 = 9.29 m2; 100 - 9.29 = 90.71. |
| 2f7e8409 | OK | 90% | EPSG 6597 + 6360 kept separate; matches QC report lines 35/42. |
| b5196d31 | OK | 85% | XML window 1-15 April 2021 matches the file. Tile timestamp date (14 April) needs a run. |
| c3724348 | OK | 88% | Units, 0.01 step, reprojection verdict, lon/lat all present. |
| e7c1c500 | EVIDENCE | 85% | Only one evidence line; added the highest eligible record, datum/units and class list evidence. |

## Open questions
1. b5196d31: the tile's own GPS date (14 April 2021) depends on the leap-second and 1e9 offset handling. Settled by: checks.py "CHECK b5196d31".
2. 260fc976: "186,276 cells contain water returns" is extra. If a reference does not mention it, it is harmless unless judged unsupported. Left in.
3. b5196d31: the QC report's project GPS maximum (24 Aug 2021) is wider than the XML window. The answer follows the XML window, as the question asks.

## Changes made
1. `5.scripts/mqa/families/lidar_ftus.py`, `class_stats`: answer leads with metres, then feet; evidence claim now states count, withheld count and Z range. Affects 8d950ba0 and eb520e72 (evidence only).
2. `lidar_ftus.py`, `screen`: answer states that every class 7/18 record is also withheld (when true); evidence claim adds union and kept. Affects 69df102e.
3. `lidar_ftus.py`, `first_returns`: evidence claim states the share (first only) or both/union counts. Affects 891eeaf0 and 917d20c9.
4. `lidar_ftus.py`, `zmin`: class-2 range evidence line. Affects fc2b729f.
5. `_lidar_ftus_grid.py`, `diff`: evidence claims carry counts and the threshold result. Affects ce6bdea1.
6. `_lidar_ftus_grid.py`, `official`: evidence for grid cell counts; "bridge" removed from the wording. Affects da7eabdb.
7. `_lidar_ftus_grid.py`, `zmax`: evidence for highest eligible record, vertical datum/units and class list. Affects e7c1c500.
8. `5.scripts/tests/test_lidar_ftus.py`: added `test_class2_answer_leads_with_metres`.

## Needs a run
- `pytest 5.scripts/tests/test_lidar_ftus.py`: confirms the edits parse and the class-2 answer leads with metres.
- `python dev/audit/lidar_ftus.checks.py`: confirms every figure above (974 cells, 14 April date, header vs point extrema, class 2 min/max in m).
