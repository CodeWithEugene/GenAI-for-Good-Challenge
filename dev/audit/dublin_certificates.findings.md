# dublin_certificates audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| fed8e8e3 | OK | 80% | IDs 935/852/935 checked in the three CSVs; Civic Offices is the only ID that changes, and no snapshot reuses 852 or 935 for another building (so the "fire station" cannot come from an ID match; the answer says so). Reference may phrase the cause differently (e.g. positional join). |
| 1f485499 | OK | 92% | Grep: 22 and 42 "Feature", 22 and 42 `"geometry": null`, no `crs`. Verdict No is correct. |
| 3ce08d55 | EVIDENCE | 85% | Answer text fine; the 100.91 value itself had no evidence line. Added a kgCO2 indicator evidence line (co2_note). |
| 6676a336 | OK | 93% | Only Swan Leisure (ID 448, C3, line 24) has a blank Previous Rating. |
| c179c7e1 | EVIDENCE | 90% | 46173 = 2026-05-31 re-derived by hand. Evidence claim now states the converted date. Analysis.md evidence now cites sentence-level locator and untruncated-at-word claim. |
| f6242c9d | OK | 85% | C2 -> D2; 158.34 -> 259.07, +100.73 (+63.62%); proxies re-derived (555,608.13 / 878,493.33). Heating-plus-electricity proxy is an extra not asked for; low risk. |
| be4f604e | WORDING | 88% | 22/22/42 and 22 common verified; 20 extra, 19 with Previous Rating (Swan blank) verified. Fixed the run-on "i.e." clause; added evidence for the common-cohort count and the 19-of-20 claim (counts()). |
| 6a0c9fc4 | OK | 88% | Simple means 165.42 and 173.41 (+4.83%) re-summed by hand; weighted means computed by code (fsum). |
| 81ab7dfe | WORDING | 85% | Totals recomputed by hand to within hand-arithmetic error of 37,573,009.07. Opening "No, not like for like" could read as contradicting the +22.57% all-rows rise; now "Only the raw all-rows total went up; like for like it did not." |
| 8720ea1f | OK | 92% | Civic Offices 8,231,241.28 -> 823,124.13; Markievicz 484.43 highest intensity, 68,837.50. Re-derived. |
| b7a5258c | OK | 92% | 854,514.86 and 3,396,858.06 re-derived. |
| e1ade73c | EVIDENCE | 88% | 12,406,111.82 / 11,628,099.34 / -778,012.48 / -6.27% re-derived. Evidence line previously quoted only the hypothetical-10% sentence; guide() now registers one line per Analysis.md sentence, so the proxy and percentage-denominator sentences get their own lines. |
| 06ac27b3 | OK | 90% | 2008: 12 months, 5,292,351 re-summed. |
| 08632a10 | WORDING | 92% | 2010 sum 5,785,469 re-summed, equals Totals. Yes/No question: answer now begins "Yes." (or "No." when disagreeing). |
| 0946babd | EVIDENCE | 92% | Peaks October 594,067 (2009) and July 532,181 (2010) verified. Added per-peak evidence lines (row and value). |
| 5368dab4 | WORDING | 85% | Joined the two clauses with a semicolon (was a run-on). Content unchanged. |
| e19d4f2f | OK | 88% | 4 populated, May-Dec blank, 1,760,368; Jan-Apr 2010 1,888,208; -6.77% verified. Like-for-like extra is correct. |
| e55936f2 | OK | 93% | Subtotals 1,888,208 and 1,760,368, -127,840, -6.77% verified. |

## Open questions
1. fed8e8e3: the "fire station" premise has no ID explanation in the data. Settled by: no check possible (the reference's explanation is hidden); the current answer states that no ID collision exists.
2. 3ce08d55: whether the reference expects an illustrative "if per m2 per year then ~4,123 t" figure. Not added (would be an unsupported assumption).

## Changes made
1. dublin_certificates.py, guide(): evidence locator is now "paragraph N, sentence M" with the claim cut at a word boundary (was a mid-word 88-char cut). Affects the Analysis.md evidence lines of every question in the family.
2. dublin_certificates.py, valid_until(): evidence claim states the converted date. Affects c179c7e1.
3. dublin_certificates.py, co2_note(): adds the kgCO2 indicator evidence row. Affects 3ce08d55 only.
4. dublin_certificates.py, counts(): adds evidence for the common-cohort count and the Previous Rating claim. Affects be4f604e (and any other counts() caller).
5. _dublin_certificates_answers.py: _counts punctuation; _totals verdict wording (81ab7dfe); compose_monthly Yes/No prefix on the recompute-total question (08632a10) and semicolon in the CO2 answer (5368dab4).
6. _dublin_certificates_monthly.py, monthly(): peak-month evidence lines (0946babd).

## Needs a run
- pytest 5.scripts/tests/test_dublin_certificates.py: syntax check of the edited modules; test_retrieve_does_not_crash_on_unknown_question exercises counts().
- Re-render the 18 answers and confirm the 81ab7dfe and 08632a10 openings and that no evidence tag is duplicated (R.ev asserts on duplicate tags).
