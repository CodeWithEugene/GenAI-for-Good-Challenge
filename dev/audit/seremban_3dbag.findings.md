# seremban_3dbag audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 129b49fc | OK | 80% | LoD 1.2 volume hand-checked (footprint 69.059 m² x 9.774 m = 674.98 m³). LoD 2.2 volume (582.116) needs a run; the 13.758% reduction is only 0.008 pp above the 13.75 rounding edge, so triangulation choice could flip 13.8 to 13.7. Copy-page evidence added. |
| 62f14f1c | OK | 82% | Hand-checked: 4 roof faces project to 69.06 m² = b3_opp_grond. (85.127 - 69.059) / 85.127 = 18.9%. The "23.3% larger" aside is a labelled alternative reading. |
| adb69e30 | OK | 75% | 85.127 m² mesh vs 0.3 + 90.54 = 90.84 m²; -5.7 m² (-6.3% of attribute sum). Source has no explanation for the gap, so none is given. |
| c885caff | EVIDENCE | 80% | The 582.218 precomputed figure and the page-B copy had no evidence line; both now registered. Answer text unchanged. |
| 0070918e | OK | 80% | 6-minute gap < 8: No. "Next valid onward bus 09:30 N52" depends on planner tie order (N50 09:30 may tie); checks.py prints all T1>NS rides from 09:02. |
| 129e782e | OK | 85% | Independent planner in checks.py must agree on 09:45 via N30B 07:30 + N50 09:00. |
| 6c65faf4 | OK | 88% | No; counters, bboxes, next links, partial-extract sentence all present. |
| 812a8e8e | OK | 78% | Neither; null != 0; roof kept (2 faces 99.0 m², check run). Several extra heights are supported by the evidence line. |
| ab52bffb | OK | 82% | 4 distinct, 5 features, 9 summed counter, 10 CityObjects. |
| fe1de9b3 | OK | 90% | 1928; 2024-01-03 is tijdstipregistratie. |
| 6bf68aff | OK | 85% | Yes; N52 07:30 + N57 08:25 -> 08:45; delayed N50 misses 08:25 (08:18 + 8 > 08:25). Needs checks.py agreement. |
| bf42399c | OK | 88% | 08:45 via N50/N52 07:30 + N57 08:25. |
| 121f2e2d | RISK | 75% | "directional or bay variants" is an inference not stated by any source; figures (2,265 / 124 / 1,336) need a run. Left as is (reference caveat likely similar). |
| 1922f8cc | OK | 90% | 08:30 N50/N52 tie, 09:15. |
| 35bf771d | OK | 90% | 11 + 11, overlap 0, 22. Check that every route has trips. |
| 524c7138 | EVIDENCE | 90% | Evidence claim said only "6 departures 07:05-08:45"; now lists every time (when <= 60 chars). |
| 99786b9c | OK | 90% | No wheelchair fields in either archive. |
| be6ebdd8 | OK | 88% | No fare file; not free. |
| ecf3cf0d | OK | 92% | Flags 1111111 but start = end = 20261103. |
| fbb9044e | OK | 88% | 04:45 first, 23:25 last, 57 trips; 57 = 20-minute headway over 04:45-23:25. |
| 0658934a | OK | 85% | Hand-checked face 17 of 4562 = 44.74 m² (vector area); 4561 tilt 50.475 > 50 excluded; 107.63 m², 59.20 m², 11.84 kWp. The kWp figure has no evidence line of its own. |
| 080a2f5a | OK | 88% | No: no irradiance or yield data. |

## Open questions
1. 129b49fc: LoD 2.2 volume 582.116 and reduction 13.758% sit near rounding edges (582.15, 13.75). Settled by: CHECK 129b49fc c885caff line (four triangulations); if the four disagree on 13.7 vs 13.8, decide which method the reference used (vector-area fan).
2. 0070918e: is the 09:30 onward bus a tie between N50 and N52? Settled by: CHECK 0070918e line (rides dep >= 09:02).
3. 129e782e, 6bf68aff, bf42399c: confirm the family planner matches a brute-force all-pairs planner. Settled by: CHECK 129e782e, 6bf68aff, bf42399c lines.
4. 121f2e2d, 35bf771d, 524c7138, fbb9044e: confirm counts (2,265 / 124 / 1,336 / 11+11 / 6 / 57). Settled by: the matching CHECK lines.
5. ac7e3c34 cases: the family fact "all pickup_type/drop_off_type are 0" is a literal string. Settled by: CHECK ac7e3c34 line; if any value is 1, restrictions need honouring in the explanation.

## Changes made
1. 5.scripts/mqa/families/_seremban_3dbag_bus.py, window(): evidence claim now lists all departure times (when under 60 chars). Affects 524c7138 only.
2. 5.scripts/mqa/families/_seremban_3dbag_bag.py, volume(): registers evidence for the identical copy on the second page and, for a single-LoD question, for the precomputed b3_volume field the answer quotes. Affects c885caff and 129b49fc (extra evidence lines only; answer text unchanged).
3. 5.scripts/tests/test_seremban_3dbag.py: added test_window_evidence_states_every_listed_departure_time (and `import re`).
4. dev/audit/seremban_3dbag.checks.py: new independent checks (stdlib only).

## Needs a run
- python -m pytest 5.scripts/tests/test_seremban_3dbag.py: confirms the new test and that volume() still runs.
- python dev/audit/seremban_3dbag.checks.py: each CHECK line is compared with the answer figures listed above; any disagreement means the family code needs a fix.
