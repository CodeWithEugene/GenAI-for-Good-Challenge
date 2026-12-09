# grdf_climate audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 17a24aeb | EVIDENCE | 80% | Answer logic OK (P011 under 4 MWh/yr, 125 MWh/month = 31.25x, check profile and unit, ratio is a GRDF-France aggregate). Fixed: P011 evidence claim was cut off at "(moins de"; now states the 4 MWh/year threshold. Added the PDF's "hot-water or cooking" use to the answer. French quotes checked against PDF page 4 and 5. |
| 29422909 | OK | 93% | Jul 2026 row 5386 / 5442 / 55 read from the CSV: 56 vs 55, mismatch 1 GWh, no reason assumed. |
| 377d1f5b | OK | 93% | PDF page 3 "Remarque" checked: 1986-2015 until Dec 2023, 1991-2020 from 01/2024. Translation correct. |
| 720e41c9 | OK | 90% | 24,748,592.78 / 2,318,107 = 10,676.2 kWh (10.68 MWh) recomputed by hand. Source row values not re-read from the 1 MB CSV (see Open questions). |
| 8d75f85c | OK | 88% | -5.54%, -3.98%, -1.62% recomputed from the packet figures; 2022 baseline. "Total consumption" read as residential total (the numerator). |
| aa54d895 | OK | 95% | Sums of the 12 monthly rows recomputed by hand: raw 224,951, corrected 232,846, ratio 103.51%. |
| bacc0272 | OK | 95% | Jan 2024: 40,429 / 40,524 / +94 (0.23%), corrected minus raw +95 (0.23%). |
| d3f45957 | OK | 95% | All 12 monthly corrections read; Feb 2024 +7,792 largest, no tie. |
| e9cec25c | WORDING | 82% | Figures right (224.95 TWh, 232.85 TWh, +7,895 GWh; corrections sum +7,894). Fixed: "because some months do not reconcile exactly" was wrong (only January 2024 differs); now names the month and the 1 GWh gap, with a row evidence line. |
| ebc720ee | OK | 90% | 10.68 vs 7.73 MWh per point, +38.19% vs Bretagne baseline recomputed by hand. |

## Open questions
1. 720e41c9, 8d75f85c, ebc720ee: the annual CSV rows (IDF and Bretagne, 2022 and 2023, Résidentiel) were not re-read from the 1 MB file; a single row per region/year/sector is assumed from the packet. Settled by: checks.py not written; compare the packet's "1 row" facts with the CSV.
2. e9cec25c: reference may quote the difference as +7,894 (correction column) instead of +7,895; both are now written.

## Changes made
1. 5.scripts/mqa/families/grdf_climate.py, sk_year: the mismatch months are computed once (`bad`, `gap`) and named in the fact and in the answer sentence instead of "some months"; an evidence line is registered for each mismatching month row. Affects e9cec25c (answer) and aa54d895 (fact text only, not in the answer).
2. 5.scripts/mqa/families/grdf_climate.py, sk_profile: evidence claim for the profile definition now states the MWh/year threshold; the answer adds the use from the definition (hot water or individual cooking) when the OCR text has it. Affects 17a24aeb only.

## Needs a run
- test_grdf_climate.py (existing tests): confirms the roll-up and profile code still run (new variables `rm`, `bad`, `gap`, `uses`).
- Check that the 17a24aeb answer reads "P011 covers low-consumption customers (mostly hot-water or individual cooking uses) using under 4 MWh per year" (depends on OCR finding "eau chaude"; if not, the clause is dropped).
