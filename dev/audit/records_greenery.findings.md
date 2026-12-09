# records_greenery audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 1340f4ba | MISSING | 80% | 114201+12000-350=125851, +851 vs 125,000: correct. Context's "2025 entry updated June 2025" was not written; now added. |
| 16ec7355 | OK | 85% | Planted 116,823, removed 2,622 (545+447+1008+329+184+109), net 114,201 all recomputed. June 2025 note added (low-value extra). |
| 1f444700 | OK | 85% | Cumulative sum 3460+19347+30784+43893+69675+114201=281,360; latest entry 114,201. June 2025 note added. |
| 5bb6e3a7 | OK | 88% | 114201-43893=70,308 = 25,782+44,526. June 2025 note added. |
| 7502cb43 | OK | 85% | 114.2%, 14,201 above. June 2025 note added. |
| 9e697cb0 | OK | 92% | 2024: 25,966 planted, 184 removed, net 25,782. |

## Open questions
1. 16ec7355/5bb6e3a7: unclear whether the reference mentions the June 2025 update; the extra sentence is source-grounded so low risk. Settled by: grader feedback only.

## Changes made
1. 5.scripts/mqa/families/records_greenery.py, retrieve: added `upd`/`upd_note` (update month parsed from the guide text at run time) and appended it to the answers for the hypothetical, benchmark, totals, cumulative-sum and change-between-entries branches when the year used matches the updated year; guide evidence claim now states it. Affects 1340f4ba, 16ec7355, 1f444700, 5bb6e3a7, 7502cb43; not 9e697cb0.

## Needs a run
- tests/test_records_greenery.py: confirm still passes and answers render the new sentence (regex `the (\d{4}) data\s+were updated in (\w+ \d{4})` must match the guide).
