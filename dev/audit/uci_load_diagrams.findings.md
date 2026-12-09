# uci_load_diagrams audit findings

Figures were cross-checked by arithmetic against the packet and by reading raw CSV lines (2011-01-01 start, 2012-03-25 01:00-02:45 block). Nothing was executed.

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 4dbd5921 | EVIDENCE | 88% | Answer correct (MT_003 1.74 kW nonzero, MT_162 0.00, 2 of 8 nonzero). Label-row evidence claim now states the values. |
| 9485d254 | EVIDENCE | 90% | 8 zeros, 4 inside 01:00-02:00, 4 at 02:00-02:45: matches raw rows. Evidence claim now states zero count. |
| a56ab945 | OK | 85% | Matches publisher sentence 4. |
| ae4e61f8 | OK | 85% | Both days 96 rows, publisher 23 h vs 25 h. |
| 2c2bb10d | EVIDENCE | 85% | 164.34 vs 179.28 kW; evidence claim now states both means. |
| 4e8a831e | RISK | 85% | Removed the monthly min/max ranges (no evidence line, padding). Core figures and "No" kept. |
| 75a152e3 | OK | 92% | -718.19 kWh, -9.54% rechecked by hand. |
| bb5eeaf3 | OK | 90% | Best feasible: MT_200 alone 1,120.99 kWh; MT_125+MT_162 1,007.54 kWh; others over budget. |
| 1b5c617d | OK | 92% | 8 vs 370. |
| 54bf8891 | OK | 90% | 35,136 rows, leap year, no duplicates. |
| cd9a942f | EVIDENCE | 88% | Evidence claim now names the two exception dates (95 rows and 1 row). |
| f622b025 | OK | 80% | "Label marks end of interval" is an inference (start at 00:15); the first/last timestamps are exact. |
| 43979b89 | EVIDENCE | 92% | Evidence claim now states peak kW and label. |
| 828abd00 | OK | 93% | 9,392.10 kWh. |
| cc0f0c5f | EVIDENCE | 92% | 391.34 kW mean; 97.83 kWh per quarter-hour. Evidence claim now states mean and energy. |
| d8839dcf | OK | 90% | 158.01 kW, 39.50 kWh. |
| 12a9ebdb | WORDING | 88% | Displayed components (189.03 + 1,954.20) sum to 2,143.23 but total is 2,143.24 (rounded once at the end, per Context). Added a one-clause note. Evidence claim now states kWh per band. |
| 178eba84 | EVIDENCE | 90% | Peak 1,605.64 kW at 18:45; sum of maxima 1,682.72 kW. Per-client evidence claims now state max kW and label. |
| 62cce95b | OK | 90% | No; excess 5.64 kW at 18:45. |
| 7d5799b2 | OK | 90% | 2,888.41 kWh removed. |
| 1e95c9f4 | EVIDENCE | 88% | First positive 2013-01-01 00:15:00; evidence claims now state the kW values. |
| f187afa6 | OK | 90% | No identifying fields. |
| f5de2d14 | EVIDENCE | 80% | Last positive 2014-12-18 12:45:00. The "longer earlier zero run" clause had no evidence line; one was added. |
| fdad4079 | WORDING | 85% | "zero until <timestamp>" was ambiguous; now "before its first positive value at <timestamp>". Evidence claim now lists zero counts per client. |

## Open questions
1. 4dbd5921: the publisher sentence says zeros "for all points", but MT_003 and MT_279 are nonzero at 01:00-01:45 on 2012-03-25. The answer says "not literally true in this file"; the reference may phrase it differently. Settled by: nothing to run; the reference is hidden.
2. 2c2bb10d / 9485d254: 4 MT_162 zeros at 02:00-02:45 are not explained by the publisher's note. Answer states them as outside the window without explaining; unknown whether the reference gives a cause.

## Changes made
1. `5.scripts/mqa/families/uci_load_diagrams.py`, `_day_line`: evidence claim chosen by question wording (peak, zero, mean, default energy) so it states the value the answer uses. Affects all questions with one client and a date.
2. `uci_load_diagrams.py`, `_tariff`: evidence claim states kWh per band instead of "rows used".
3. `_uci_load_topics.py`: richer evidence claims in `_label_values`, `_per_date`, `_zero_counts`, `_profiles` (first/last positive values, evidence line for the longest interior zero run).
4. `_uci_load_answer.py`, `_compare`: dropped the monthly range clause from the retrofit answer.
5. `_uci_load_answer.py`, `_tariff`: note that the total is rounded once at the end.
6. `_uci_load_answer.py`, `_missing`: clearer wording for the leading zero blocks.

## Needs a run
- `pytest 5.scripts/tests/test_uci_load_diagrams.py` plus a pipeline run of the 24 questions of this family, to confirm no syntax or runtime errors from the edits (none of them could be executed here).
- After the run, check that the 4e8a831e answer still reads well without the ranges, and that evidence claims stay under about 90 characters (the zero-count claim for fdad4079 is about 100).
