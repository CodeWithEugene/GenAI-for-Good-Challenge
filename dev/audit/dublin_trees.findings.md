# dublin_trees audit findings

All 36 answers were checked against the packet, Analysis.md, SourceGuide.md, both metadata files, InspectionCosts.csv and the code paths. Grep was not available in this session, so counts in the large JSON files could not be recomputed independently here; the figures are consistent with each other (e.g. 16235 - 96 Height-0 = 16139; 16235 - 359 zeros = 15876; 15962 - 1029 = 14933; band lower-edge sum 134055 / 14933 = 8.977) and with the older expected notes, and `dublin_trees.checks.py` recomputes every figure from the raw JSON. No code was changed.

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 013024a7 | OK | 90% | Total, literal 1,003 vs 2 mixed-case, rule quoted. Extra "Griffith Ave (8)" is supported and cited. |
| 444c12be | OK | 90% | Top street, count, and "No, rank 2" all present. |
| 94e61108 | OK | 93% | 865 = 451 + 414. |
| 04bdf36c | OK | 93% | Both denominators stated; 7.03% and 7.47% (hand-checked from counts). |
| 6d57ac5d | OK | 88% | Both counts and the "No, categories not years" verdict. |
| 7b96f9b6 | OK | 90% | 18 and the not-a-zero rule, cited. |
| a40b495c | OK | 93% | Two separate counts. |
| a70e1b34 | OK | 92% | 3,648 / 259 / 7.10% (259/3648 = 7.100). |
| b9f0f184 | OK | 92% | 173 and 173 nonblank. |
| 18983a50 | OK | 88% | No coordinate columns, 1,241 null Street. |
| 302f2280 | OK | 88% | 61, 2 Fair, "No, not confirmed trees". |
| 70c29c7b | OK | 92% | 15,962 / 15,824 / 22 / 138. |
| 99ca2ec3 | RISK | 80% | Counts fine. The extra "40 labels are genus-only/unknown/non-tree" figure comes from a keyword heuristic the question did not ask for; if the reference lists a different number a judge could read it as a contradiction. Not changed (below 80% sure a change is better). |
| c487c2b9 | OK | 88% | 110 rows; 10 non-null BuildingNumber (100 null) = 11 values in the older notes, consistent. |
| e321b7aa | OK | 90% | No per-record date, portal dates not substitutes, guide cited. |
| 1f776d8e | OK | 90% | Act_height 15, Height 4, Age 0, and the Age=0 caveat. |
| 305d78ae | OK | 92% | Max 89, both Tree_codes, not justified to change to 8.9. |
| 5c2a53c3 | OK | 92% | 118 / 40 / 8, 16,069 left, not a census. |
| 78088205 | OK | 85% | Open-ended reasoning; answer cites own location text, no ownership field, partial dataset. |
| 9310d50e | OK | 92% | Yes, 359 total, 264 not Stump. |
| d52e8a63 | OK | 93% | 16,139 vs 15,876. |
| f5bf4d23 | OK | 92% | 743, 15 to 19.5, not a 4 m measurement. |
| 953f38f1 | OK | 90% | Bushy + Fairview, 550, 50 records; cap treated as inclusive. Street names printed lower-case as in the costs file. |
| 0af88b7d | OK | 90% | 8.72 / 2,453 / 8.83 / 30 removed; "not proof of bad measurements". |
| 289a8f13 | OK | 92% | Counts, means, which is larger. |
| 4e41abc3 | OK | 85% | Matched on Site_name = "Weston Park" (341, mean 7.54). Settled by checks line `4e41abc3 other fields`. |
| 536d820d | OK | 90% | 28.27 to 63.62 m², 4,456 records, not measured cover. |
| dd3d19ec | OK | 95% | 1,029 and 6.45%. |
| dddf2c7b | OK | 92% | 14,933, 8.98 m, no finite upper bound or exact mean. |
| 2bbd6309 | OK | 92% | 6,060 of 16,235 = 37.33%. |
| 5b0c8179 | OK | 90% | Two counts 32 and 10,143. |
| 7357a6a2 | OK | 92% | 0 nulls vs 10,143 blank after trim. |
| 823836bf | OK | 88% | Blank Location, Tree_locn "21" and "between 5/7", not mappable. |
| 65aae79b | OK | 82% | Open-ended; covers bands vs undocumented codes, different year and coverage. |
| 89bdc4d2 | OK | 85% | 518 and 181 (180 nonblank) both stated, covers either counting convention. |
| 9d24effd | OK | 92% | 451 vs 617, not the same group. |

## Open questions
1. 99ca2ec3: the "40 labels" figure is a heuristic count the question did not request. Settled by: checks line `99ca2ec3 distinct species` plus reading the label list; if the reference gives no count, consider dropping the number and keeping only the examples.
2. 4e41abc3: "Weston Park" is matched on Site_name only. Settled by: checks line `4e41abc3 other fields containing Weston Park` (if Location or Tree_locn also hold many Weston Park rows, the reference may count differently).
3. 89bdc4d2: 181 vs 180 depends on the reference's treatment of the one space-only Common_nam. Both are already written; no action expected.
4. All headline counts: not independently recomputed in this session (Grep unavailable); see Needs a run.

## Changes made
None. No code or test files were edited.

## Needs a run
- `python dev/audit/dublin_trees.checks.py` from the repo root. Each `CHECK <id-prefix>` line is an independent recomputation from the raw JSON; compare to the submitted figures in the packet. Any mismatch means the matching handler in `_dublin_trees_dcc.py` or `_dublin_trees_dlr.py` needs fixing.
- `4e41abc3 other fields` and `street strip() vs strip(" ") differ` decide whether the Weston Park scope and the Street trimming rule are safe.
