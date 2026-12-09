# dft_road_casualty audit findings

Figures could not be recomputed (no execution, CSVs too large to read); logic, filters and wording were checked against Analysis.md and the guides. Figure checks are in `dev/audit/dft_road_casualty.checks.py`.

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 4bbadf49 | OK | 88% | Calendar-date Sunday, [00:00,02:00) via string compare; No-move verdict from Analysis.md. Count needs run. |
| 8da04745 | OK | 85% | Date parsed day/month/year ("30March" handled by `\s*`). No-UTC verdict matches Analysis.md. |
| 95e3380b | OK | 92% | Weekday names verified by calendar (Thu 3 Apr, Tue 4 Mar 2025). |
| e6b6f2b8 | OK | 90% | Mapping day code via guide labels; 0 mismatches. |
| 5f4214ba | OK | 90% | Ages 0-15, -1 missing, 0 kept. |
| 6bcde794 | OK | 92% | 727/6061 = 11.99%, 727/5936 = 12.25%. |
| ae16906e | OK | 85% | Windows/days parsed from Analysis.md; start incl., end excl. |
| b31d5ecd | OK | 88% | Pedestrian share + "not verified school-journey" caveat. |
| 20560b39 | WORDING/MISSING (fixed) | 85% | Description now also states the guidance's NIBRS-uncertainty caveat and publication context (2022 report, upgrade to official statistics), as Analysis.md asks to retain the historical context. |
| 23b0c7c2 | OK | 92% | Decrease, -43.11. |
| 8d0b8fd5 | OK | 90% | 734.04 + 58 = 792.04, fatal rows zero explained. |
| a3497c6c | OK | 90% | Shares and Hampshire lower IBRS share. |
| 3bca02ef | OK | 85% | Three changes, event year 1998, effective 28/09/2022, not a new 2022 collision. |
| 9b9f36d6 | RISK | 70% | Gives both 127 (as stored) and 608 (rebuilt); both labelled, so covered whichever the reference uses. |
| adf804e8 | OK | 85% | Two cautions with quoted sentences. |
| c8c2bd93 | OK | 90% | Cites SourceGuide.md (SRC_ec619d0d86cc, same organiser family, not in the Source_IDs list). |
| 19015b3f | EVIDENCE (fixed) | 88% | Added data-guide evidence for casualty_class and vehicle_type decodes. |
| 52e3ea7a | OK | 85% | 190 casualties / 184 collisions vs 247 vehicles; reason given. |
| ae2da702 | OK | 90% | 247 / 246. |
| ae4f7601 | OK | 85% | 481 rows; two spec-dependent labels; extra casualty_type 33 statement is computed. |
| 12ab2471 | OK | 85% | Cannot rank; missing items named. |
| 2b40448a | OK | 90% | 308 vs 286, difference 22. |
| 371cf691 | OK | 90% | 829 of 1,169 = 70.92%. |
| e8578025 | OK | 88% | 1,343 collisions, 1,361 vehicle records (vehicle_type 11 only). |

## Open questions
1. 9b9f36d6: does the reference count 127 or 608 distinct collisions? Settled by: checks.py "CHECK 9b9f36d6" line (year+ref count).
2. e8578025 / eadef066 questions: "bus or coach" taken as vehicle_type 11 only (minibus excluded and noted). Settled by: checks.py "CHECK eadef066" line.
3. 8da04745: could the reference expect the BST/GMT hour-shift explanation? Analysis.md forbids inventing transition rules, so left as is.

## Changes made
1. `_dft_road_casualty_tables.py`, `_severity_answer` + new `_guidance_caveat`: after the "describe the adjusted number" sentence, adds one sentence on NIBRS uncertainty (share of NIBRS records computed) and the publication context/status, parsed from the guidance text. Affects only severity questions that ask to describe/interpret/call/mean (20560b39).
2. `_dft_road_casualty_time.py`, `record`: registers data-guide evidence for casualty_class and vehicle_type of looked-up records (19015b3f).
3. `tests/test_dft_road_casualty.py`: new test for the guidance caveat.

## Needs a run
- `python dev/audit/dft_road_casualty.checks.py`: every CHECK line should equal the submitted figures (172; 52; 64/65; 0 mismatches; 727/125/10/6061; 225/208/155; severity 677/734.04/58 and 949/905.89; revisions 824/127/608; bus 1361/1343; 481).
- `pytest 5.scripts/tests/test_dft_road_casualty.py` (new test `test_severity_description_carries_guidance_uncertainty`).
