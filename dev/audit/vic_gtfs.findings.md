# vic_gtfs audit findings

Note: the Grep tool was not available in this session and Bash is restricted, so large source files (pathways, stops, trips, stop_times) were NOT re-read independently. Small files (calendar, calendar_dates, levels, agency, routes, ReadingGuide) were checked by reading. Everything else is checked at code and logic level plus the packet's retrieval text; the data-level checks are in `dev/audit/vic_gtfs.checks.py`.

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 235dcbfa | EVIDENCE | 85% | Answer correct (lift leg BON_LI2 -> 11229, mode 5, 60 s). Evidence claim only said "legs total"; added a locator for the lift leg stating mode and 60 s. |
| b2a95fd3 | OK | 85% | 1 zero-time record (bidirectional); "2 directed links" is a harmless extra. Count needs checks.py to confirm. |
| e0f35594 | OK | 92% | 162 - 36 = 126 s; directed rule quoted. |
| f0432119 | OK | 92% | No; 36 s out, 162 s back. |
| 5affc88c | OK | 88% | No step-free route (only stairs from EN2); caveat from guide present. |
| 9609bdcb | OK | 90% | No route without lifts; not proof of closure. |
| b97306eb | OK | 92% | 330 + 30 = 360 s; 08:57:30 - 360 s = 08:51:30 (arithmetic verified). |
| efe36c44 | OK | 92% | 90 s and 330 s with leg breakdowns. |
| 0e42ae13 | OK | 95% | |3| difference; levels.txt verified (Level 0 / Level -3, no height column). |
| 983581ce | OK | 90% | 119.62 m SSS_sEN4; needs run to confirm geodesic value, ranking margin is 2.4 m. |
| a7b050e8 | OK | 88% | cEN1 180 s; fine. |
| cdfaa432 | OK | 90% | 13 / 5 / 1; the listed distances confirm the counts (all records <= 68.01 m, next one far outside). |
| 1ed6a738 | OK | 88% | 4 of 2,746 (services verified in calendar.txt: T5, T5+WD04_1, T5+WD07); whole table 134. |
| 9d7d21f4 | WORDING | 90% | Counts consistent with calendar (T2_2 + UI on a Saturday in window; T2_2 removed). Reworded the awkward "(1,992 more than the 1,992 actually active)". |
| aa6b4cf0 | RISK | 80% | End date 20261231, 24 services / 7 ending then / 21 removals verified in the small files. Extra route-coverage claim (16 of 34) is computed but unverified here; see Open questions. |
| cee8c4bd | OK | 92% | T5_2 removed 20261228, UY remains. |
| 3f802599 | OK | 92% | |
| 6b837e1a | OK | 90% | |
| ac12f62b | OK | 90% | |
| ffb8fe3f | OK | 92% | |
| 65c108a6 | OK | 92% | 27:49 on 7 Nov = 16:49 UTC 7 Nov (AEDT +11; DST began 4 Oct) verified by hand. |
| ace4ca34 | OK | 92% | 03:49 on Sunday 8 Nov. |
| eda74293 | OK | 90% | T2_1 Saturday window 20261106-20261112 verified in calendar.txt. |
| f592d5ac | OK | 90% | 24:51:00 - 23:42:00 = 4,140 s; 00:51 next date. |
| 1af4836b | EVIDENCE | 85% | Counts add up (778+226+746+1118 = 2868). The 224 replacement / 526 numbered-platform claims had no evidence line; added one. |
| 4e70ec57 | OK | 88% | |
| b6d99ebd | OK | 90% | |
| bfeed801 | OK | 90% | |
| 01f0de00 | OK | 92% | |
| 1d545a2a | OK | 90% | 15:44:00 - 15:40:00 = 240 s. |
| cba0c12d | RISK | 82% | "Flinders Street Station has 988 transfer records" counted only stop 11214; reworded to "Stop 11214 (...) appears in 988 ...". |
| d223b33d | OK | 92% | routes.txt verified: 34 rows all 400, 17 "-R" replacement routes. |

## Open questions
1. aa6b4cf0: "16 of 34 routes have trips on services reaching 20261231; 18 do not" is not verified against trips.txt here. Settled by: checks.py line "CHECK routes with trips on end-date services".
2. b2a95fd3: reference may count 2 directed links rather than 1 record; the answer states both, so likely fine. Settled by: checks.py line "CHECK zero-time pathways".
3. 983581ce / a7b050e8: ellipsoidal distance 119.62 m and route times 180/462 s from the packet only. Settled by: checks.py is not needed for distance (code already uses pyproj Geod); route times by the "CHECK BON" / "CHECK FGS" lines style, run the family tests.
4. 5affc88c: wheelchair flag conflict wording ("conflicts with its accessible flag") is an extra claim; kept because the question itself says the entrance is marked accessible.

## Changes made
1. `_vic_gtfs_answers.py`, `answer_both` (walking-only branch): register an evidence line for each non-walking leg stating pathway_id, mode and traversal_time. Affects only the BR1/LI2 walking-only question.
2. `_vic_gtfs_station.py`, `h_stops`: register an evidence line for the numbered platform_code / replacement-bus counts. Affects only the stops.txt breakdown question.
3. `_vic_gtfs_service.py`, `h_transfer_empty`: "Flinders Street Station has N records" now "Stop 11214 (name) appears in N records" (scope accuracy). Affects only the min_transfer_time question.
4. `_vic_gtfs_service.py`, `h_day_exception`: clearer wording of the ignored-exceptions difference. Affects the Boxing Day and 28 December questions.

## Needs a run
- `python dev/audit/vic_gtfs.checks.py`: confirms zero-time link count, BON/FGS route seconds, per-day trip counts (4 Nov, 26 Dec, 28 Dec), route coverage on end-date services, transfers touching 11213/11214, and overnight first/last stop rows.
- `pytest 5.scripts/tests/test_vic_gtfs.py`: existing tests must still pass (no behaviour change to the calculators).
