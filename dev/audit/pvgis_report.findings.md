# pvgis_report audit findings

Every figure below was checked by eye against the PDF pages (physical pages 5 to 23) and recomputed by hand. Nothing was executed.

| ID | Verdict | Confidence of full marks | Notes |
|---|---|---|---|
| 0d64fd67 | OK | 90% | p.14: 1300/166536 = 0.7806 -> 0.78%; 8670/140232 = 6.1826 -> 6.18%. Verdict "No" with the sentence "no NaN ... in ERA5LandPlus, but some were found in the original files of both SARAH versions". |
| 23c0498d | OK | 95% | p.13: released 22 September 2024; datasets up to the year 2023. |
| 701a5247 | OK | 90% | p.15 Table 2: satellite 5 km unchanged, reanalysis 31 km unchanged; 9 km belongs to the T2m/wind row. |
| a93c1a07 | OK | 92% | p.9 "taken offline", p.14 "has now been removed", Table 2 "NREL NSRDB removed". |
| c14dc2ce | OK | 95% | 2005-2020 = 16 years, 2005-2023 = 19 years, 3/16 = 18.75%. |
| d400e19a | OK | 90% | p.13 and p.14: 25 km; 10 km inside, 30 km outside; coverage is not quality. |
| f10ceec8 | OK | 88% | p.9 and p.13: 5.2(.1) still usable, 5.1 removed from GUI and API / decommissioned. |
| 350ff8f9 | EVIDENCE (fixed) | 85% -> 90% | Answer correct (p.18: MABE < 1% in almost all cases, modern cSi, vs over 3.5%; under review; updated once published). The roll-out sentence "Once published, the online PV performance model in PVGIS will be updated." was used in the answer but had no evidence line. Now cited. |
| 8b1ec48a | OK | 90% | p.18: SRMT-3 DEM, 90 m x 90 m, hills or mountains only; buildings must be inserted manually per case. |
| fd1d8d3c | OK | 88% | p.20: July 2024 approval, goal mid-2025; p.23: web-API on a development server. |
| 241eb132 | OK | 90% | p.12: 69% -> 54% = -15 percentage points, -15/69 = -21.74%. Written as "-15.00 percentage points" (Context asks two decimals for derived percentages); acceptable. |
| 380ee610 | OK | 92% | p.11 footnote 2: all views from the same IP address per day, including spiders. |
| 44e888ea | OK | 93% | p.11: 1 billion -> 819 million = -18.10%; 6 -> 7.4 million = +23.33%; opposite directions. |
| 4a234914 | OK | 90% | p.13 Table 1, 2024 column: API 33, Total 194, 33/194 = 17.0103 -> 17.01%; Inbox (pending allocation) 19. |
| 6dce37d5 | OK | 90% | p.12: 11.4 x 12 = 136.8 -> 137; 137/12 = 11.42 -> 11.4; measurement-method caveat quoted. |
| eccb78f2 | OK (minor RISK) | 85% | p.11: 819 million / 7.4 million; p.23: 963 million / 6 million up to December 2024. The trailing "hints" clause (abstract closer to 3.1; 6 million equals 2023) is true and hedged, left in place. |

## Open questions

- eccb78f2: whether the judge reads the "hints" clause as leaning towards one pair. It is factual (abstract p.5, section 3.1 p.11) and explicitly says "not a resolution", so I did not remove it. Nothing to run; a judgment call only.
- 350ff8f9: the new evidence line relies on the sentence splitter producing "Once published, the online PV performance model in PVGIS will be updated." as its own sentence. The new test `test_calibration_cites_rollout_sentence` settles it when the suite runs.

## Changes made

- `5.scripts/mqa/families/pvgis_report.py`, `calibration`: `upd` is now obtained with `c.cite(...)` instead of `find(...)`, so the "Once published ... will be updated" sentence gets a fact line and an evidence tag (PDF page 18, section 4.2). Answer text is unchanged.
- `5.scripts/tests/test_pvgis_report.py`: added `test_calibration_cites_rollout_sentence`.

No checks script was needed.
