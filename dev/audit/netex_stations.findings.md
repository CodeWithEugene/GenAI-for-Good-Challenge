# netex_stations audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 1dc0217e | OK | 85% | 7 added, 1 removed, net +6, gross 8, net-not-installations caveat all written. Spot-checked lines 156301 (new) and 93258 (old, escalator "Définitivement arrêté"). Totals 2,537/2,543 not re-countable without a run (checks.py). |
| 15328645 | MISSING | 80% | Verdict, XML flag on all 2,543, CSV KO, "non fonctionnel" all correct (line 1083, 190345 verified). The metadata caveat (state updated hourly, not contractual) was only in a note, not in the answer sentence. Added a sentence, built from status-metadata.json at run time. |
| 201d819f | EVIDENCE | 80% | Answer correct and complete (flag true/true/partial verified at 189556-189561; 4 quays with station centroid and Description verified at 190375-190464). Evidence for the flag lacked MobilityImpairedAccess, and quay evidence did not state the coordinates or the Description quoted in the answer. Fixed. |
| 1c02e517 | OK | 92% | Line 3666 verified: 06:35-18:50 (735 min) vs holiday 10:40-21:55 (675 min); single interval each, difference -60 min. |
| 11d58094 | OK | 88% | Counts 2,792 / 0 / 8 / 2,800 agree with the author's cross-check; not re-countable here (checks.py). Uses csv module so quoted multi-value fields are safe. |

## Open questions
1. 201d819f: the reference may rest its "source-specific reason" on only one of KO lifts or quay-equals-station coordinates. Both are in the answer; nothing to change. Settled by: the scoring result.
2. 1dc0217e, 11d58094: totals are not independently re-counted. Settled by: `python dev/audit/netex_stations.checks.py` (expect 2537 2543 7 1; 2792 2792 2800 2792 0 8; status active on 2543).

## Changes made
1. `5.scripts/mqa/families/netex_stations.py`, `_metadata_notes`: the metadata evidence claim now says the state is updated every hour and not contractual (when the JSON says so). Affects 15328645 and 201d819f.
2. `netex_stations.py`, `_state_def` / new `_meta_desc`: shared plain-text description reader. Same behaviour for `_state_def`.
3. `netex_stations.py`, `equipment_check`: appended answer sentence on the hourly, non-contractual state (only when the metadata text contains it). Affects 15328645.
4. `netex_stations.py`, `station_access`: flag evidence claim includes MobilityImpairedAccess; quay evidence claim includes the centroid and Description. Affects 201d819f.

## Needs a run
- `python dev/audit/netex_stations.checks.py`: confirms the Q1 and Q5 counts and the 2,543 "active" count with a regex scan independent of the lxml reader.
- `5.scripts/tests/test_netex_stations.py`: confirm no assertion on the Q2 answer text breaks with the added sentence.
