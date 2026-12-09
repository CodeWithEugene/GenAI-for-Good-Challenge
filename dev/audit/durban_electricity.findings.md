# durban_electricity audit findings

Workbooks cannot be read here; figures were re-derived by hand from the numbers in the packet (all arithmetic agrees) and the dictionary PDF, catalogue and SourceGuide were read in full. Cell values themselves are NEEDS RUN (checks.py).

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 285f7282 | OK | 93% | 6,837 and 7.08% (6837/96541) correct; B10/B11 evidence |
| 2f0c8d1a | OK | 92% | 10 records, labels, header 'Average FBE claims per year' |
| 34e9567c | OK | 92% | 15/16 = 125,304 |
| 605fad4c | OK | 88% | 64,385.72; verdict not-invalid-because-average consistent with the source header |
| 0281d61c | OK | 93% | 22.94% and -7.58% re-derived |
| 76163b71 | OK | 92% | 103,378/768,064 = 13.46%; caveats grounded in catalogue and dictionary |
| e626d735 | OK | 93% | 13,275.22 kWh per account; No, with catalogue/dictionary basis |
| 1d73f7b8 | OK | 88% | No; months not defined anywhere in the files |
| acd38301 | WORDING | 93% | Content right (blank, not zero; 5.00% reported). Fixed grammar "...cells are blank" so both fields read cleanly |
| e107d082 | OK | 90% | 41 records, 1978/1979 to 2018/2019, used range note |
| 7fe12ae7 | RISK | 92% | Figures right (-1.99%, +1.32%, +3.01 pp). Raw 15-digit stored fractions were written though the question did not ask; now only when the question mentions stored/fraction/ordinary percentage |
| 8457add5 | OK | 93% | 5.00% vs 4.97%, source figure retained |
| 9c31aaef | OK | 92% | 2007/2008, 11,163.19 GWh |
| ab945b47 | OK | 92% | 0.76%; stored fraction still shown because the question mentions it |
| c667a09c | OK | 90% | 7.93% pooled vs 7.92% simple average |
| d808f079 | OK | 93% | 714.83 GWh, 6.48% |
| c57af44e | OK | 90% | 4.23%, no preceding record |
| deb66739 | OK | 90% | 1,585,122 to 1,585,060, -62 kVA, stored 0 |
| f6c07c4f | OK | 90% | 2008/2009, 1,897,005 kVA |
| 30a08018 | OK | 85% | kVA vs kWh and monthly load-factor limits; illustration 11,376.48 million kVAh re-derived |
| 505ad393 | OK | 92% | 1,690,921.58 kW re-derived |
| 2fa84d08 | OK | 88% | 2014/2015 to 2017/2018 qualify (strict > 7%, >= 700,000); near-miss list is extra but true |
| 046cefe8 | OK | 93% | 149 meets, 150 fails (strictly less than 150) |
| f7150f4c | OK | 90% | No; tariff missing; catalogue resources not supplied |

## Open questions
1. 30a08018: reference may want only the single limitation (apparent vs real power); our extra illustration (kVAh vs purchases) and the "load factor blank for 1978/1979" clause are true but unrequested. Settled by: no run can decide; left unchanged.
2. 2fa84d08: the "Excluded because they fail one condition" sentence lists near-misses only. Settled by: CHECK screen line (confirms the 4 labels).
3. All: stored cell values (B10/B11 etc.) and rows 43-53 empty. Settled by: checks.py CHECK lines.

## Changes made
1. `5.scripts/mqa/families/durban_electricity.py`: moved `h_power`, `h_kwh_from_kva`, `h_per_account`, `h_revenue` unchanged into new `_durban_electricity_units.py` (file was 588 lines, limit 500; now 477). Affects no answer text.
2. `durban_electricity.py`, `h_pair`: the "spreadsheet stores this growth as the fraction ..." clause is added only if the question mentions stored/fraction/ordinary percentage. Affects 7fe12ae7 (clause removed); ab945b47 unchanged.
3. `durban_electricity.py`, `h_blank`: answer grammar ("the X (cell) and the Y (cell) are blank"). Affects acd38301.
4. `5.scripts/tests/test_durban_electricity.py`: assertion for change 2.

## Needs a run
- `python dev/audit/durban_electricity.checks.py`: compare each CHECK line to the figures above (FBE rows, 41 rows and empty tail, 1978/1979 blanks, kVA values, pooled/average loss, screen labels).
- `pytest 5.scripts/tests/test_durban_electricity.py` (import of the new helper module and the new assertion).
