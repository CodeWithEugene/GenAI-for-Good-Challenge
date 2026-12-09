# ubem_stock audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 1724856f | EVIDENCE | 85% | -93.28% rechecked from lines 3/4 (616.898 and 41.451); 16 of 22 inputs differ rechecked by hand. Evidence now lists per-parameter values (HVAC and the five cited inputs). |
| 1f683eb8 | EVIDENCE | 88% | Figures consistent (215.53, 215.51, 0.01). The all-row mean had no evidence line; added. |
| 675135cc | OK | 90% | Mapping A1..G to first letter is consistent; 0 disagreements. Count NEEDS RUN to confirm. |
| cd0ab38e | EVIDENCE | 85% | Means and difference consistent. The other-input means had no evidence line; added. |
| 26d00e48 | OK | 93% | Hand check: (13009.29/0.8x1.1 + 6813.844x1.83)/107.69 = 281.89. |
| 6bacba06 | OK | 85% | 319.98+2335.5-1233.25 = 1422.23; gap 61.65 (reported higher). Observed 5% PV pattern correctly not asserted. |
| 884b9cbd | OK | 90% | 13009.28 vs 13009.29, gap 0.01. |
| f3229933 | OK | 88% | No; double counting; about 2.00x. |
| 0c1794db | OK | 92% | 4 values; row counts sum to 812,636; header column letters verified (U). |
| 332b362d | OK | 92% | Header positions (V=22, Z=26) verified by hand against the CSV header. |
| 4f8a6762 | OK | 92% | 812,636 data rows, fewer than a million, simulations not surveyed homes. |
| e09a874e | OK | 92% | Counts sum to 812,636. |
| 0e5910dd | OK | 90% | Unit 'kWh/year' flagged as not an area unit. |
| 3f57d36f | OK | 92% | Headcount, unit Person. |
| 50c85974 | WORDING | 92% | Answer correct, but evidence claim read "np.float64(0.0) to 1233.25". Fixed in D.val. |
| ee1d88fb | OK | 85% | Counts consistent (30,960 + 162,061 = 193,021; inside 619,615). NEEDS RUN for exact counts. |
| 125fe809 | OK | 92% | 7 x 160.5 = 1123.5 W; x2670 h = 2,999.745 kWh -> 2,999.75 (HALF_UP). |
| 300bf545 | OK | 93% | Hand check: 1192.07 kWh useful, 1490.09 kWh input. |
| 7320ef84 | OK | 95% | 80.25 L/day, 29,291.25 L/year. |
| c718ec3d | OK | 95% | 12.36, 20.60, +8.24 m2. |
| 3534cde7 | OK | 80% | 11,081 excluded, 9,261 kept of 20,342. NEEDS RUN (counts not checkable without code). |
| 5fece190 | OK | 82% | 20,342. NEEDS RUN. |
| 8ae7968d | OK | 82% | Ranks 36/37 logic sound (13.672 vs 13.674 both round to 13.67; lower line wins). NEEDS RUN. |
| ff5faa73 | OK | 85% | Line 6944, 11.154206... NEEDS RUN. Answer shows the raw value before the 2 dp value, acceptable. |

## Open questions
1. 6bacba06: the reference might name the 5% PV pattern; we deliberately do not assert it. Settled by: nothing runnable; the ReadMe documents no such factor.
2. 3534cde7/5fece190/8ae7968d/ff5faa73: the shortlist counts and ranks come from the previous run and could not be re-derived by hand. Settled by: checks.py lines `CHECK shortlist ...`, `CHECK 36th ...`.

## Changes made
1. `5.scripts/mqa/families/_ubem_stock_data.py`, `val`: numpy float scalars with integer values (e.g. 0.0) printed as `np.float64(0.0)`; now converted with `float()` first. Affects 50c85974 (evidence claim) and any unit/overview facts that print integer-valued column minimums.
2. `5.scripts/mqa/families/ubem_stock.py`, `means`: added evidence line for the all-row mean and equal-weight figure (1f683eb8), and for the group means of the other inputs quoted in the causal caveat (cd0ab38e).
3. `5.scripts/mqa/families/_ubem_stock_calc.py`, `line_change`: added per-parameter evidence lines with both line values for the named parameter and the five inputs quoted (1724856f).
4. `5.scripts/tests/test_ubem_stock.py`, `test_parsers`: assert on `D.val` for numpy floats.

## Needs a run
- `python dev/audit/ubem_stock.checks.py`: confirms HVAC counts (ee1d88fb), shortlist count/exclusions/lowest line/36th record (3534cde7, 5fece190, 8ae7968d, ff5faa73), rating disagreements (675135cc), weather means and renewable means (1f683eb8, cd0ab38e).
- `pytest 5.scripts/tests/test_ubem_stock.py`: confirms the `D.val` test and that the new `R.ev` calls raise no errors (the `R.ev` tag uniqueness assertion).
