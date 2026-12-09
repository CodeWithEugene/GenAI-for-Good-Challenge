# worldcover audit findings

All 28 answers were re-read against ReadingGuide.md, ProductNotes.txt, metadata.json, DERIVATION.json and the code path that composes each one. Raster figures cannot be recomputed without running code; they match the earlier author's documented cross-checks and the arithmetic below is internally consistent (for example 320.0 km² / 4,492,815 cells = 71.2 m² per cell; 7,803,716 / 34,324,760 = 22.73%; 1,429.8 + 438.0 = 1,867.8 displayed vs 1,867.9 from unrounded sums).

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 1372f704 | OK | 85% | No population, park layer or walking network; ProductNotes says Built-up excludes parks. Raw field names are listed but harmless. |
| 1e0748e7 | OK | 90% | Single-band Map, InputQuality is input counts, none supplied. |
| 23183b3d | OK | 88% | Area not length; one evidence line (ProductNotes section 2). |
| 4dfaccaa | OK | 92% | 50 = Built-up; codes are not probabilities. |
| 8868f281 | OK | 85% | 2020 represented; 2023 is build date; ADM2 'District municipality'; both features named. |
| c2c73306 | OK | 90% | Say 2021; creation_time is production date. |
| 14703786 | OK | 88% | 320.0 km² vs 449.28 km²; mean 71.2 m²; overstates 129.3 km² (40.4%). |
| 4c7b0f6d | OK | 85% | Yes as historical map statistic, with label. |
| 98596035 | OK | 88% | No population; area 320.0 km² given. |
| a672a8a9 | OK | 88% | Not measured canopy; label supplied. |
| c402917d | EVIDENCE | 70% | Answer gives both readings (excl. farms 1,429.8 km² 58.46%; incl. 1,867.9 km² 76.37%). Evidence claim now states these values and the cropland area. Reference definition of 'green' is unknown (see open questions). |
| d1fcb9ea | OK | 88% | Rectangle vs boundary counts and areas. |
| e356b57c | OK | 90% | Group of six classes 1,429.8 km², 58.46%. |
| e49b1535 | OK | 88% | No; 526.3 km² Built-up is constructed surface, not roof area. |
| e9b4268e | EVIDENCE | 85% | Answer correct; the excluded-water denominator had no evidence line for the Permanent water area. Added one (class 80 cells and km²). |
| f7fd9ad1 | OK | 90% | Cell count 4,492,815, not trees. |
| 02b49f14 | RISK | 75% | 79.98% by densified geodesic area; a raw (non-densified) Geod gives 79.99% per the earlier author's note. Checks script prints all three. Also added a ReadingGuide evidence line (northern tile only). |
| 0c8afc53 | OK | 88% | Mangroves 0.41 km² (two decimals as asked), not zero, partial coverage flagged. |
| 4400acff | OK | 82% | 13.08% vs 46.46%; does not prove which city is greener. |
| a5cef3fb | EVIDENCE | 88% | Answer right (S33E030, south). The tile name had no source evidence; now cites ProductNotes section 1 ('spans ...', 'adjacent tile to its south'). |
| cb6085a2 | OK | 90% | 949.8 km², 46.46%. |
| d63c8f87 | OK | 90% | Built-up 18.71%. |
| 170daeee | EVIDENCE | 85% | Figures right (249.6, 320.0, +70.4 km², 28.21%); evidence lines did not state any Tree cover value. Now one line per edition with cells and km². |
| 1f1d2109 | EVIDENCE | 85% | 22.73% right; evidence now states the differing-cell count and share. |
| a1058c3d | EVIDENCE | 88% | Verdict right; evidence now states each edition's Tree cover area. |
| e634b339 | EVIDENCE | 88% | 202,172 cells, 14.4 km²; evidence now states the Tree cover (2020) to Built-up (2021) count and area. |
| ec451de6 | EVIDENCE | 88% | No resampling; evidence now states shape, CRS and cell size of each crop. |
| fddfb6e4 | EVIDENCE | 88% | Counts right; evidence now states each edition's Tree cover cell total and the gain/loss. |

## Open questions
1. 02b49f14: 79.98% vs 79.99% depending on whether the clipped window edge is densified along the 30 S parallel. Settled by: `CHECK 02b49f14 coverage %` line (the cell-sum figure is the tie-breaker; code uses densified).
2. c402917d: whether the reference counts Bare/sparse vegetation or only Tree, Shrub, Grass, Wetland (plus Cropland) as green. Settled by: `CHECK c402917d` and `CHECK e356b57c` lines (class 60 area); no code change below 80% sure.
3. 1372f704 / 98596035 / 23183b3d open to wording variants only; no change.

## Changes made
1. `_worldcover_answer.py`: moved the nine documentation-question composers into new `_worldcover_docans.py` (verbatim) because the file was 545 lines (over the 500 limit); the router imports `DOC` lazily. Affects the 14 documentation questions identically (no logic change).
2. `_worldcover_stats.py`, `compare`: edition evidence lines now state the value they support (Tree cover cells and km² per edition, gain/loss counts, different-label count, grid shape/CRS/cell size) instead of the generic "valid cells inside the boundary". Affects 170daeee, 1f1d2109, a1058c3d, e634b339, ec451de6, fddfb6e4.
3. `_worldcover_stats.py`, `single`: added Permanent water evidence when water is excluded (e9b4268e); the green-vegetation evidence claim now carries the natural, cropland and total areas with shares (c402917d).
4. `_worldcover_stats.py`, `tile_facts`, `coverage_facts`: cite ProductNotes tile-naming sentences and the ReadingGuide sentence that the eThekwini case supplies the northern tile only. Affects a5cef3fb and the six eThekwini questions (extra evidence lines only; answer text unchanged).
5. `5.scripts/tests/test_worldcover.py`: new test that edition evidence claims state each edition's value.

## Needs a run
- `python dev/audit/worldcover.checks.py`: coverage % (decides 79.98 vs 79.99), class 60/95/100 areas, tree-cover nominal check, water-excluded share, joint-valid change count.
- `pytest 5.scripts/tests/test_worldcover.py`: confirms the lazy `_worldcover_docans` import and new evidence strings run without error (an import error in compose is swallowed and would silently drop composed answers for the documentation questions).
