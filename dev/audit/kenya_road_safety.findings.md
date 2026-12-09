# kenya_road_safety audit findings

All figures and page labels checked against the PDF page images (excerpt p.8, 9, 12, 13, 24-27; offsets and printed labels match PageMap).

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 0044bdd2 | OK | 88% | 2/0.46 = 4.35 before, 2.35 after, 46% = repair costs proxy for damaging driving (excerpt p.24 / printed 22). Verified. |
| 10005598 | WORDING | 85% | 550 and 1,060 correct. Added "from its 2012-2018 early findings" scope; evidence claim now names Nairobi and the period. |
| 1f2196ba | MISSING | 70% | Answer never said the draft's "Kenya" is wrong (bug: split()[-1] took text after the LAST "71%"). Fixed: now "not in Kenya as a whole". |
| 29606bcf | OK | 92% | 45,000/870,000 = 5.17%; 45,000/30,000 = 1.50; three counts stated (p.8-9). |
| 2a717a40 | OK | 90% | Pre-curfew offset plus speed response, excerpt p.27 (printed 25). |
| 39ebdbbd | OK | 90% | 46 vs 45.7 = 0.3 pp, rounding explanation; p.9 and p.13. |
| 41fbafa1 | EVIDENCE | 80% | Labels, legend title and ">5" red end verified on image. No evidence line for the legend; added one (legend title, red end ">5"). |
| 4d72e11f | OK | 90% | 25/77 = 32.47%, 52; reason from p.26 text. Verified. |
| 5f8d6e69 | OK | 85% | Private pamphlet no effect, public signs then effect, 25% = speeding alerts of lowest-performing companies (p.25). |
| 8be76725 | OK | 85% | No; two sources overlap in city and years, no de-duplication stated. The "45,000 = crash-report tweets" remark is true (p.9). |
| ac0f2f90 | OK | 88% | 35% of deaths (not stops), 20 m, early findings Nairobi 2012-2018, descriptive only. Evidence claim now carries the scope. |
| c68a97aa | OK | 92% | 125/255 = 49.02%, 130 outside. |

## Open questions
1. 8be76725: the "same crash can appear in both sources" is an inference (report is silent on overlap). Wording says "can", which is hedged. Settled by: reading the grader feedback if any; no run needed.

## Changes made
1. `5.scripts/mqa/families/kenya_road_safety.py`, `_pedestrians`: place lookup split on the first "71%" mention (was the last), so a draft claim naming the wrong place ("in Kenya") is called out. Affects the pedestrian question only.
2. same file, `_early_findings`: now returns (match, scope text) without registering evidence; `_pedestrians`, `_matatu_stop`, `_hotspots` put "early findings, RTCs in Nairobi 2012-2018" into their evidence claim. `_hotspots` answer also states the 2012-2018 early-findings scope.
3. same file, `_figure`: registers an evidence line for the colour legend (title and the red ">5" end).
4. `5.scripts/tests/test_kenya_road_safety.py`: added `test_headline_names_wrong_place_of_draft`.
(The earlier partial patch was reviewed and applied in substance; its hunks were verified correct.)

## Needs a run
- `pytest 5.scripts/tests/test_kenya_road_safety.py`: confirms syntax and the new test (answer contains "not in Kenya as a whole" and "2012-2018").
- Run the 12 questions and check the Figure 2 answer still prints the legend evidence line and that the hotspot answer reads well.
