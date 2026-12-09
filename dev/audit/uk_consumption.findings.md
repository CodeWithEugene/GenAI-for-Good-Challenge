# uk_consumption audit findings

Cells could not be opened (XLSX/ODS, no execution); figures were cross-checked by hand arithmetic against the packet retrieval text and code logic.

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 08a9074e | OK | 88% | Verdict No, weighted-of-medians vs combined median, range, exact mean all present. |
| 185c14fc | OK | 88% | Median as typical, mean, median, +11.78% all present. "right-skewed" is an inference, mild risk. |
| 1d6a4082 | OK | 90% | Difference 8,704.6 kWh and ratio 2.32 (stored values, intermediate precision kept). |
| 3127a6d0 | OK | 90% | 211.99 TWh, scoped to the sample. |
| 45ef6630 | OK | 90% | 241.75 MWh, GBP 16,922.78 recomputed by hand. |
| 5a6fdc12 | EVIDENCE | 90% | Evidence claims were truncated before the dates. Now state the dated period. |
| 95a0bbc8 | EVIDENCE | 88% | Note 1 claim cut before "combined from 2011"; table claim cut. Claim lengths raised. |
| 9ee9edec | EVIDENCE | 90% | Range evidence (A21) claim truncated before the 100 to 50,000 / 25,000 kWh limits. Now states them. |
| b8a01e53 | MISSING | 80% | Caveat added: separate geographic workbooks, different population bases, sample means. Cover-sheet A20 (both workbooks) and SourceGuide evidence registered. |
| bc6e84f3 | EVIDENCE | 85% | Subtotal figures had no own cell evidence (only B27, L27). Now one locator per subtotal with its component cells. |
| d649ff0a | WORDING | 85% | Raw float repr 11191.38595410471 in answer replaced by 11,191.4 kWh; rule evidence claims (A25/A26) now state the rounding rule and the 2020 change. |
| ff20fcab | OK | 90% | 9,130.2 kWh and 11,525,188 homes. Note 1 evidence is irrelevant but harmless. |

## Open questions
1. b8a01e53: whether the reference wants a comparability caveat at all. Settled by: the reference text; low cost if not needed.
2. 95a0bbc8: stored cells G27/R27/AC27 assumed to hold the "[no data]" marker; the packet retrieval says so, not independently opened.

## Changes made
1. `uk_consumption.py`, `sk_periods`, `sk_rounding`: evidence claims now quote the dated period / rounding rule instead of a truncated first 88 characters. Q5a6fdc12, d649ff0a.
2. `uk_consumption.py`, `_cat_lines`: claim limit 88 to 130 characters. Affects every lookup-style evidence line (95a0bbc8, 08a9074e not, others through sk_lookup).
3. `uk_consumption.py`, `sk_compare_geo`: registers cover-sheet population evidence and calls the SourceGuide note on separate workbooks. b8a01e53.
4. `_uk_consumption_text.py`, `ans_compare_geo`: extra caveat sentence (no data values). b8a01e53.
5. `_uk_consumption_text.py`, `method_notes`: A21 evidence claim states the permitted ranges (parsed). Affects 3127a6d0, 9ee9edec.
6. `_uk_consumption_text.py`, `table_notes`: Note claim length 70 to 130. Affects 95a0bbc8, ff20fcab.
7. `_uk_consumption_text.py`, `ans_rounding`: answer shows 1-dp value not float repr. d649ff0a.
8. `uk_consumption.py`, `sk_subtotals`: evidence split into the total cell plus one locator per subtotal and its components. bc6e84f3.

## Needs a run
- `pytest 5.scripts/tests/test_uk_consumption.py` to confirm no syntax or assertion breakage (asserts on "9,130.2 kWh", "Verdict: No", etc. are unaffected by the edits).
- Re-render b8a01e53, bc6e84f3 and d649ff0a to read the new evidence lines.
