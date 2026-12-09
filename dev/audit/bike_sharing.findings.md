# bike_sharing audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 1677ccc8 | OK | 92% | Dates, yr map, 731 daily records all present; matches Readme. |
| 30fe1345 | EVIDENCE | 85% | Figures NEEDS RUN for the 76 affected dates (165 = 17,544 - 17,379 is certain). Evidence claim now states the 17,544 / 17,379 basis. |
| 629669a8 | OK | 93% | 17,379 vs 17,389, gap 10. |
| befcb93c | OK | 93% | Day instant 2 = 2011-01-02; hour instant 2 = 2011-01-01 hr 1 (checked in files). |
| 50e252e0 | EVIDENCE | 88% | 9.84 and 3.28 degC, gap 6.56 checked (temp 0.24 first row). Metadata evidence was cut before t_min/t_max; now 240 chars. |
| 76e8dde8 | OK | 93% | 0.81 -> 81%. |
| a19321b2 | WORDING | 82% | Readme 'springer' now glossed as spring so the spring-vs-winter contrast in the question is explicit. |
| d28c224c | OK | 90% | 0.1343 x 67 = 8.9981 (9.00); no unit stated. Last row verified. |
| 0e000229 | OK | 95% | 23 rows, hr 4 absent, cnt 1,834 verified by hand from hour.csv. |
| 35422437 | OK | 95% | 11 rows, hr 13-23, cnt 1,096 verified. |
| 7ed885b2 | OK | 92% | 2012-10-29, cnt 22 (2 casual, 20 registered), 1 hourly row (hr 0) verified. |
| a34b2f74 | WORDING | 92% | hr 5 absent; sum 8.36 verified by hand; 0.363478 / 0.348333; day temp 0.363478. Duplicate "On 2 January 2011" opening reworded. |
| 25f916dc | OK | 85% | 3 rows, mean 74.33 (NEEDS RUN to confirm count). Long but each clause supports a caveat. |
| 2d0f79df | EVIDENCE | 90% | Header-row evidence was cut at 80 chars and did not state the absence; now full column list plus "no station, location or availability column", day.csv header added. |
| 3bd94b72 | EVIDENCE | 93% | 89 x 0.5 + 1,029 x 0.2 + 2 x 15 = 280.30 verified from day.csv. Evidence now one locator per date with instant. |
| ee60e635 | EVIDENCE | 90% | 15 Sep 2012, 8,714, casual 36.26%. Readme evidence claim now quotes the cnt definition. |
| 20abdd42 | EVIDENCE | 93% | 64.88% growth. Evidence now one locator per yr with instant range and record count. |
| 29d5566f | OK | 88% | Totals and 0 mismatches (NEEDS RUN to confirm). |
| 634441d4 | OK | 90% | Identity holds. |
| 8bf7bd6f | OK | 92% | September 2012, 218,573. |
| 475a06f0 | OK | 85% | hr 17 weekdays 525.29 (262,120/499 consistent), hr 13 other days 372.73; NEEDS RUN. |
| 4fa4902f | OK | 92% | 4,584.82 and 4,330.17 consistent with sums/dates. |
| 77a19e2e | EVIDENCE | 93% | holiday=1, weekday=2, workingday=0 verified. Readme holiday evidence was cut at 88 chars; now 240. |
| f35043c9 | OK | 90% | 262,120 / 499 = 525.29; / 500 = 524.24; 2012-10-29 verified as the date with no hr-17 row. |

## Open questions
1. 30fe1345: 76 affected dates unverified by hand. Settled by: checks.py `CHECK 30fe1345 affected dates`.
2. 475a06f0 / 25f916dc / 29d5566f: derived counts and means not hand-recomputable (large file). Settled by: matching checks.py lines.

## Changes made
1. `bike_sharing.py`, `h_missing_global`: evidence claim states the 17,544 possible pairs / 17,379 rows basis. Q 30fe1345.
2. `bike_sharing.py`, `h_annual`: one evidence locator per yr with instant range. Q 20abdd42.
3. `_bike_sharing_demand.py`, `h_budget`: per-date evidence with instant. Q 3bd94b72.
4. `_bike_sharing_demand.py`, `h_extreme_day`: Readme evidence claim quotes cnt definition. Q ee60e635 (and 7ed885b2 path only if wording matches "unique").
5. `_bike_sharing_demand.py`, `h_date_flags`: Readme claim limit 88 to 240 chars. Q 77a19e2e.
6. `_bike_sharing_docs.py`, `h_station`: full header evidence incl. day.csv, no-station tail; `nost` now checks both files. Q 2d0f79df.
7. `_bike_sharing_docs.py`, `h_denorm`: evidence quotes up to 240 chars so the t_min/t_max rule is stated. Q 50e252e0 (also 76e8dde8, d28c224c, same helper; those descriptions are short).
8. `_bike_sharing_docs.py`, `h_var_mean`: answer opening reworded. Q a34b2f74.
9. `_bike_sharing_docs.py`, `h_season`: 'springer' glossed as spring. Q a19321b2.

## Needs a run
- `python dev/audit/bike_sharing.checks.py`: each line decides the matching Open question.
- `pytest 5.scripts/tests/test_bike_sharing.py` to confirm the edited handlers still run (no calculators changed, so no new test).
