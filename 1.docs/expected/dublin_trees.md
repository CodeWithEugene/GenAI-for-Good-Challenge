# dublin_trees: expected answers (review checklist, not read by the pipeline)

Conventions (Analysis.md): count records; blank = empty after trimming spaces; street normalisation ignores letter case only (no alias merging); Poor-and-tall = Condition "Poor (Low Vitality/Extensive Defects)" + Height in 15 to 20m / 20 to 25m / Over 25m + Species not "Suitable Planting Location"; DLR raw means include zeros; 2 decimals, half-up. Abbreviations: DCC = DCC.json, DLR = DLR.json, DCCm/DLRm = metadata JSON, An = Analysis.md (paragraph numbers exclude the heading), Guide = SourceGuide.md (SRC_446335db0716, not listed in any question), Costs = InspectionCosts.csv.

## Case 1755cb81 (street normalisation)

**013024a7-2f68-4456-9895-83705b069bb4**: GRIFFITH AVENUE has the most records after trimming and ignoring letter case: 1,005. A literal GRIFFITH AVENUE search finds only 1,003, because 2 more records are spelled "Griffith Avenue" in mixed case. Variants such as "Griffith Ave" (8) stay separate under the rule.
Evidence: DCC Street (case-insensitive = GRIFFITH AVENUE); An paragraph 1. Confidence: high.

**444c12be-3af3-4af7-8323-0e6269ce91ff**: BUSHY PARK leads with 33 Poor-and-tall records. The largest overall street, GRIFFITH AVENUE (1,005 records), has 25, so it does not win (rank 2).
Evidence: DCC Condition/Height/Species screen grouped by normalised Street; An paragraph 2. Confidence: high.

**94e61108-ddd9-4456-9755-0c573da75e97**: Ignoring letter case, Fairview Park has 865 records: 451 spelled "Fairview Park" and 414 spelled "FAIRVIEW PARK".
Evidence: DCC Street (case-insensitive = FAIRVIEW PARK); An paragraph 1. Confidence: high.

## Case 1c20a970 (condition and screening counts)

**04bdf36c-3bd6-4168-8f92-bfc7846e0d9f**: 1,122 records are Poor, which is 7.03% of all 15,962 DCC rows. Among the 15,015 rows with a recorded (non-null) Condition, the share is 7.47%.
Evidence: DCC Condition = "Poor (Low Vitality/Extensive Defects)"; Condition null count (947). Confidence: high.

**6d57ac5d-6dba-43e9-a83a-57a659773b9f**: 30 records are "Ancient (Ruin)" and 120 are "Over Mature (In natural decline)". These are descriptive life-stage categories, not ages in years, so they cannot be averaged into a mean age.
Evidence: DCC Age value counts. Confidence: high (the caveat is reasoning from the labels; the metadata does not define them).

**7b96f9b6-3662-4fad-8181-8023c7ba8517**: 18 Poor records have no Height band. They have unknown height, so they do not meet the tall-band criterion and must not be treated as measured zero heights.
Evidence: DCC Condition = Poor AND Height null; An paragraph 2. Confidence: high.

**a40b495c-d7c6-4594-a4e0-961bc5003541**: 185 DCC records have Condition "Dead" and 17 have Condition "Stump".
Evidence: DCC Condition value counts. Confidence: high.

**a70e1b34-08a7-4963-9ca2-3377924bd9da**: 3,648 records have Species starting with "Acer ". 259 of them are Poor, which is 7.10% of the group.
Evidence: DCC Species prefix "Acer " with Condition. Confidence: high.

**b9f0f184-8568-4b98-96f7-ae0bb4133841**: 173 DCC records meet the Poor-and-tall screen, and all 173 have nonblank Street text.
Evidence: DCC screen filter; An paragraph 2. Confidence: high.

## Case 97e42935 (DLR area means)

**0af88b7d-e542-4268-8b1a-faf2bfbbbf36**: In Foxrock-Carrickmines, the raw mean Act_height over 2,483 records is 8.72. Keeping only strictly positive values leaves 2,453 records with a mean of 8.83, so 30 zero values are removed. The filter shows only that the values are zero. It does not prove they are bad measurements: many of those records are "Suitable location", stumps or blank-name entries, and the export has no quality flag.
Evidence: DLR Location = Foxrock-Carrickmines, Act_height; An paragraph 4. Confidence: high (the reason why not is medium).

**289a8f13-c14b-488c-a596-9304a5e0253e**: Foxrock-Carrickmines has 2,483 records with a raw mean Act_height of 8.72. Ballinteer-Marley has 823 records with a raw mean of 9.24. Foxrock-Carrickmines has more records, and Ballinteer-Marley has the higher mean.
Evidence: DLR Location filters, Act_height. Confidence: high.

**4e41abc3-3226-41de-b439-fac8b9f02480**: Weston Park (Site_name) has 341 DLR records, with a mean Act_height of 7.54 (none are zero).
Evidence: DLR Site_name = "Weston Park", Act_height. Confidence: high (it is matched on Site_name; Location for these records is Dundrum-Sweetmount).

## Case 3414a458 (DCC export structure)

**18983a50-4abf-437f-8869-6f52830e7391**: No. The DCC export holds only _id, ID, Age, Condition, Proximity, BuildingNumber, Street, Area, StemDiameter, Spread, Height and Species, with no X/Y or latitude/longitude columns. 1,241 records have Street null.
Evidence: DCC record keys; DCC Street null; Guide paragraph 4 (no coordinates); DCCm Spatial Projection describes other portal resources. Confidence: high.

**302f2280-31c8-4193-8679-c544e862c4e1**: 61 rows have Species "Suitable Planting Location". 2 of them carry Condition "Fair (Reduced Vitality/Some Defects)" (58 are null and 1 is Stump). That does not make them confirmed trees: the label records a planting location, so the conflict needs checking.
Evidence: DCC Species = SPL with Condition; An paragraph 2. Confidence: high (the caveat wording is medium).

**70c29c7b-c86a-4f17-994a-4c9296016a36**: DCC has 15,962 rows and 15,824 distinct ID values, and 22 ID values occur more than once. Deduplicating on ID alone would discard 138 rows (110 of them share "0.00E+00").
Evidence: DCC ID value counts; An paragraph 1. Confidence: high.

**99ca2ec3-9369-4cc9-9fd7-24b5dcb0263e**: DCC has 518 distinct non-null Species labels, and 152 rows have none. That is not necessarily a count of biological species: labels include genus-only entries (e.g. "Acer sp."), unknowns, "G. Shrubbery" and "Suitable Planting Location".
Evidence: DCC Species distinct values. Confidence: high.

**c487c2b9-d057-43a2-b573-9a5d10ecdbd8**: 110 rows have the exact ID string "0.00E+00". Keep it as the literal text: it covers many different records (11 BuildingNumber values and 39 species labels), not one confirmed tree, and turning it into the number 0 would merge unrelated records.
Evidence: DCC ID = "0.00E+00"; An paragraph 1 ("Preserve literal IDs"). Confidence: high.

**e321b7aa-0731-4147-a121-e851c3f1ed78**: No. The DCC rows have no per-record observation or inspection date. The portal dates (issued 2024-04-30, resource last_modified 2024-04-30, metadata_modified 2024-05-01, Date Range 2024) are catalogue and file dates, not per-tree observation dates, so they cannot confirm condition in November 2026.
Evidence: DCC record keys; DCCm issued/last_modified/Date Range; Guide paragraph 3. Confidence: high.

## Case 7ce43987 (DLR codes and caveats)

**1f776d8e-f5a9-4305-9eac-40821f7c4ce3**: Tree_code 607 has Act_height 15, Height 4 and Age 0. Age 0 does not establish that the tree was newly planted: Age is an undocumented integer code, the tree is recorded as 15 tall, and the data is a 2019 inventory, not a record of this year.
Evidence: DLR Tree_code = 607; DLRm notes; An paragraph 4. Confidence: high.

**305d78ae-c44e-4100-9629-82f6e03fa1e8**: The stored maximum Act_height is 89, held by Tree_code 194608 and 205204 (the next highest is 76.6, then 37). Silently changing it to 8.9 is not justified: no source documents a decimal error. Report it as stored and flag it as a suspected outlier, or state any correction openly as an assumption.
Evidence: DLR Act_height = 89; An paragraph 4. Confidence: high.

**5c2a53c3-11cf-47c5-ac1d-c345cc0d7f1f**: The screen excludes Stump (118), Vacant tree pit (40) and Unknown - Dead (8), 166 in total, leaving 16,069 records. The remainder is not a verified living-tree census: Analysis.md says the screen does not certify living trees, the metadata calls the data partial, and the remainder still includes entries like "Suitable location" (53).
Evidence: DLR Common_nam counts; An paragraph 4; DLRm notes. Confidence: high.

**78088205-9547-4e76-acae-a70afc6e0b5a**: No. Tree_locn for record 607 reads "Back Garden of neighbouring hse", and the export has no ownership or access field. The metadata calls the inventory partial and "for information purposes only", so being listed does not prove council ownership or current public access.
Evidence: DLR Tree_code = 607, Tree_locn; DLRm notes; An paragraph 1. Confidence: medium (open-ended reasoning question).

**9310d50e-6908-47a0-91ec-bb2cd3223b6f**: Yes. 359 DLR records have Act_height = 0, and 264 of them are not labelled Stump (e.g. Suitable location 50, Vacant tree pit 39, Lime spp 20).
Evidence: DLR Act_height = 0 by Common_nam. Confidence: high.

**d52e8a63-fdd4-458c-b672-162f4b3f2b4b**: Yes, they differ. Height > 0 keeps 16,139 rows and Act_height > 0 keeps 15,876, a difference of 263.
Evidence: DLR Height and Act_height filters. Confidence: high.

**f5bf4d23-d35d-41e5-ad96-a32ba035d284**: 743 rows have Height code 4, with raw Act_height from 15 to 19.5. That does not support reading code 4 as four metres: the code is a class code whose meaning the supplied sources do not document.
Evidence: DLR Height = 4, Act_height; DLRm notes (no code list); An paragraph 4. Confidence: high.

## Case c6891699 (DLR text completeness)

**2bbd6309-d3ca-4458-b22d-11e2702ad6b4**: After trimming spaces, 6,060 of 16,235 DLR records have nonblank Location, which is 37.33% of the export.
Evidence: DLR Location trimmed. Confidence: high.

**5b0c8179-f6af-4637-8085-4a13eb1d98aa**: Of 10,175 rows with blank Location, 32 still have a nonblank Site_name and 10,143 have both fields blank, so the two are not always missing together.
Evidence: DLR Location blank AND Site_name. Confidence: high.

**7357a6a2-b1cc-407e-a4ab-381869d4bd2e**: Yes. Site_name has 0 JSON nulls, which is what an SQL null check sees, but 10,143 values are blank after trimming (space-only strings).
Evidence: DLR Site_name; An paragraph 1. Confidence: high.

**823836bf-9f47-41d5-8f07-5331ee0e3a6c**: The two maximum-height records (Act_height 89) have blank Location and Site_name. Their only location text is Tree_locn "21" (Tree_code 194608) and "between 5/7" (205204). They cannot be placed reliably on a map from this export, which has no coordinates.
Evidence: DLR Tree_code 194608 and 205204 text fields; Guide paragraph 4. Confidence: high.

## Case b001176d (DCC bands)

**536d820d-99e2-4282-9878-c362e849295d**: A circle 6 to 9 m across has an area of 28.27 to 63.62 m². 4,456 records carry Spread "6-9m (Diameter)". Adding those circles would not give measured canopy cover: it is assumed geometry, and overlaps and positions are unknown.
Evidence: DCC Spread = "6-9m (Diameter)"; An paragraph 3. Confidence: high.

**dd3d19ec-456f-441c-b097-b428b9d82180**: 1,029 DCC records have no Height value, which is 6.45% of 15,962.
Evidence: DCC Height null. Confidence: high.

**dddf2c7b-42f8-4e51-86ea-b083553083a8**: 14,933 records have a height band, and their lower-edge mean is 8.98 m. The bands give no finite upper bound, because "Over 25m" is open-ended, and no exact observed mean, because each band is only an interval.
Evidence: DCC Height bands; An paragraph 3. Confidence: high.

## Case e487e7dc (DCC vs DLR)

**65aae79b-da56-4e5b-a238-6044443bc8ce**: No. DCC Height is a text band, where midpoints are imputed and the top band "Over 25m" has no midpoint. DLR Height is an undocumented integer code from 0 to 5, and its numeric field is Act_height. The two councils' inventories also differ in year (2024 vs 2019) and coverage, so the inputs are not comparable.
Evidence: DCC Height counts; DLR Height vs Act_height ranges; DCCm Date Range; DLRm title/notes; An paragraph 3. Confidence: medium (open reasoning question).

**89bdc4d2-0e98-4a9e-bc64-aa16d7519be7**: DCC has 518 distinct non-null Species labels. DLR has 181 distinct non-null Common_nam strings, of which one is a blank, space-only label, so 180 are nonblank. A larger label count cannot rank biodiversity: the naming schemes differ, many labels are genus-level, unknown or non-tree, and both inventories are partial.
Evidence: DCC Species; DLR Common_nam; DLRm notes. Confidence: medium (181 vs 180 depends on whether the blank string counts).

**9d24effd-5648-43b0-8ac9-cf3e70b2b0af**: 451 DLR records have Age code 0, against 617 DCC records labelled "Newly Planted (Within 5 years)". They cannot be counted as the same group: DLR Age is an undocumented integer code (34 of the Age-0 records are at least 10 tall, and 95 are stumps).
Evidence: DLR Age = 0; DCC Age = Newly Planted; DLRm notes; An paragraph 4. Confidence: high.

## Case 8c67c26a (inspection allocation)

**953f38f1-f263-4aec-a6e7-38cc9885f292**: Choose bushy park + fairview park: 440 + 110 = 550 credits, which is within the cap, covering 33 + 17 = 50 Poor-and-tall records. The next-best pair is griffith avenue + herbert park (530 credits, 45 records). The costs are hypothetical organiser assumptions.
Evidence: Costs (all rows); DCC screen grouped by normalised Street; An paragraph 5. Confidence: high.
