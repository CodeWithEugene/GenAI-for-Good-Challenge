# uci_enb2012 audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 4d96b5e9 | OK | 92% | Codes 2-5 and "no legend" confirmed in CSV and Metadata.json. |
| 5681338e | OK | 93% | 192 groups x 4 consistent with the CSV grid. |
| 78c765f9 | OK | 93% | 16 pairs, X8=0 only with X7=0 (48 rows), checked in CSV. |
| 9c6c053b | OK | 95% | 110.25/514.5 = 21.43%; 514.5-404.25 = 110.25. |
| a917ea1a | OK | 90% | Identity holds on rows spot-checked; full count in checks.py. |
| b31a0aa5 | OK | 92% | One X2 per X1, 64 rows each. |
| 094b1a00 | OK | 93% | Rows 50, 98, 146, 194, 242 re-read; mean 24.376; X8 mismatch stated. |
| 24e7193a | OK | 96% | Rows 554-746 re-read; min 16.08 at row 650, no tie. |
| 4bae11fa | OK | 96% | Rows 74 and 554: 10.36 -> 14.52, +40.15%. |
| 6c3d4728 | OK | 94% | Tie alpha 0.4 recomputed by hand, score 8.97. |
| 7d20894b | OK | 95% | Scanned all 768 CSV Y2: only rows 26 and 28 are <= 11. |
| f41b77bf | OK | 93% | Rows 28 and 26 only. |
| 53989afc | OK | 96% | Rows 530-533 re-read; spread 0.27. |
| 5d8c502c | OK | 96% | S values recomputed: 32.815, 32.80, 32.66, 32.785. |
| 70c7007e | OK | 96% | Rows 26-29 re-read. |
| 1dcc2703 | OK | 88% | Only row 32 differs (6.366 vs 6.37) per author notes; CSV matches rounding. |
| c249ed1f | OK | 92% | I32 = 6.366 vs CSV 6.37, 0.004. |
| cea935a4 | OK | 94% | units null for all variables. |
| 3f9efa94 | OK | 82% | Sum 17,131.93 not hand-verifiable (workbook native); in checks.py. |
| ab07606c | RISK | 65% -> 78% | Answer gave an unqualified "increase of 17.94" although X5 groups contain different building shapes (X1-X4). Fixed: caveat now added. Means/counts need a run (checks.py). |
| bdc783c6 | OK | 88% | Row 55 equal (29.87); count 100 in checks.py. |
| b4bd486a | OK | 90% | Matches expected note on A1:L1297 extent. |
| c40b8c03 | OK | 90% | Same. |
| f73f91fd | OK | 93% | 12 templates x 64. |

## Open questions
1. 3f9efa94 / bdc783c6 / ab07606c: figures depend on workbook native values (not hand-recomputable). Settled by: checks.py lines `3f9efa94`, `bdc783c6`, `ab07606c`.
2. ab07606c: whether the reference mentions the different-shape confounding. Settled by: not checkable; the added caveat is a true computed statement.

## Changes made
1. 5.scripts/mqa/families/_uci_enb2012_answer.py, `_answer_compare`: the "not a matched comparison" sentence is now also emitted when the question does not ask about matching but the two compared groups differ in other features (previously gated on wording only). A matched unasked comparison still adds nothing. Affects only the filtered comparison route: ab07606c (new caveat); 4bae11fa (matched, unchanged); 094b1a00 (asks matching, unchanged).

## Needs a run
- `python dev/audit/uci_enb2012.checks.py`: confirms sum 17,131.93, Y1>Y2 = 100 (1 equal), X5 means 13.34/31.28 with n = 384 each, 0 identity violations, Pareto rows [26, 28]. ab07606c's new sentence should read "It is not a matched comparison: X1 ... also differ".
- Existing tests in 5.scripts/tests/test_uci_enb2012.py (no new calculator added, so no new test).
