# Submission

## 0044bdd2-0acc-4876-a094-6257c2879406

No, the report does not state the actual daily repair costs before or after the intervention, nor does it specify whether the 46% reduction applied to fatal crashes or to owners' repair costs; it only provides rough implied values based on a US$2/day reduction applied to the pre-intervention cost, yielding a figure of approximately US$4.35 per day before and US$2.35 per day after.

### Evidence
- SRC_78771532494d | excerpt p.24 (original p.25, printed p.22) | repair costs fell US$2 per day (46 percent)
- SRC_e8127c3e9140 | paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 0070918e-a309-4412-a57c-5ca340733f06

No, you cannot use that connection because the gap between the N30A arrival at Terminal One (08:54) and the N50 departure (09:00) is only 6 minutes, which is below the required 8-minute minimum transfer time.

### Evidence
- SRC_e4d02c4824ef | stop_times.txt, trip_id=R1705027_T3, stop_sequence 1 (TPD_PD) to 55 (T1_T1R) | N30A dep 08:00 TERMINAL PORT DICKSON, arr 08:54 TERMINAL ONE
- SRC_625739440a7f | stop_times.txt, trip_id=R1705007_T7, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 09:00 TERMINAL ONE, arr 09:45 NILAI SENTRAL
- SRC_625739440a7f | stop_times.txt, trip_id=R1705016_T4, stop_sequence 1 (T1_T1) to 46 (NS_57R) | N52 dep 09:30 TERMINAL ONE, arr 10:15 NILAI SENTRAL

## 00805c1a-1788-4690-a5e5-6bcb182447d9

Tilia is the most common Latin genus, appearing in 438 records (35.52% of the total) across both layers. Within the park layer, it accounts for 31.50% of 838 records, while in the street layer it represents 44.05% of 395 records. The difference in its share between the two layers is 12.55 percentage points.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, gattung | park-layer gattung counts
- SRC_3b4b65dd8e3d | all 395 wfs:member features, gattung | street-layer gattung counts

## 0109ed59-5bcf-4936-a18b-0d8147675910

No, it cannot be concluded that every row has a positive diameter measurement because the data shows 3 rows with a value of 0, which is not positive, and the source explicitly states that 'not blank' is not the same as 'positive'.

### Evidence
- SRC_18ad7d6486a3 | column DHP, all 7,683 data rows | DHP: 0 blank, 3 zero, 0 negative

## 01258147-9046-4919-9896-3b7811db652a

The estimated charge for corridor 119 is €766.09, and an €800 budget is sufficient with a margin of €33.91.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 119: area label '63,8', flat '-'
- SRC_9d189c949620 | IfcSpace #7627 Name='119' (GlobalId 2yu9t5gFecDw4PK0F5sh2s), Body representation (IfcFacetedBrep), world coordinates | footprint 63.84 m², Z 14.30-17.30 m

## 013024a7-2f68-4456-9895-83705b069bb4

GRIFFITH AVENUE has the most records with a total of 1005 after normalisation, which is 3 more than the runner-up HERBERT PARK (971) and 2 more than a literal search for "GRIFFITH AVENUE" (1003). SEARCHING ONLY GRIFFITH AVENUE gives a smaller number because the other case spellings (e.g., "Griffith Avenue") are not merged into the main label.

### Evidence
- SRC_a9426f7d7b10 | Street, case-insensitive trimmed match = GRIFFITH AVENUE | 1005 records ("GRIFFITH AVENUE" 1003; "Griffith Avenue" 2)
- SRC_36c9e32d5795 | paragraph 1 | Ignore English letter case when a question asks for street normalisat…

## 01711f46-41be-44b0-86a3-da28d430f6a6

The exact geometric area of the excluded hole (EPSG:27700) within the Eastern blocks study is 2,366.19 m², and the raw-height-difference area at or above 6 m with the hole respected is 15,779.44 m².

### Evidence
- SRC_157f7bbe36d1 | feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study interior ring (hole), area 2,366.19 m²
- SRC_6341327af7f5 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | raw DSM-DTM values incl. hole pixels
- SRC_d6fbb6c886a0 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | terrain values subtracted for Eastern blocks study

## 0193ab0c-74a8-402c-9ade-314c7b6d27ea

The eligible street with the highest Tilia share is Spandauer Straße 51/55, with a numerator of 92.73 records, a denominator of 51/55 records, and a percentage of 92.73%.

### Evidence
- SRC_3b4b65dd8e3d | all 395 wfs:member features, strname and gattung | street counts and Tilia counts by strname

## 01f0de00-a6da-4738-9a38-2fbb02f35f88

No, bicycles are prohibited; the vehicle's wheelchair flag indicates the vehicle is wheelchair accessible (1).

### Evidence
- SRC_26d049dc8687 | trip_id=02-WER-R-73-T5_WD07-BW0001, bikes_allowed and wheelchair_accessible | bikes_allowed=2; wheelchair_accessible=1
- SRC_acc30d17ad8d | Reading conventions, sentence 5 | Trip bike flag 2 prohibits bikes; wheelchair vehicle flag 1 indicates…

## 0281d61c-f50b-486a-af46-d9c7602461dd

There was a 22.94% increase in customer accounts (from 632,112 to 777,143) and a 7.58% decrease in energy sold (from 11,163,191,491.69 kWh to 10,316,741,850.16 kWh) when using 2007/2008 as the base.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells K31 and K42 | number of customers (customer accounts) 2007/2008 632,112, 2018/2019…
- SRC_2c00a653a45a | sheet Sheet1, cells D31 and D42 | energy sold 2007/2008 11,163,191,491.69, 2018/2019 10,316,741,850.16

## 0296d851-01f1-4ee4-8355-c54a9239419a

No, those rows are not invalid trees; they must be kept in the inventory. The FACTS confirm that 77,229 rows have an empty uuid_tlm3d, but these belong to BK_ records from the city tree register and do not come from the swisstopo landscape model, so they represent valid data that should remain.

### Evidence
- SRC_2af3e1e5670c | properties.uuid_tlm3d is null, grouped by baumnummer prefix | 77,229 null uuid_tlm3d, all with BK_ IDs
- SRC_9695810b87c3 | result.notes, sentence 'Stadtweites Bauminventar basierend auf dem Baumkataster ...' | The inventory combines the GSZ tree register (Baumkataster) with swis…
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'Use native nulls without filling them. ...' | Keep native nulls; do not fill or treat them as errors

## 02b49f14-9564-4b95-9116-e1f35b18c45b

The northern tile does not cover 100% of the eThekwini boundary; it covers only 79.98% (2,044.2 km² out of 2,555.9 km²), leaving 20.02% (511.7 km²) outside the supplied raster.

### Evidence
- SRC_5150452c4fae | features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²
- SRC_a062e48f5968 | raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## 033363ff-9b6a-4855-86e9-d9ba08844a22

Joining the flattened address list (3 items) with the ext_ids list (2 items) for RNB X1MQXNXA5C4P produces 6 output rows, representing 1 building.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=X1MQXNXA5C4P].addresses and [rnb_id=X1MQXNXA5C4P].ext_ids | 3 addresses, 2 ext_ids

## 045f80fd-c218-45b4-930a-62732069e130

No, the result cannot be labeled "tree-canopy cover" because the raw difference grid includes buildings, quay structures, vessels, and vegetation, not just trees. Additionally, the value represents a height difference share of 0.83% (718.125 m² out of 86,640.5 m²), not a direct percentage of selected support.

### Evidence
- SRC_157f7bbe36d1 | feature id=f8cafa06-dcdc-4ea9-b4dc-db251172d11d (properties.name=Southern jetty study) | Southern jetty study polygon geometry, EPSG:27700
- SRC_6341327af7f5 | band 1, rows 2823-3817, cols 1684-3728 (pixels centred in Southern jetty study) | Southern jetty study: 11,490 of 1,386,248 selected pixels >= 6 m
- SRC_d6fbb6c886a0 | band 1, rows 2823-3817, cols 1684-3728 (pixels centred in Southern jetty study) | terrain values subtracted for Southern jetty study

## 046cefe8-3337-43de-a98e-2de3e9e7bdbb

Under the historical frozen FBE catalogue, 149 kWh meets the consumption test because it is strictly less than 150 kWh, while 150 kWh fails the test because the rule requires consumption to be less than 150 kWh.

### Evidence
- SRC_e7bcea2ef31f | resources[4].description (Annual Free Basic Electricity Claims (2008/2009 - 2017/2018)) | catalogue resource 'Annual Free Basic Electricity Claims (2008/2009 -…

## 04bdf36c-3bd6-4168-8f92-bfc7846e0d9f

The number of records marked "Poor" is 1122, representing 7.03% of all 15,962 DCC rows; using only rows with a recorded condition, the percentage is 7.47% (1122 divided by 15015).

### Evidence
- SRC_a9426f7d7b10 | Condition = "Poor (Low Vitality/Extensive Defects)" | 1122 records

## 05464cf6-dd3d-4f07-a50c-963b641b3f25

No, the owner of parcel S9A8TZSDNXME cannot be identified from the provided package. The source notes explicitly state that no owner field exists in the relevant JSON files and that the returned parcel links are geometric intersections rather than ownership assignments.

### Evidence
- SRC_73c107c36dd2 | [rnb_id=S9A8TZSDNXME].plots | 14 plots; largest 59350298AD0274 ratio 0.9209
- SRC_e0d7a21e2e5b | paragraph 3 | bdg_cover_ratio is the share of the building covered by that parcel,…

## 05ac854c-6230-4fba-a949-52a328d4e3d6

No, the two point files cannot be described as trees planted since the older dataset because the file with more records (inventory with 150,129 records) is the older, derived dataset, not a new planting list. The difference of 68,987 records reflects different scope and inputs rather than new tree plantings, with 9,065 of the register's records from 2022 or later being planted since 2022, while the inventory only has 1,341 from the same period.

### Evidence
- SRC_6d18ee871a91 | properties.pflanzjahr >= 2022 | 9,065 register records planted 2022 or later
- SRC_2af3e1e5670c | FeatureCollection features (count) | 150,129 inventory records
- SRC_2af3e1e5670c | properties.datenstand (min and max) | datenstand 2021-07-06 08:50 to 2022-12-15 15:57
- SRC_6d18ee871a91 | FeatureCollection features (count) | 81,142 register records
- SRC_2af3e1e5670c | properties.baumnummer prefixes BK_ and TLM3D_ | BK_ 77,229, TLM3D_ 72,900

## 0658934a-d449-4c6f-a13a-42811b3ec7ea

Across the buildings, 36.74 m² (building 0503100000004567, face 15) of the 107.63 m² roof area passes the orientation-and-tilt screen, leaving a hypothetical peak panel capacity of 11.84 kWp.

### Evidence
- SRC_a3f4365c0e45 | LoD 2.2 RoofSurface faces features[2] 0503100000004567 face 15 | passing faces: 4567 36.74 m²
- SRC_535ab8cab643 | LoD 2.2 RoofSurface faces features[0] 0503100000004562 face 17, features[1] 0503100000004563 face 24 | passing faces: 4562 44.74 m², 4563 26.15 m²

## 06ac27b3-c6e6-4a34-a4bb-8bb0fca5fb19

No, the CSV does not contain a full 2008 column as the source states, even though the catalogue description claims monthly readings start from November 2009. The populated-month count is 12 for both 2008 and 2009, with a sum of 5,292,351 for 2008 and 6,302,847 for 2009, and the highest month in 2008 being October with a value of 547,794.

### Evidence
- SRC_1ca120860499 | column 2008, rows January-December (lines 2-13) | 2008: 12 populated months, sum 5,292,351
- SRC_1ca120860499 | column 2009, rows January-December (lines 2-13) | 2009: 12 populated months, sum 6,302,847
- SRC_1ca120860499 | row Totals (line 14), column 2008 | 2008 Totals = 5,292,351
- SRC_1ca120860499 | row Totals (line 14), column 2009 | 2009 Totals = 6,302,847
- SRC_b12998e7aab5 | result.notes and result['Date Range'] | monthly from November 2009; Date Range 2009-11-07 to 2013-02-21

## 076e61fe-9035-4074-8fb9-0859237cf23f

Wajir has the lower total transport-asset ownership (10.7% vs. Garissa 14.5%) and the lower pragmatic one-hour access share (24.21% vs. Garissa 35.35%).

### Evidence
- SRC_4a8d9f329087 | page 14, Table 3, Scenario 7 column, rows Garissa, Wajir | Garissa 35.35 [30.32–37.52]; Wajir 24.21 [21.47–27.23]
- SRC_4a8d9f329087 | page 8, Table 1, row Garissa | Garissa household asset ownership total 14.5%
- SRC_4a8d9f329087 | page 8, Table 1, row Wajir | Wajir household asset ownership total 10.7%

## 080a2f5a-7089-4a17-830c-0b077d7654cb

No, it is not possible to generate an annual electricity-generation figure for the client from this packet alone. The source material provides only geometry and roof orientation data, lacking critical solar irradiance, specific yield, shading, temperature, and system-loss information required to calculate kWh. Additionally, the panel capacity is a peak rating in kWp, not an annual energy output in kWh.

### Evidence
- SRC_535ab8cab643 | LoD 2.2 RoofSurface faces features[0] 0503100000004562 face 17, features[1] 0503100000004563 face 24 | passing faces: 4562 44.74 m², 4563 26.15 m²
- SRC_a3f4365c0e45 | LoD 2.2 RoofSurface faces features[2] 0503100000004567 face 15 | passing faces: 4567 36.74 m²
- SRC_fba9b1d4b960 | introductory paragraph | questions use explicitly hypothetical planning assumptions

## 08632a10-8d56-4220-90d1-dafbf2c1c615

The recomputed total for 2010 is 5,785,469, which agrees exactly with the Totals row value of 5,785,469 found in historic-monthly.csv.

### Evidence
- SRC_1ca120860499 | column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469
- SRC_1ca120860499 | row Totals (line 14), column 2010 | 2010 Totals = 5,785,469

## 08a9074e-4b17-4919-a1a7-c10ee49fc3dd

No, we cannot calculate the exact median by weighting the two published medians by their dwelling counts. The exact combined median must lie between the two group medians (5,703.8 kWh to 13,771.1 kWh), but the underlying distribution of dwelling-level consumption is not published in the provided tables. The exact combined median requires the full frequency distribution of consumption values, which is not available. The only available statistic is the count-weighted mean of the means, which equals 11,978.6 kWh.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells B27, O27, AB27, I27, V27, AI27 | 2024 gas counts, means, medians: Detached, Purpose built flat
- SRC_68eec9486ea6 | line 5 | Means, medians, sample counts and population totals are different qua…
- SRC_68eec9486ea6 | line 2 | ODS and XLSX are alternative publisher representations of the corresp…

## 0946babd-9f63-4e6c-94d4-d0fc7e8f6a36

No, the highest monthly entry did not stay in the same month; it shifted from October in 2009 to July in 2010. The peak value in 2009 was 594,067 in October, while the peak value in 2010 was 532,181 in July. Both years had 12 populated months, with 2009 totaling 6,302,847 and 2010 totaling 5,785,469.

### Evidence
- SRC_1ca120860499 | column 2009, rows January-December (lines 2-13) | 2009: 12 populated months, sum 6,302,847
- SRC_1ca120860499 | column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469
- SRC_1ca120860499 | row Totals (line 14), column 2009 | 2009 Totals = 6,302,847
- SRC_1ca120860499 | row Totals (line 14), column 2010 | 2010 Totals = 5,785,469

## 094b1a00-0341-464e-8bc8-0d46eca99ab5

No, this cannot be called a matched comparison because the X7 = 0 group contains only 1 configuration with a glazing distribution setting of '0', whereas the X7 = 0.1 group contains 5 configurations with glazing distribution settings of '1', '2', '3', '4', and '5'. Since there are no rows with the same X8 setting in both groups, the difference in means mixes the effect of X7 with a change in X8, making the comparison unmatchable.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 50, 98, 146, 194, 242, columns A:J | X1 = 0.98, X6 = 2, X7=0.1: 5 rows
- SRC_5d3e57420268 | sheet Φύλλο1, row 2, columns A:J | X1 = 0.98, X6 = 2, X7=0: 1 rows
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 09b82bdd-6c34-444b-8f24-46f380627272

The rectangle area is 1,881,285.72 square metres (188.13 hectares), and the mean record density is 3.39 records per square metre. This count includes all returns of every pulse and 2,178,672 withheld records, so it must not be presented as a uniform pulse density across the whole area.

### Evidence
- SRC_43a81f2c544c | public header block, number of point records | 6,373,072 point records
- SRC_43a81f2c544c | public header block, min X/max X/min Y/max Y | X 1264500.00 to 1268999.99, Y 220500.00 to 224999.99 ftUS
- SRC_ba4d4f7707e8 | lidar/ldrinfo (ldrnps, ldrdens, ldranps, ldradens) | NPS 0.5 m, 4 ppsm; ANPS 0.30 m, 10.98 ppsm

## 0a6abad0-8a30-4929-9db5-8954c8208223

No, joining on the Latin species name alone is not sufficient; you must join on the combination of RAD_TYPE and RAD_EMP_NO first, as the Latin species name only contains 807 distinct values for 336,295 rows and cannot uniquely identify the tree.

### Evidence
- SRC_0de361fa3c73 | column Essence_latin, value counts | 807 distinct names; top 'Acer saccharinum' 29,562 rows
- SRC_0de361fa3c73 | columns INV_TYPE and EMP_NO | 336,295 rows, 336,295 distinct INV_TYPE+EMP_NO
- SRC_6df6aac073d6 | header row | columns RAD_TYPE, RAD_EMP_NO, RAD_DHP, RAD_DATE_PRISE, ESSENCE_LATIN

## 0af88b7d-e542-4268-8b1a-faf2bfbbbf36

No, the raw mean of 8.72 does not identify the removed values as bad measurements; removing 30 zero-valued records (all ≤ 0) results in a slightly higher mean of 8.83, indicating that the removed values are zero-height records rather than erroneous measurements.

### Evidence
- SRC_3670aa7c7878 | Location = "Foxrock-Carrickmines", Act_height | 2483 records; raw mean Act_height 8.72
- SRC_3670aa7c7878 | Location = "Foxrock-Carrickmines", Act_height > 0 | 2453 records; mean 8.83
- SRC_36c9e32d5795 | paragraph 4 | DLR raw Act_height summaries use every matching numeric value, includ…

## 0b24a2ac-60dd-4a17-bbf0-da7128b24bb3

No, the supplied 3D view does not show that the full service lacks crown models. Of the 200 features in the supplied view, all 200 have the value 'Stamm', but the full service contains 300,258 features split into 150,129 inventory records, where each record is a pair of a trunk (Stamm) and a crown (Krone). The provided view is a bounded subset of 200 features and does not represent the full service, so the absence of crown models in this view does not indicate a missing model in the complete inventory.

### Evidence
- SRC_48dbc4d94819 | wfs:FeatureCollection@numberOfFeatures | service hits count numberOfFeatures=300258 (bauminventar_3d)
- SRC_2af3e1e5670c | FeatureCollection features (count) | 150,129 inventory records
- SRC_3f651df50a11 | properties.baumteil (value counts) | Stamm 200
- SRC_9695810b87c3 | result.sszBemerkungen, sentence 'Diese Geometrie wird in den Stamm ...' | 3D processing splits a standard tree geometry into trunk (Stamm) and…
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'Do not extrapolate a supplied view ...' | Supplied CAD and 3D views are bounded subsets; do not extrapolate a v…

## 0bdc7a8d-544d-4251-9b80-a37f83565790

There are 5 address links from BAN and 3 from bdnb for CG81TDJ17AXG, with 3 links having no ban_id (specifically IDs 59350_3411_00001, 59350_3411_00002, and 59350_3411_00004).

### Evidence
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].addresses[].source and .ban_id | 8 address links, sources {'BAN': 5, 'bdnb': 3}
- SRC_e0d7a21e2e5b | paragraph 3 | addresses contains known links, with id, optional ban_id, source, str…

## 0c038a49-9bfa-463e-8902-77cb2e8dadc9

The mean raw height difference is 2.9065 m, and the mean after the admissibility filter is 2.9143 m; the difference between these two values is 0.0078 m.

### Evidence
- SRC_157f7bbe36d1 | feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700
- SRC_6341327af7f5 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | raw DSM-DTM values
- SRC_d6fbb6c886a0 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study
- SRC_4d4d5999b8ba | paragraph 4 ('Raw height differences retain...') | only when a question asks for the admissible statistic, retain 0 <= D…

## 0c1794db-da2d-4452-b3a2-4e832094ddad

The column Total_Building_Area has 4 distinct values (85.91, 91.66, 107.69, and 130.81) but is not a suitable unique key because these values repeat across 812,636 data rows. Each value corresponds to a specific Building_Type (Bungalow, Terraced, Semi Detached, and Detached), so it functions as an attribute rather than a unique identifier.

### Evidence
- SRC_e962e3fc4df4 | column Total_Building_Area (column U), lines 2-812,637 | 4 distinct values across 812,636 rows
- SRC_89ab1f7a4441 | sheet ReadMe, cells A22 and E22 | Total_Building_Area: The total area of the building, which is used fo…
- SRC_63cc71defad6 | sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus…

## 0c8afc53-a160-4849-b41f-cc627e853894

Yes, our mapped part of eThekwini contains Mangroves-class cells with an area of 0.41 km². You cannot put zero in that column because the raster window covers 79.98% of the total eThekwini boundary, and the available data only represents this 80% mapped portion, not the entire municipality.

### Evidence
- SRC_a062e48f5968 | band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 95 | Mangroves (95): 5,469 cells, 0.41 km²
- SRC_5150452c4fae | features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²
- SRC_a062e48f5968 | raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011

## 0d64fd67-bf44-49c9-848c-d40a7b176930

The SARAH-3 series has 0.78% missing data, and the SARAH-2 series has 6.18% missing data, both derived from worst-case SID counts. A clean ERA5LandPlus check cannot justify that neither series contains gaps because the report explicitly found NaN values in the SARAH datasets, which are inherited from the raw data and are not present in the developed ERA5LandPlus dataset.

### Evidence
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'For SARAH-3, the higher number of SID ...' | SARAH-3 worst-case SID NaN ~1300 of ~166536 hourly stamps
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'For SARAH-2 the higher number of SID ...' | SARAH-2 worst-case SID NaN ~8670 of ~140232 hourly stamps
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'In short, no NaN values were found ...' | In short, no NaN values were found in the developed ERA5LandPlus data…
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'The SARAH-2 and SARAH-3 datasets utilized by ...' | ...contain not available numbers (NaN), which are inherited from the…
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'Considering the available hourly values, the presence ...' | Considering the available hourly values, the presence of NaN values i…

## 0df244bf-c3f1-41e6-ab44-56cfe5df630c

No; Tilia is 31.50% common in the park layer (264 of 838 records) and 44.05% common in the street layer (174 of 395 records), resulting in a difference of 12.55 percentage points.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, gattung | park-layer gattung counts
- SRC_3b4b65dd8e3d | all 395 wfs:member features, gattung | street-layer gattung counts

## 0e000229-2b6a-467a-9c84-5f79b7c5a2ce

No, the hourly export did not drop leap day altogether; on 29 February 2012, there were 23 hourly rows (identifiers E1) with hour label 4 absent (identifiers E1), and the total count for that day was 1,834 rentals (identifiers E2).

### Evidence
- SRC_9653e8986c3b | dteday=2012-02-29, instant 10056-10078, hr column | 23 rows; absent hr 4
- SRC_7824dbf4af25 | dteday=2012-02-29, cnt | daily cnt 1834

## 0e42ae13-4308-4c6f-bac4-7bd52ffb0001

No, the absolute difference between the indices is 3 levels, but it cannot be called a three-metre drop because the level index system does not measure height or elevation; the source notes explicitly state that level indices order levels and do not measure height.

### Evidence
- SRC_9d999a4195e2 | stop_id=10920, level_id | level_id=Level -3
- SRC_5c706a161653 | columns level_id, level_index, level_name | no height or elevation field
- SRC_9d999a4195e2 | stop_id=vic:rail:FGS_EN1, level_id | level_id=Level 0
- SRC_9d999a4195e2 | stop_id=vic:rail:FGS_LII, level_id | level_id=Level 0
- SRC_acc30d17ad8d | Reading conventions, sentence 10 | Level indices order levels and do not measure height.

## 0e5910dd-11ac-4688-b476-8f80d528a572

No, the workbook does not provide a unit for Total_Building_Area; it lists the unit as 'kWh/year' in the ReadMe documentation, which is an energy-per-year unit, not an area unit. The values are 85.91, 91.66, 107.69, and 130.81, but these cannot be used as floor-area measures without explicit confirmation from the publisher, as the dictionary definition contradicts the field name and its own description.

### Evidence
- SRC_e962e3fc4df4 | column Total_Building_Area (U), all data rows | 4 distinct values: 85.91, 91.66, 107.69, 130.81
- SRC_89ab1f7a4441 | sheet ReadMe, cells A22 and D22 | Total_Building_Area unit 'kWh/year', Input
- SRC_89ab1f7a4441 | sheet ReadMe, cells E22 | Total_Building_Area: The total area of the building, which is used fo…

## 0f0bc4fc-0b6f-4977-b12d-6566baaf2438

There are 86 unaccounted gender responses, as the sum of the male and female counts (921 + 907) is 1828, which is 86 less than the stated total of 1914. The consistent denominator for the printed 50.4% male proportion is 1828, since 921 divided by 1828 equals 50.38% (rounded to 50.4%).

### Evidence
- SRC_f2859e17ab7b | page 7, Table 2, block 'Gender' | Gender (n = 1914): Male 921, Female 907
- SRC_f2859e17ab7b | page 6, section 'Results' | text describing 50.4%

## 0f22c57c-6c9e-4237-b4d1-e72411f4bdc7

The map indicates Fire Eng. Ho. has an adobe fill (brown, 93%) and a roof symbol marked with a solid dot, but the storey number could not be read from the OCR, as the source notes state OCR is an imperfect aid and not a verified substitute for the image.

### Evidence
- SRC_cd7894632d0a | sheet 2, label 'Fire Eng. Ho.' at pixels x3840-3940, y7013-7112 | Fire Eng. Ho.: building fill, storey number, roof mark
- SRC_cd7894632d0a | sheet 2, label 'Fire Eng' at pixels x3840-3940, y7013-7112 | Fire Eng: building fill, storey number, roof mark
- SRC_78ae4e9d8616 | sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, brown=ADOBE
- SRC_78ae4e9d8616 | sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid

## 10005598-b3b5-46e5-816e-94f0b4aab084

At the 200 high-risk Nairobi locations, 550 road deaths and 1,060 injuries would fall, calculated as 55% of the hypothetical 1,000 deaths and 53% of the hypothetical 2,000 injuries.

### Evidence
- SRC_78771532494d | excerpt p.13 (original p.14, printed p.11) | 200 high-risk locations = 55% of deaths, 53% of injuries
- SRC_e8127c3e9140 | paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 10441392-e0d0-4f31-8387-759905d7eb5f

Among the 2,045 registered entries for the address Uni Irchel, Winterthurerstr. 190, the most common native genus is Quercus, which appears in 323 records.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190', properties.baumgattunglat (value counts) | most common genus Quercus: 323 records

## 104a966e-3b7d-4f38-bd2b-4850a6df4ca6

No, using the model-world axis-aligned bounding rectangle would not overstate the modelled horizontal footprint; the bounding rectangle (288.42 m²) is 351.79% larger than the actual footprint (63.84 m²), meaning it significantly overestimates the true area by 224.58 m².

### Evidence
- SRC_9d189c949620 | IfcSpace #7627 Name='119' (GlobalId 2yu9t5gFecDw4PK0F5sh2s), Body representation (IfcFacetedBrep), world coordinates | footprint 63.84 m², Z 14.30-17.30 m
- SRC_9d189c949620 | IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 119: area label '63,8', flat '-'

## 108e75f2-6d91-40ab-9d74-e8f62b4e9b12

Yes, both 281 Rue du Faubourg des Postes and 281 BIS Rue du Faubourg des Postes are linked to the same RNB building (ID: 46JPDFD7KW3E), which has address IDs 59350_3312_00281 and 59350_3312_00281_bis respectively.

### Evidence
- SRC_c49f7085fa41 | addresses[id=59350_3312_00281] in [rnb_id=46JPDFD7KW3E] | 59350_3312_00281 (281 Rue du Faubourg des Postes) linked to 46JPDFD7K…
- SRC_c49f7085fa41 | addresses[id=59350_3312_00281_bis] in [rnb_id=46JPDFD7KW3E] | 59350_3312_00281_bis (281 BIS Rue du Faubourg des Postes) linked to 4…

## 117d1775-5e21-4216-be9f-93051de19297

No, the storey counts cannot be labeled as two-storey buildings for both parts because OCR failed to read the storey numbers for the Stage, and the Theatre label is missing on Sheet 2, so the storey counts must be verified directly from the original images rather than assumed.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols
- SRC_cd7894632d0a | sheet 2, label 'Stage' at pixels x1175-1340, y1957-2021 | Stage: building fill, storey number, roof mark
- SRC_78ae4e9d8616 | sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, brown=ADOBE
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid

## 11a6a660-a758-4433-acb6-f394237db28b

According to the study by Amegah et al. (2023), 3 users reported improved physical health and 54 users reported it had not.

### Evidence
- SRC_f2859e17ab7b | page 10, Table 4, block 'Improvement in physical health from use of green spaces' | Improvement in physical health from use of green spaces (n = 57): Yes…

## 11d58094-1c11-4694-b74e-08de597ed8b4

No, the passenger-station CSV is not a complete one-to-one copy of the XML's StopPlaces. There are 2,792 shared station GUIDs where the match is one-to-one, 0 GUIDs occur only in the CSV, and 8 GUIDs occur only in the XML. The XML contains 2,800 StopPlaces in total, while the CSV contains 2,792 rows.

### Evidence
- SRC_300616157ffd | column Id_Gare, rows 2-2793 | 2792 station rows, 2792 distinct Id_Gare
- SRC_ab3be2a176cc | StopPlace elements (GUID inside id FR:<code>:LMO:<GUID>:LOC) | 2800 StopPlaces

## 121f2e2d-e6b2-4545-acda-2237faf3691c

No, the 2,389 concatenated stop IDs do not represent the number of physical bus stops; there are only 2,265 distinct stop IDs, but this count includes 124 duplicate IDs that refer to the same physical stops, as verified by the 884 distinct names and 1,336 distinct coordinate pairs.

### Evidence
- SRC_625739440a7f | stops.txt, stop_id column | 966 stop rows
- SRC_e4d02c4824ef | stops.txt, stop_id column | 1,423 stop rows

## 1253846b-a687-4337-8d9d-bd84c1e9100f

The pair that maximizes the union of qualifying area while staying within the budget is the North quay study and Inspection corridor, covering a total cost of 17,538.88 units and a distinct qualifying area of 20,871.13 m².

### Evidence
- SRC_f717c60ec3d8 | feature_id=95c4250e-0f5e-451e-ae3b-43e00d23d466, hypothetical_audit_cost_units | North quay study cost 11,504.55
- SRC_f717c60ec3d8 | feature_id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c, hypothetical_audit_cost_units | Inspection corridor cost 6,034.33

## 125fe809-2cb5-4372-9894-0e6558d72e10

Based on the provided FACTS, the hypothetical installation requires 1,123.50 W (1.12 kW) of installed lighting power and generates 2,999.75 kWh of annual lighting energy.

### Evidence
- SRC_e962e3fc4df4 | line 2, column Lighting_Density | Lighting_Density = 7 W/m²
- SRC_89ab1f7a4441 | sheet ReadMe, cells A15 and D15 | Lighting_Density unit W/m²

## 12899bc7-a928-41e5-8743-cd0985234912

The pair that gives the greatest combined area is CG81TDJ17AXG (4,002.49 m²) and 46JPDFD7KW3E (987.18 m²), with a total of 4,989.67 m².

### Evidence
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m²
- SRC_19befa46a111 | feature id=46JPDFD7KW3E, geometry (MultiPolygon) | 46JPDFD7KW3E footprint in EPSG:2154 = 987.18 m²

## 129b49fc-d320-4d8a-b08c-860d597cd936

The focus building's LoD 2.2 mesh volume is 13.8% smaller than its LoD 1.2 mesh volume.

### Evidence
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid (25 faces), decoded vertices | closed-solid volume 582.1 m³
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 1.2 Solid (12 faces), decoded vertices | closed-solid volume 675.0 m³

## 129e782e-be8c-4a6a-91e7-232f69932a7a

The earliest scheduled arrival at Nilai Sentral is 09:45, achieved by taking the N30B bus which departs Terminal Port Dickson at 07:30, arrives at Terminal One at 08:27, waits 33 minutes, and then the N50 bus departs Terminal One at 09:00 to arrive at Nilai Sentral at 09:45.

### Evidence
- SRC_e4d02c4824ef | stop_times.txt, trip_id=R1705041_T2, stop_sequence 1 (TPD_PD) to 58 (T1_T1R) | N30B dep 07:30 TERMINAL PORT DICKSON, arr 08:27 TERMINAL ONE
- SRC_625739440a7f | stop_times.txt, trip_id=R1705007_T7, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 09:00 TERMINAL ONE, arr 09:45 NILAI SENTRAL

## 12a9ebdb-ea69-446c-897e-41aefba64d56

The total tariff cost for the 16 January 2012 exercise is €3,475.08, calculated from 28 labels priced at €0.12/kWh (totaling €1,575.29) and 68 labels priced at €0.25/kWh (totaling €1,954.20).

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 quarter-hour rows used for the tariff
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## 12ab2471-7560-47ae-a8f6-0dd4976c9e2a

No, the provided files cannot rank bus routes by danger per passenger journey because the source data lacks a bus route identifier and a passenger-journey exposure field. The available records only show 1,361 bus/coach vehicle records involved in 1,343 collisions, and no column exists to link these vehicles to specific routes or to calculate passengers per journey. To rank routes, one would need external data containing route identifiers and passenger counts per journey, which are not present in the supplied files.

### Evidence
- SRC_a1c476447c98 | vehicle_type=11, joined to collision police_force | 1,361 bus/coach vehicle records in 1,343 collisions
- SRC_e2c1af58e0f2 | police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1432 (vehicle vehicle_type) | vehicle_type 11 = Bus or coach (17 or more pass seats)
- SRC_a1c476447c98 | header row (all columns) | no route or passenger-journey column
- SRC_ec619d0d86cc | paragraph 3 | source population and limits

## 1340f4ba-e1a9-4847-97b4-ed0e52e4db50

The hypothetical new net total would be 125,851 trees, which is 851 above the 125,000 benchmark and therefore passes it.

### Evidence
- SRC_6eef62cb8980 | annee=2025, solde_net_cumule | 2025 cumulative net = 114201
- SRC_82ce8e61c4e0 | dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of…
- SRC_82ce8e61c4e0 | dataset_item.metas.default.modified | catalogue modified 2026-05-12T11:45:02+00:00
- SRC_1a80f3e7097f | paragraph 1 (flows, stock, negative removals, June 2025 update) | annual counts are flows; cumulative net is a stock; CSV stores remova…

## 1372f704-3cc1-463f-bedf-146d8fe00b8a

No, the provided files cannot determine what share of residents can walk to a public park in ten minutes because none of the supplied sources contain population or resident counts, and there is no park layer or walking/path network available in the raster data.

### Evidence
- SRC_5150452c4fae | feature properties | fields: shapeGroup, shapeID, shapeISO, shapeName, shapeType
- SRC_c0bd49744fb1 | section 2 (Classification values) | Built-up includes buildings, roads and other constructed surfaces; ur…

## 14703786-e833-4cc1-a684-241e4fe116a2

The script's calculation is incorrect because it uses a nominal shortcut that overstates the area by 40.4%, resulting in an inflated figure of 449.28 km² instead of the correct 320.0 km² derived from the geodesic sum of the 4,492,815 tree cells.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## 15328645-571a-404d-8048-fc1eff92d17a

No, the XML flag alone is not enough to recommend it as a working lift because the equipment-status.csv file indicates that the specific asset 'ASC.PMR 1013 ASA5' (id 003f7009-a023-452e-9eb2-5d8067b93abb) is in a "KO" (non fonctionnel) state. In NeTEx_20261102.xml, every equipment status attribute counts as "active," marking an inventoried item rather than a live working state. The actual working state is determined by the equipment-status.csv file, which shows the asset is KO (non fonctionnel). This state is updated hourly and reflects technical parameters, not just contractual availability.

### Evidence
- SRC_ab3be2a176cc | LiftEquipment id=003f7009-a023-452e-9eb2-5d8067b93abb (line 190345) | ASC.PMR 1013 ASA5: status=active
- SRC_5195dc68e716 | Id_equipement=003f7009-a023-452e-9eb2-5d8067b93abb (line 1083), Etat de fonctionnement | ASC.PMR 1013 ASA5: KO
- SRC_74b554b1291a | metas.default.description | OK = fonctionnel, KO = non fonctionnel, Inconnu = état inconnu

## 1677ccc8-6951-44b7-8b13-0139d3ceea54

We have been given daily records from January 1, 2011, to December 31, 2012, with a total of 731 daily records. The yr codes map as follows: yr=0 represents 2011-01-01 through 2011-12-31 (365 days), and yr=1 represents 2012-01-01 through 2012-12-31 (366 days).

### Evidence
- SRC_7824dbf4af25 | yr and dteday columns | yr=0: 2011-01-01 to 2011-12-31, 365 daily records; yr=1: 2012-01-01 t…
- SRC_7824dbf4af25 | dteday column, instant 1 to 731 | 2011-01-01 to 2012-12-31, 731 rows
- SRC_486d9b9703eb | section Dataset characteristics, field yr | yr : year (0: 2011, 1:2012)

## 16ec7355-7068-46bb-9800-d824a862313a

Across the six published entries from 2020 to 2025, the total gross planting is 116,823, total removals are 2,622, and the net addition is 114,201. The net addition is 2,622 less than the gross planting.

### Evidence
- SRC_6eef62cb8980 | annee=2020 to 2025, columns plantes_annuel, abattus_annuel | 6 entries: planted sum 116823, removed sum -2622
- SRC_6eef62cb8980 | annee=2025, plantes_annuel and abattus_annuel and solde_net_annuel and solde_net_cumule | 2025: planted 44635, removed -109, net 44526, cumulative 114201
- SRC_6eef62cb8980 | annee=2025, solde_net_cumule | 2025 cumulative net = 114201
- SRC_82ce8e61c4e0 | dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of…
- SRC_6eef62cb8980 | annee=2020, plantes_annuel and abattus_annuel and solde_net_annuel and solde_net_cumule | 2020: planted 4005, removed -545, net 3460, cumulative 3460

## 170daeee-4afd-4aab-970d-8caac61246d7

The mapped Tree cover area increased from 249.6 km² in 2020 to 320.0 km² in 2021, a total increase of 70.4 km², which represents a 28.21% increase compared to the 2020 figure.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2021 V2.0.0 edition, valid cells inside the boundary
- SRC_c0bd49744fb1 | section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, s…
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## 1724856f-448d-4a42-a653-a023f544c3cb

No, the percentage EUI change of -93.28% cannot be attributed solely to the different HVAC parameter; while HVAC_Efficiency changed from 3.9 to 0.7, other 16 inputs also differed between the two lines, and isolating a single parameter requires rows that vary only in that specific input.

### Evidence
- SRC_e962e3fc4df4 | lines 4 and 3, input columns | 16 of 22 ReadMe inputs differ
- SRC_e962e3fc4df4 | lines 4 and 3, column Energy_Use_Intensity | Energy_Use_Intensity: line 4 = 616.8982299518385, line 3 = 41.4514594…

## 178eba84-14c0-4ac7-9f1b-6e38e6fb578d

The highest simultaneous reported total for MT_125, MT_162, and MT_200 on 16 January 2012 was 1,605.64 kW, which is 77.08 kW (4.80%) lower than the sum of their separate maxima (1,682.72 kW).

### Evidence
- SRC_c895480d4a54 | columns MT_125, MT_162, MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | combined MT_125+MT_162+MT_200 on 2012-01-16: peak 1,605.64 kW at 18:45
- SRC_c895480d4a54 | column MT_125, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_125 2012-01-16: 96 rows, sum 3,416.54 kW-values, energy 854.14 kWh
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10…
- SRC_c895480d4a54 | column MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_200 2012-01-16: 96 rows, sum 74,732.38 kW-values, energy 18,683.09…
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## 17a24aeb-88ff-4a13-9570-eb4316b7021e

No, the combination does not make sense because a February 2024 usage of 125 MWh exceeds the annual threshold of 4 MWh defined for profile P011, and the profile's raw consumption ratio is 1.136 while its correction ratio is only 1.128%. You should first check the profile assignment and the unit before applying any P011 ratio.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, mois_annee=2024-02-01, columns ratio_consommation_corrigee_consommation_brute_profil_p011_grdf, ratio_correction_climatique_car_p011_grdf | February 2024 P011: corrected/raw 1.136, correction/CAR 1.128%
- SRC_caab194617f5 | page 4, section Profils, P011 | P011 = clients a relevé mensuel ou semestriel a faible niveau de cons…
- SRC_caab194617f5 | page 4 | profile indicators: GRDF-France only

## 17c8a8c6-6ca6-4f70-8002-b406a74cba4f

No; the count of 285 IfcSpace entities does not equal the number of apartments, as each space is a room while an apartment consists of several spaces sharing one flat label. The 80 distinct nonblank flat-label values range from 1 to 80, but 40 of these spaces carry the "-" placeholder. The source notes state that counting IfcSpace entities does not give the number of apartments because each space is a room and an apartment is several spaces sharing one flat label.

### Evidence
- SRC_9d189c949620 | AR_Ruum.722_Eluruumi_number on every IfcSpace | 80 distinct flat labels, 40 '-'
- SRC_2b362a842800 | sheet AR_Ruum, row 16 (L16) | Korteri (eluruumi) number (mitteeluruumi vms korral "-") [vastavalt M…

## 17ec9b34-128e-422e-a46b-d7b2ec6dad1e

Two buildings (AFNXDGS3A76N and RPJ52H7SWNR2) still need an outline because their shape is only a Point rather than a Polygon or MultiPolygon, meaning their footprint cannot be measured without an outline.

### Evidence
- SRC_19befa46a111 | feature id=RPJ52H7SWNR2, geometry | RPJ52H7SWNR2 shape is a Point
- SRC_19befa46a111 | feature id=AFNXDGS3A76N, geometry | AFNXDGS3A76N shape is a Point
- SRC_19befa46a111 | geometry.type of every feature | 98 polygon shapes, 2 Point shapes
- SRC_e0d7a21e2e5b | paragraph 3 | Field meanings, paraphrased from the official API documentation linke…
- SRC_c49f7085fa41 | all 100 objects, field rnb_id | 100 building objects, 100 distinct rnb_id

## 185c14fc-4d8b-452b-a630-dce2fe7729a7

For the 2024 gas sample in England and Wales, the typical use is best described by the median of 10,012.3 kWh, while the mean is 11,191.4 kWh. The mean is 11.78% higher than the median.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells Y27, AL27, L27 | 2024 All dwellings gas: mean 11,191.4, median 10,012.3 kWh
- SRC_68eec9486ea6 | line 5 | Means, medians, sample counts and population totals are different qua…

## 18983a50-4abf-437f-8869-6f52830e7391

No; the export contains no latitude/longitude columns, and 1,241 records have Street recorded as null.

### Evidence
- SRC_a9426f7d7b10 | Street is null | 1241 records
- SRC_a9426f7d7b10 | record keys (all records) | fields: _id, ID, Age, Condition, Proximity, BuildingNumber, Street, A…

## 18a9e136-04af-40c8-87e1-5508ab351834

No, an exact count cannot be derived from the published distance bands because the 100–199m band straddles the 150m threshold; the tightest possible minimum is 17 users and the tightest possible maximum is 27 users.

### Evidence
- SRC_f2859e17ab7b | page 8, Table 3, block 'Proximity of house to preferred green space' | Proximity of house to preferred green space (n = 57): <50m 13, 50 – 9…

## 19015b3f-d8b7-462e-b7c8-c78a8ce91cdb

No, the casualty is not the driver; the casualty is a passenger (class 2) with an age of 0, while the driver is a male (class 1) aged 60.

### Evidence
- SRC_65a39d9d2386 | collision_index=2025010606376, casualty_reference=1 | casualty_class 2, age 0
- SRC_a1c476447c98 | collision_index=2025010606376, vehicle_reference=1 | vehicle_type 11, age_of_driver 60
- SRC_e2c1af58e0f2 | collision_index=2025010606376 | collision record
- SRC_6ff2cf7300da | paragraph 1 | analysis convention

## 190c08e7-49a7-4188-b2ea-c1056051e2eb

There are 285 spaces marked heated and 0 explicitly unheated, but this is not evidence of metered heating use because the flag indicates a design classification rather than a recorded meter reading, and the model contains no metered or billed heating data.

### Evidence
- SRC_9d189c949620 | AR_Ruum.720_Köetav_pind on every IfcSpace | True 285, False 0
- SRC_2b362a842800 | sheet AR_Ruum, row 14 (B14, L14) | 720_Köetav-pind: Kas tegemist on köetava pinnaga?

## 191501a2-bcbd-466c-809e-a67a8c352af8

There are 727,810 records labelled 21, which is 3.03% of the total survey.laz file. No, I cannot confidently rename this class "trees" because the packet provides no definition for code 21, and it is not a standard class in the ASPRS LAS 1.2 specification.

### Evidence
- SRC_f0fbee606ae6 | point records, classification field (all records) | 24,049,593 records; codes [1, 2, 7, 9, 21]
- SRC_4d4d5999b8ba | paragraph 4 ('Raw height differences retain...') | do not infer a semantic label for an unexplained classification code;…

## 1922f8cc-1712-4f2d-b74d-3e1d5ca54b8b

You should take either N50 (trip R1705007_T6) or N52 (trip R1705016_T3) departing at 08:30 from Terminal One, which will result in an earliest arrival at Nilai Sentral at 09:15 on Tuesday 3 November 2026.

### Evidence
- SRC_625739440a7f | stop_times.txt, trip_id=R1705007_T6, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 08:30 TERMINAL ONE, arr 09:15 NILAI SENTRAL
- SRC_625739440a7f | stop_times.txt, trip_id=R1705016_T3, stop_sequence 1 (T1_T1) to 46 (NS_57R) | N52 dep 08:30 TERMINAL ONE, arr 09:15 NILAI SENTRAL

## 19aaa756-f839-4c0a-b5e9-74e3f468d757

No, the OsmRoad inventory of 20,666 records is not the count of separate roads because one single road, such as "Hämeentie," is stored as 159 separate way records.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmRoad, grouped by properties_json.osm_type | 20666 OsmRoad records: way 15298, node 5277, relation 91
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmRoad, osm_type=way, properties_json.name=Hämeentie | 159 separate way records named Hämeentie
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmRoad, osm_type=node, properties_json.osm_highway | 5277 node records, e.g. highway=street_lamp 2231, highway=crossing 18…

## 19c14448-43f4-4a17-9571-c544b1cdb88b

No, you cannot mix degrees and metres directly; the inventory coordinates (8.548822, 47.413622 degrees) must be transformed to Swiss LV95 metres (x/y = 2683783.95, 1252015.69) before calculating a 75 m distance.

### Evidence
- SRC_2af3e1e5670c | feature bauminventar.1: geometry.coordinates and properties.x / properties.y | lon/lat 8.548822, 47.413622 vs x/y 2683783.95, 1252015.69
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'For hypothetical planar distance/area questions, transform ...' | Transform native lon/lat from EPSG:4326 to EPSG:2056 with x/y order a…

## 1ae0ebbd-e58a-4b76-8d0b-ca3981eea2c0

The total area covered by both trees is 570.88 square metres, with an overlapping intersection area of 189.39 square metres.

### Evidence
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0029b9f2, kronedurch and gml:pos | 00008100_0029b9f2: kronedurch 22.0 m, point
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0029b9f6, kronedurch and gml:pos | 00008100_0029b9f6: kronedurch 22.0 m, point
- SRC_19438b79f2d9 | paragraph 3 | Question-defined circles and survey rules are explicit hypothetical c…

## 1af4836b-738a-4c81-86c7-59930c609c8d

The stops.txt file contains 2,868 total rows, but this is not a count of boarding platforms because the dataset includes non-platform entries such as 226 stations, 746 entrances/exits, and 1,118 generic pathway nodes. Additionally, 526 rows are assigned to numbered platforms, while 224 are rail replacement bus stops and 28 are generic nodes without platform codes. The 2,868-row count mixes stations, entrances, and generic nodes rather than counting only active boarding platforms.

### Evidence
- SRC_9d999a4195e2 | column location_type, all rows | blank: 778, 1: 226, 2: 746, 3: 1118
- SRC_d06cdc5bef2e | column stop_id, distinct values | 553 distinct stop_ids served
- SRC_acc30d17ad8d | Reading conventions, sentence 4 | Location types 0/blank,1,2,3 mean stop/platform,station,entrance,gene…

## 1b5c617d-c179-4340-b0b6-fc2d616c3c39

The supplied teaching CSV contains 8 client series, while the original dataset describes 370 clients.

### Evidence
- SRC_c895480d4a54 | header row (line 1) | header: timestamp + 8 client columns
- SRC_320634154ffe | data.abstract and data.num_instances | This data set contains electricity consumption of 370 points/clients.…

## 1b8082c9-8205-47c8-b0b7-ddc9151a6852

No, the field `is_active` indicates whether the RNB identifier is active rather than whether the building is currently occupied; it is distinct from the `status` field, which describes the physical state (e.g., "constructed") and the records contain no occupancy data.

### Evidence
- SRC_c49f7085fa41 | all objects, fields is_active and status | is_active {True: 100}; status {'constructed': 100}
- SRC_e0d7a21e2e5b | paragraph 3 | is_active concerns the RNB identifier; status describes physical stat…
- SRC_e0d7a21e2e5b | paragraph 4 | No height, measured roof surface, occupancy or metered energy consump…

## 1c02e517-afb6-4790-8cd9-56792cd47f0e

No, the later closing time does not mean the station is open longer. The holiday interval is 11 h 15 min (675 min), while the normal day is 12 h 15 min (735 min), resulting in a difference of -60 min (shorter on the holiday).

### Evidence
- SRC_fe5a1ab1b0b3 | Gare=Massiac - Blesle, UIC 0087734871, Jour=Samedi (line 3666), columns Horaire en jour normal and Horaire en jour férié | Samedi: normal 06:35-18:50, holiday 10:40-21:55

## 1c7bc3e3-d5a5-49dd-9a44-cca55bdcf537

The supplied building with the largest measurable footprint is CG81TDJ17AXG, with a size of 4,002.49 square metres. There are 98 polygon buildings with measurable footprints, totaling 17,085.10 square metres. The mean footprint for these buildings is 174.34 square metres.

### Evidence
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m²
- SRC_19befa46a111 | geometry of all Polygon/MultiPolygon features | 98 polygon footprints, total 17,085.10 m²

## 1d1103b2-a67f-4a14-b22f-993a3dad5ea9

There are 12 records in a 75-meter radius circle around anchor WD-10651, with the farthest record at 70.99 meters and the nearest record at 70.99 meters.

### Evidence
- SRC_6d18ee871a91 | all features within 75 m of WD-10651 (EPSG:2056) | 12 records within 75 m incl. anchor
- SRC_6d18ee871a91 | properties.baumnummer=WD-10651 (feature baumkataster_baumstandorte.28267) | anchor lon/lat 8.516043, 47.346903
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'For hypothetical planar distance/area questions, transform ...' | Euclidean metres in EPSG:2056, radius boundary included

## 1d545a2a-0164-4267-b383-c765415ae5b2

Yes, the feed indicates that the rider can remain on board due to a trip-specific type 4 transfer at Flinders Street Station. The incoming arrival at stop 11214 occurs at 15:40:00, while the onward departure at the same stop occurs at 15:44:00, resulting in a scheduled separation of 240 seconds (4 minutes). The trip is active on Wednesday 4 November 2026.

### Evidence
- SRC_d06cdc5bef2e | trip_id=02-ALM--73-T5-2212, stop_id=11214, stop_sequence=14, arrival_time | incoming arrival 15:40:00
- SRC_d06cdc5bef2e | trip_id=02-BEG--73-T5-3613, stop_id=11214, stop_sequence=1, departure_time | onward departure 15:44:00
- SRC_98d8b66003b6 | from_trip_id=02-ALM--73-T5-2212, to_trip_id=02-BEG--73-T5-3613 | transfer_type=4 at stop 11214; min_transfer_time blank
- SRC_acc30d17ad8d | Reading conventions, sentence 7 | A trip-specific type 4 transfer permits an in-seat continuation.

## 1d6a4082-81b1-4681-a180-6c133921a3b3

The detached-house group used 8,704.6 kWh more gas per capita than purpose-built flats in 2024, and the ratio of usage between the two groups was 2.32:1.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells O27, V27 | 2024 mean gas: Detached 15,295.8, Purpose built flat 6,591.3 kWh
- SRC_68eec9486ea6 | line 2 | ODS and XLSX are alternative publisher representations of the corresp…

## 1d73f7b8-7e34-441a-9f9e-3045a48836d1

No, the final record cannot be labeled "calendar year 2019" because the data file explicitly labels the period as "2018/2019", and the source notes confirm that the available data only covers a 1978–2019 range, providing no information on specific month boundaries.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cell A42 | period label '2018/2019' (stored as text)
- SRC_e7bcea2ef31f | notes | This data is available from 1978 - 2019

## 1dc0217e-65ca-463e-8274-3f8a4417e15e

7 equipment IDs were added, 1 disappeared, and the net change is +6 IDs.

### Evidence
- SRC_6afa987dea8c | placeEquipments (Lift/Escalator/TravelatorEquipment @id) | 2,537 equipment ids
- SRC_ab3be2a176cc | placeEquipments (Lift/Escalator/TravelatorEquipment @id) | 2,543 equipment ids

## 1dcc2703-7442-4618-9ae2-35d2a178236c

The join of the ENB2012 workbook and the CSV data resulted in 768 matching feature tuples; however, there is 1 Y1 cell (row 32, cell I32) that differs by more than 1e−10 (value 6.366 vs 6.37), while 0 Y2 cells differ by more than 1e−10.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns A:J | 768 workbook data rows
- SRC_5d3e57420268 | sheet Φύλλο1, cell I32 | Y1 = 6.366
- SRC_a08b15340994 | 768 records, columns X1..X8, Y1, Y2 | 768 CSV records
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 1e0748e7-b9ae-43cb-ae1d-a587a67e666d

No, we cannot filter the map cells to keep only classifications with at least 90% confidence because the supplied rasters are single-band categorical Map files holding class codes only, and there is no per-cell confidence or probability layer; the InputQuality product only reports observation counts and invalid observation percentages, not class-confidence percentages [E1, E2].

### Evidence
- SRC_c0bd49744fb1 | section 3 (Map and InputQuality) | The distinct InputQuality product reports counts of Sentinel-1 and Se…
- SRC_64eab3416b2b | TIFF band count and tag product_type | 1 band, LandCover Map

## 1e95c9f4-c419-4e37-8ad5-2169b2d6b674

No, the customer was not operating with no electricity demand for 2011 and 2012 because MT_370 had its first positive value on 2013-01-01 00:15:00 (8,086.49 kW), making zero rows in 2011 and 2012 due to the client existing after 2011 rather than having zero demand. The customer's first positive value occurred on 2013-01-01 00:15:00 (8,086.49 kW), and the last positive value occurred on 2015-01-01 00:00:00 (7,135.14 kW). There were 153 zero rows between these two positive values, with the longest interior zero run lasting 1.2 days. The publisher metadata states that values in kW must be divided by 4 to convert to kWh.

### Evidence
- SRC_c895480d4a54 | column MT_370, timestamp 2013-01-01 00:15:00 (line 70178) | MT_370 first positive value
- SRC_c895480d4a54 | column MT_370, timestamp 2015-01-01 00:00:00 (line 140257) | MT_370 last positive value
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…
- SRC_320634154ffe | data.additional_info.summary, line 3, sentence 2 to sentence 3 | Some clients were created after 2011. In these cases consumption were…

## 1ed6a738-af9b-45ed-a5cb-c6e21b222150

On 4 November 2026, 2,746 active trips prohibit bicycles, representing 4 of those 2,746 records. We should not use the whole trip table's count because it contains 134 bike-prohibited records across the entire calendar period 20261030 to 20261231, which would overstate the day's count by 130.

### Evidence
- SRC_26d049dc8687 | service_id in ['T5', 'T5+WD04_1', 'T5+WD07'], bikes_allowed=2 | 4 of 2,746 trips active on 20261104 prohibit bikes
- SRC_26d049dc8687 | all rows, bikes_allowed=2 | 134 of 36,042 trip records prohibit bikes
- SRC_acc30d17ad8d | Reading conventions, sentence 5 | Trip bike flag 2 prohibits bikes; wheelchair vehicle flag 1 indicates…

## 1f1d2109-a75a-4ebf-99fa-e502391cf8bd

The 2021 map label difference represents 22.73% of the jointly valid cells (556.0 km²), which is significantly less than the 28.21% area difference between the 2020 and 2021 tree cover editions.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2021 V2.0.0 edition, valid cells inside the boundary
- SRC_c0bd49744fb1 | section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, s…
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## 1f2196ba-fa27-4423-a8ed-6f2d3859bd7b

Yes, the headline is correct if it specifies Nairobi, 2012-2018, and 71% of road traffic deaths; however, the 2018 figure for Nairobi is 54% of crashes, not deaths, so the original 71% figure is valid only for the 2012-2018 period.

### Evidence
- SRC_78771532494d | excerpt p.13 (original p.14, printed p.11) | 71% of RTC deaths are pedestrians
- SRC_78771532494d | excerpt p.6 (original p.7, printed p.4) | 2018: 54% of crashes involved a pedestrian

## 1f444700-349c-444f-8cc1-b5b3579dab55

We should use the published cumulative entry of 114,201 trees, as it represents the running sum of annual net balances from 2020 to 2025 and avoids double-counting by only including the final year's entry, whereas adding every cumulative column would result in 281,360 trees.

### Evidence
- SRC_6eef62cb8980 | annee=2025, solde_net_cumule | 2025 cumulative net = 114201
- SRC_82ce8e61c4e0 | dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of…
- SRC_1a80f3e7097f | paragraph 1 (flows, stock, negative removals, June 2025 update) | annual counts are flows; cumulative net is a stock; CSV stores remova…

## 1f485499-dc32-4bff-af25-19fbe1592e36

No, the two supplied GeoJSON files cannot be used to locate buildings on a map because neither file contains a single usable geometry. The certificates-2022.geojson file has 22 features with 0 usable geometries, and the certificates-2025.geojson file has 42 features with 0 usable geometries. Analysis.md explicitly states that one should not infer missing geometries from file extensions or titles.

### Evidence
- SRC_001ef98f058f | features[*].geometry (FeatureCollection 'display_energy_certificate_2022.') | 22 features, 0 with geometry, 22 geometry null
- SRC_ed3535b00aaa | features[*].geometry (FeatureCollection 'display_energy_certificate_dcc_2025.') | 42 features, 0 with geometry, 42 geometry null

## 1f683eb8-febb-44a9-a268-f5b235e82075

The actual all-row mean energy use intensity is 215.53 kWh/(m2*year), while equal weighting of the two group means results in 215.51 kWh/(m2*year).

### Evidence
- SRC_e962e3fc4df4 | columns Weather_File, Energy_Use_Intensity, lines 2-812,637 | 2030: n=403,966, mean 213.11; Historical: n=408,670, mean 217.91
- SRC_63cc71defad6 | sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus…

## 1f776d8e-f5a9-4305-9eac-40821f7c4ce3

No, Age = 0 does not establish that the tree was newly planted this year; it is an undocumented integer code from a 2019 inventory dataset where a record with Act_height 15 exists alongside 34 other records with Age 0, and no code list is provided for this field.

### Evidence
- SRC_3670aa7c7878 | Tree_code = 607 (_id 1) | Act_height 15, Height 4, Age 0
- SRC_2c9766a7c172 | result.notes | A dataset containing trees in the DLR area in 2019. This dataset is o…
- SRC_36c9e32d5795 | paragraph 4 | Report the recorded numerical statistic without inventing unit conver…
- SRC_36c9e32d5795 | paragraph 1 | They are complete selected historic inventory resources, not an asser…

## 201d819f-40ab-4733-a725-23279afe68d2

No, an end-to-end working step-free route to each quay cannot be promised because 2 of the 5 lifts are non-functional (KO state) and 42 escalators/travelators are not step-free for wheelchairs. While the station-level flag indicates partial access for mobility-impaired users, the XML does not publish path links between lifts and quays, and the specific lifts serving each quay (Voies 54, 52, 51, and 53) are not all functional.

### Evidence
- SRC_5195dc68e716 | Id_equipement=003f7009-a023-452e-9eb2-5d8067b93abb (line 1083), Etat de fonctionnement | ASC.PMR 1013 ASA5: KO
- SRC_ab3be2a176cc | Quay elements of FR:75110:LMO:b1fb9e27-f0db-46bf-a753-dd21a7e306e3:LOC (lines 190375-190456) | 4 of 4 quay centroids = station centroid
- SRC_5195dc68e716 | Id_equipement=ce27072a-9f61-49d4-b705-6d8201b3579a (line 2211), Etat de fonctionnement | ASC.PMR 1014 ASA6: KO
- SRC_74b554b1291a | metas.default.description | OK = fonctionnel, KO = non fonctionnel, Inconnu = état inconnu

## 20547dbd-ac17-4440-babf-6b5023697715

No, you should not tell your colleague that there is no Outremont file in this package because the coverage table indicates the data is unavailable, not that the file itself does not exist. The separate file `outremont.csv` contains 7,683 data rows, and the catalogue confirms the resource was created on 2025-09-26.

### Evidence
- SRC_1da2ffe130b7 | result.resources[5] | 'Arbres publics - Outremont', last_modified 2026-07-20
- SRC_18ad7d6486a3 | all data rows (ARROND = 15) | 7,683 data rows for Outremont
- SRC_802b7f615d88 | row Numéro=15 (Outremont) | non; non; SIGMA; non; données non disponibles

## 20560b39-7aed-4bee-a217-b49e57ffb3a7

For Thames Valley in 2025, the difference between the severity-adjusted serious total and recorded serious casualties is +57.04 (734.04 minus 677). The adjusted number should be described as a modelled estimate representing the sum of record-level probabilities of being serious as if every force used injury-based reporting, not a count of recorded serious casualties.

### Evidence
- SRC_65a39d9d2386 | police_force=43 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Thames Valley: recorded serious 677, adjusted 734.04, fatal 58, IBRS…
- SRC_f52a2b9b119f | sheet 2024_code_list, rows 1712-1714 (casualty casualty_severity) | casualty_severity 1 = Fatal, 2 = Serious
- SRC_6ff2cf7300da | paragraph 4 | analysis convention

## 20abdd42-06bf-4526-a214-a71727cffccd

Recorded annual rentals grew from 1,243,103 in 2011 to 2,049,576 in 2012, representing an increase of 806,473 (64.88%) from the 2011 baseline.

### Evidence
- SRC_7824dbf4af25 | cnt summed by yr | 2011: 1,243,103; 2012: 2,049,576

## 23183b3d-bb34-42df-a4d5-d09b9675f65f

No, the built-up cells cannot provide the length of the road network because they include buildings, roads, and other constructed surfaces, and the files contain no road centrelines or road class, so road-network length (km) cannot be derived from these data.

### Evidence
- SRC_c0bd49744fb1 | section 2 (Classification values) | Built-up includes buildings, roads and other constructed surfaces; ur…

## 235dcbfa-6b38-4c5e-9301-63433546329f

The return via bridge BR1 and lift LI2 is not a walking-only route because the source assigns a traversal time of 60 seconds to the lift leg (vic:rail:BON_LI2_11229_elevator_1), which corresponds to mode 5 (lift).

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:BON_BR1_vic:rail:BON_EN3_walkway_1, vic:rail:BON_BR1_vic:rail:BON_LI2_walkway_1, vic:rail:BON_LI2_11229_elevator_1 | vic:rail:BON_EN3 -> 11229 legs total 162 s
- SRC_4777e72e4288 | pathway_id 11229_vic:rail:BON_EN3_walkway_0 | 11229 -> vic:rail:BON_EN3 legs total 36 s
- SRC_acc30d17ad8d | Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native…
- SRC_acc30d17ad8d | Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## 238b8e38-405e-4c37-85ba-0d6ad910cc3f

No, one cannot count every distinct Essence_Latin label in Montréal-Nord as a biological species because the data includes non-taxon placeholders such as 'SANS REMPLACEMENT' (600 rows), 'A CHOISIR' (195 rows), and 'VACANT' (78 rows), which represent site statuses rather than biological species. The dataset also contains mixed labels including 7 genus-only labels, 9 'SP.' unidentified species labels, and 66 cultivar/variety labels that reduce to approximately 86 distinct genus and species epithets.

### Evidence
- SRC_ed743ed98277 | column Essence_Latin = SANS REMPLACEMENT / A CHOISIR / VACANT | SANS REMPLACEMENT 600 rows; A CHOISIR 195 rows; VACANT 78 rows
- SRC_ed743ed98277 | column Essence_Latin, distinct values | 155 distinct Essence_Latin labels

## 23b0c7c2-3fd8-46a8-970e-af685f9921e2

Yes, the severity adjustment increases the Hampshire serious-casualty total by 43.11 (the signed change is -43.11, indicating the adjustment reduces the recorded total). The recorded total is 949 serious casualties, while the adjusted total is 905.89, resulting in a decrease of 43.11.

### Evidence
- SRC_65a39d9d2386 | police_force=44 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Hampshire: recorded serious 949, adjusted 905.89, fatal 37, IBRS 1632…
- SRC_6ff2cf7300da | paragraph 4 | analysis convention

## 23c0498d-d5fd-438d-a182-75910d3f0cc9

PVGIS 5.3 was released on September 22, 2024, and the latest data year included in that release is 2023.

### Evidence
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence 'PVGIS 5.3 was released on 22 September ...' | PVGIS 5.3 was released on 22 September 2024 [2].
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence '— Update and extension of the temporal ...' | ...ate and extension of the temporal coverage of the solar radiation…
- SRC_bcf6d961527d | PDF page 23 (printed p. 21), section 6 Summary and Conclusions, sentence 'This included the extension of the temporal ...' | ...on and meteorological datasets up to the year 2023 (the coverage i…

## 241eb132-9788-4a3c-b0a4-0e608bed67b1

The European share of PVGIS traffic decreased by 15.00 percentage points (from 69% to 54%) and represents a relative percentage change of -21.74%.

### Evidence
- SRC_bcf6d961527d | PDF page 12 (printed p. 10), section 3.1 Internet Access, sentence 'A large amount still originate from IPs ...' | Europe share now 54%, last year 69%
- SRC_bcf6d961527d | PDF page 12 (printed p. 10), section 3.1 Internet Access, sentence 'Figure 6 Geographic breakdown of sources of ...' | Figure 6 Geographic breakdown of sources of visitors to the PVGIS web…
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence '2 Unique visitors refer to all views ...' | 2 Unique visitors refer to all views occurring from the same IP addre…

## 24e7193a-c829-4015-bb02-c38a492ab016

The provided FACTS indicate that the smallest Y2 value is 16.08, which occurs at X8 = 3, and there is no tie for this minimum.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 554, 650, columns A:J | Y2 min 16.08, max 16.94 in subset
- SRC_5d3e57420268 | sheet Φύλλο1, rows 554, 602, 650, 698, 746, columns A:J | X1 = 0.74, X6 = 2, X7 = 0.4: 5 rows
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 25902f49-b821-486a-979e-45bb375fe481

No, the dictionary does not support treating Coord_X and Coord_Y as longitude and latitude; they represent projected easting/northing coordinates in the NAD83 MTM zone 8, whereas Longitude and Latitude are separate WGS 84 fields [E1, E2, E3, E4].

### Evidence
- SRC_38ac8a9325e9 | page 2, fields Coord_X and Coord_Y, Projection | Projection : Québec Modified Transverse Mercator (NAD83) – Québec MTM…
- SRC_38ac8a9325e9 | page 3, Dictionnaire des données, field Longitude | Longitude: Position géographique longitude (WGS 84)
- SRC_38ac8a9325e9 | page 3, Dictionnaire des données, field Latitude | Latitude: Position géographique latitude (WGS 84)
- SRC_38ac8a9325e9 | page 2, Dictionnaire des données, field Coord_X | Coord_X: Coordonnée x du point central de l’emplacement

## 25f916dc-8087-4e0f-b415-f3402b9d4598

No, weather category 4 does not mean there were no rentals. The only recorded hourly examples with this category were 3 instances (2011-01-26, 2012-01-09, and 2012-01-21), each containing rentals with counts of 36, 164, and 23 respectively, resulting in a mean count of 74.33.

### Evidence
- SRC_9653e8986c3b | weathersit=4, instant 586, 8855, 9124 | 3 rows, mean cnt 74.33
- SRC_486d9b9703eb | section Dataset characteristics, field weathersit | 4: Heavy Rain + Ice Pallets + Thunderstorm + Mist, Snow + Fog

## 260fc976-4d30-495c-8875-3cf11eb8f533

No. The grid values with no class-2 data represent areas of 175.94 hectares (1,759,367.65 m²), and a blank class-2 cell does not mean the ground elevation is zero; it simply indicates the absence of an eligible bare-earth record (such as water or buildings), leaving the elevation unknown.

### Evidence
- SRC_ab27302fdbf5 | band 1, all 452 x 452 cells (NaN = no value) | 202,361 cells with a value
- SRC_eef2ede17e57 | band 1, all 452 x 452 cells (NaN = no value) | 12,985 cells with a value; rest NaN
- SRC_736da2a3bcf3 | paragraph 'Teaching grids' | No interpolation or gap-filling is performed.

## 26d00e48-fad6-4314-8386-2196ae87aafa

Yes, the calculated value matches the reported Energy_Use_Intensity to two decimals. The formula yields 281.89, which equals the reported 281.89. The inputs confirm the area is 107.69 m² and the calculated result is 281.8934745101681, which rounds to 281.89.

### Evidence
- SRC_e962e3fc4df4 | line 2, column Energy_Use_Intensity | Energy_Use_Intensity = 281.8934745101681
- SRC_e962e3fc4df4 | line 2, columns HVAC_Efficiency, Total_Building_Area, Total_Heating_Energy, Total_Electricity_Energy, Electricity_Primary_Conversion_Factor, Heating_Primary_Conversion_Factor | values HVAC_Efficiency=0.8, Total_Building_Area=107.69, Total_Heating…

## 283d15fb-fb85-4643-8cdf-1453355d1e27

The snapshot contains 219,419 street tree records (INV_TYPE = R) and 116,876 off-street records (INV_TYPE = H), totaling 336,295 records. This count represents the data records within the provided snapshot, not the total number of trees on the ground.

### Evidence
- SRC_0de361fa3c73 | column INV_TYPE, value counts over 336,295 data rows | R 219,419, H 116,876
- SRC_38ac8a9325e9 | page 2, Dictionnaire des données, field Invent / INV_TYPE | Invent / INV_TYPE: Type d’arbre inventorié : H pour Hors rue R pour a…

## 285f7282-a4d8-498b-bc20-9cea80403f10

The reported average FBE claims figure increased by 6,837 (from 96,541 in 16/17 to 103,378 in 17/18), representing a 7.08% increase relative to 16/17.

### Evidence
- SRC_023c01f251ef | sheet Sheet1, cells B10 and B11 | 16/17 = 96,541, 17/18 = 103,378

## 289a8f13-c14b-488c-a596-9304a5e0253e

Foxrock-Carrickmines has 2,483 records and a mean Act_height of 8.72, while Ballinteer-Marley has 823 records and a mean Act_height of 9.24. Foxrock-Carrickmines has more records, and Ballinteer-Marley has the higher mean.

### Evidence
- SRC_3670aa7c7878 | Location = "Foxrock-Carrickmines", Act_height | 2483 records; raw mean Act_height 8.72
- SRC_3670aa7c7878 | Location = "Ballinteer-Marley", Act_height | 823 records; raw mean Act_height 9.24

## 289b4695-f1ec-41fd-85a7-6d55aa8fa619

There are 10 supplied buildings with a BDNB external reference but no BD Topo external reference; their RNB IDs are 9P9Q7A1KN78Z, SBSZGGYHDNFJ, AFNXDGS3A76N, CZ5GSPZNRB2T, WNP8P15PAA4H, V4EHWNB6TMTE, 6EPSJNF96AH7, 5VZKNY7G7FFG, GF5NDPT3BSQ3, and RPJ52H7SWNR2.

### Evidence
- SRC_c49f7085fa41 | all objects, ext_ids[].source | 10 buildings with bdnb but no bdtopo ext_id

## 29422909-83f4-4887-9623-716219cde8dc

Yes. The July 2026 reconciliation shows a raw consumption of 5,386 GWh, a corrected consumption of 5,442 GWh, and a published correction of +55 GWh. The computed difference of +56 GWh differs from the published correction by 1 GWh.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, mois_annee=2026-07-01, columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf, version | July 2026: raw 5386, corrected 5442, correction 55 GWh
- SRC_caab194617f5 | page 5 | definition of the correction column
- SRC_dc100a94ccc0 | line 4 | Keep the publisher's column names, reference periods and provisional/…

## 29606bcf-e0b7-438f-85e9-64ab9c184633

Approximately 5.17% of the 870,000 transport tweets were crash reports, which amounted to 45,000 reports distributed across 30,000 distinct crashes.

### Evidence
- SRC_78771532494d | excerpt p.8 (original p.9, printed p.6) to excerpt p.9 (original p.10, printed p.7) | 870,000 tweets; 45,000 crash reports; 30,000 unique crashes
- SRC_e8127c3e9140 | paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 29bf25fc-b81d-4fbc-83c2-fb6a89cc2823

No, these space flags and areas alone cannot tell us annual heating consumption in kWh or an energy-efficiency rating for this building. The provided FACTS confirm that while 285 spaces are heated (AR_Ruum.720_Köetav_pind), the sources contain no metered data, billed energy, or performance metrics to calculate consumption or efficiency ratings. The workbook defines 720_Köetav-pind as a design classification flag, not a meter reading, and lacks any climate data or energy efficiency class information. Consequently, the model holds no evidence of actual heating use or operational performance.

### Evidence
- SRC_9d189c949620 | AR_Ruum.720_Köetav_pind on every IfcSpace | True 285, False 0
- SRC_2b362a842800 | sheet AR_Ruum, row 14 (B14, L14) | 720_Köetav-pind: Kas tegemist on köetava pinnaga?
- SRC_cac67f78bb13 | SourceGuide.txt, scope sentence | The workbook describes modelling requirements and examples; the IFC i…

## 29d0ff6c-c085-4545-a9e0-754b60b6c803

There are 54,562 paired valid pixels with a negative DSM-minus-DTM value, representing 0.34% of the total 16,000,000 valid pairs.

### Evidence
- SRC_6341327af7f5 | band 1, full 4000x4000 grid, minus terrain.tif band 1 | 54,562 of 16,000,000 pairs < 0 m
- SRC_4d4d5999b8ba | paragraph 4 ('Raw height differences retain...') | raw height differences retain negative and extreme values (they are k…

## 29d5566f-c795-4b6c-a2d5-2097b25ccbea

No, there are no dates where the daily rental totals disagree with the sum of their hourly counts. The daily total (3,292,679) matches the sum of hourly counts for all 731 dates, resulting in a difference of 0.

### Evidence
- SRC_7824dbf4af25 | cnt column, all rows | sum cnt = 3,292,679
- SRC_9653e8986c3b | cnt column, all rows (summed by dteday) | sum cnt = 3,292,679

## 2a717a40-0b32-4bc8-a17c-58d405f5bc64

The argument is missing a counterbalance because the curfew hours are offset by a spike in crashes during pre-curfew hours; specifically, the report notes that reductions in curfew-hour crashes can be fully offset by an increase in crashes just before curfew due to behavioral changes like increased driving speed.

### Evidence
- SRC_78771532494d | excerpt p.27 (original p.28, printed p.25) | curfew-hour reductions can be fully offset by more crashes just befor…
- SRC_e8127c3e9140 | paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 2a8b8787-8241-471b-8632-719c37740344

No, the sheet does not have a height of 27.52 meters; that value represents the roof level, not the height above ground. You should use the recorded measured_height of 24.13 meters for the building's height above ground. The sheet also contains a recorded height of 27.52 meters, which is the stored roof level. The difference between the roof level and the ground level is 24.13 meters.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: measured_height, measured_height_uom, highestroof, lowestroof, groundlevel, brec_buildingheightnn, bbox_min_z, bbox_max_z | measured_height=24.13, highestroof=27.52, groundlevel=3.39
- SRC_37c01579003b | paragraph 3 | Source identity, match metadata, reported heights, envelope coordinat…

## 2b40448a-dccc-422d-bf6b-6f8a04e1318a

The slide cites 308 pedestrian casualties, which refers to everyone involved in a collision involving a bus/coach vehicle (1,361 records), not everyone linked to the bus vehicle itself (1,169 records). The difference between these two counts is 22 pedestrians.

### Evidence
- SRC_65a39d9d2386 | casualty_class, joined on collision_index (+ vehicle_reference for linked) | pedestrians: 308 in bus collisions, 286 linked to bus vehicles
- SRC_e2c1af58e0f2 | police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_a1c476447c98 | vehicle_type=11, joined to collision police_force | 1,361 bus/coach vehicle records in 1,343 collisions
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1432 (vehicle vehicle_type) | vehicle_type 11 = Bus or coach (17 or more pass seats)

## 2bbd6309-d3ca-4458-b22d-11e2702ad6b4

After trimming spaces, 6,060 of 16,235 DLR records have nonblank Location text, covering 37.33% of the full export.

### Evidence
- SRC_3670aa7c7878 | Location, trimmed nonblank | 6060 of 16235 records
- SRC_36c9e32d5795 | paragraph 1 | A null-only check differs from a trim-aware missing-text check.

## 2c2bb10d-2a8e-490a-b2f0-585e9705eb39

No, the two means do not measure the same thing; the mean of all 96 reported values (164.34 kW) is 14.94 kW lower than the mean of the 88 non-zero values (179.28 kW) after dropping zeros. The FACTS state that the mean of all 96 values is 164.34 kW, while the mean of the 88 non-zero values is 179.28 kW. The difference is 14.94 kW, which represents a 9.09% increase when zeros are removed. The sources clarify that the all-values mean includes zero rows, whereas the non-zero mean excludes them and thus describes only intervals with recorded consumption.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-03-25 00:00:00 to 2012-03-25 23:45:00 (lines 43105-43200) | MT_162 2012-03-25: 96 rows, sum 15,776.25 kW-values, energy 3,944.06…
- SRC_320634154ffe | data.additional_info.summary, line 4, sentence 3 | Every year in March time change day (which has only 23 hours) the val…
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## 2ce7e6d7-3a30-4861-9815-656821dacf41

For S9A8TZSDNXME, 14 parcel links were returned, and the largest share of the building geometry is parcel 59350298AD0274, which covers 92.09% of the building.

### Evidence
- SRC_73c107c36dd2 | [rnb_id=S9A8TZSDNXME].plots | 14 plots; largest 59350298AD0274 ratio 0.9209
- SRC_e0d7a21e2e5b | paragraph 3 | bdg_cover_ratio is the share of the building covered by that parcel,…

## 2d0f79df-75d4-4f3c-9b11-d956696b675e

No, the provided files cannot be used to tell a resident which bike station was nearest and had a bicycle available at 08:00 because the files only contain system-wide hourly counts and lack any station identifiers, location data, or bike availability status per station. To answer this question, we would still need a list of all bike station coordinates, a live or historical status feed to confirm bicycle availability at 08:00 for each station, and the resident's specific location to calculate walking distances to those stations.

### Evidence
- SRC_9653e8986c3b | header row | columns: instant, dteday, season, yr, mnth, hr, holiday, weekday, wor…
- SRC_486d9b9703eb | section Data Set | data aggregated on hourly and daily basis

## 2d348a43-192f-4cd9-9e84-1c18222f6157

The North quay polygon area is 81,306.89 m² and the selected-pixel area is 81,307.13 m², resulting in a difference of 0.24 m² (rounded from 0.23 m²). No, this is not necessarily a projection mistake; both areas are measured in the same EPSG:27700 metre grid, and the difference arises from the inclusion of whole 0.25 m pixels whose centres fall within the polygon boundary during raster support calculations.

### Evidence
- SRC_157f7bbe36d1 | feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700
- SRC_6341327af7f5 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | selected pixel count
- SRC_d6fbb6c886a0 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study
- SRC_4d4d5999b8ba | paragraph 3 ('For raster analysis, read...') | a geometric polygon area and centre-selected raster support area are…

## 2d756935-26c9-4eca-9350-06fd05f9c543

For the site visit centred on park tree 00008100_0014f10e, there are 8 returned tree points within 20 metres (including the centre tree), while 7 points lie within the 20-metre radius excluding the centre tree.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0014f10e, gml:pos | centre 00008100_0014f10e E 391969.38 N 5820205.05
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)

## 2e6b0310-f051-44c2-bfc8-6950df0cff75

There are 94 distinct native art_bot labels and 36 distinct gattung labels across both layers. The art_bot label count cannot be presented as a count of biological species because 25 of these labels are cultivar or trade-name labels, 10 are genus-only 'spec.' labels, and some are hybrids, meaning the count represents distinct botanical labels rather than unique species.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, art_bot and gattung | park art_bot and gattung labels
- SRC_3b4b65dd8e3d | all 395 wfs:member features, art_bot and gattung | street art_bot and gattung labels
- SRC_bcdbe3f3adae | xsd:element name=art_bot, xsd:documentation | art_bot = Baumart (Botanisch)

## 2f0c8d1a-207d-4fe8-9e5d-9f2ac22471e2

The free-basic-electricity claims workbook contains 10 records labeled from 08/09 to 17/18. Its value column header states that it contains an "Average FBE claims per year," which is an averaged claims indicator, not a total count or household count.

### Evidence
- SRC_023c01f251ef | sheet Sheet1, cell A2:B11 | 10 records, 08/09 to 17/18
- SRC_023c01f251ef | sheet Sheet1, cell B1 | value column header 'Average FBE claims per year'

## 2f7e8409-c799-4e6c-9b61-1cf5204527aa

Write the horizontal coordinate system as NAD83(2011) / Washington North (ftUS) (EPSG:6597) and the vertical reference as NAVD88 height (ftUS) (EPSG:6360), keeping them separate rather than inventing a single EPSG code.

### Evidence
- SRC_43a81f2c544c | WKT VLR (LASF_Projection 2112), COMPD_CS | NAD83(2011) / Washington North (ftUS) + NAVD88 height (ftUS)
- SRC_f7c1c25978c4 | lines 35 and 42, horizontal / vertical CRS sections | NAD83(2011) / Washington North (ftUS) : 1294 / NAVD88 height (ftUS) -…
- SRC_ba4d4f7707e8 | spref/horizsys (horizdn, spcszone, plandu) and vertdef/altsys | North American Datum of 1983 2011, SPCS zone 4601, U.S. feet; North A…

## 2fa84d08-411b-43e4-b4ef-73184ab2d52e

The qualifying period labels are 2014/2015, 2015/2016, 2016/2017, and 2017/2018, as these are the only periods meeting both criteria of reported loss strictly above 7% and having at least 700,000 customer accounts.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells H2:H42 and K2:K42 | screened columns, all 41 periods

## 2fba2039-aa20-487b-96c1-971e34125389

No, the difference is not evidence of a unit error; it is evidence of the site placement offset. The source states that the IfcSite placement is offset to Z = 14300 mm (14.30 m), meaning a storey with a declared elevation of 0 has a world Z coordinate of 14.30 m. The body of room 3-1 starts at Z = 14.30 m, which is consistent with the site offset and not an error. The separate FootPrint polyline placed in world coordinates gives 25.25 m², matching the Body footprint to 1.1e-10 m².

### Evidence
- SRC_9d189c949620 | IfcSpace #10599 Name='3-1' (GlobalId 2ca_7fVdg1tnEoP7lRg$Lz), Body representation (IfcFacetedBrep), world coordinates | footprint 25.25 m², Z 14.30-17.30 m
- SRC_9d189c949620 | IfcSite #89 placement IfcCartesianPoint #83 | site placement Z = 14300 mm = 14.30 m
- SRC_9d189c949620 | IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'
- SRC_9d189c949620 | IfcBuildingStorey entities, Elevation attribute and IfcRelAggregates | 7 storeys; raw elevations in mm

## 300bf545-6758-49eb-a8b1-d8d97a2552ca

The annual useful water-heating energy is 1192.07 kWh/year, and the annual input energy is 1490.09 kWh/year.

### Evidence
- SRC_e962e3fc4df4 | line 2, column Domestic_Hot_Water_Usage | Domestic_Hot_Water_Usage = 0.5
- SRC_89ab1f7a4441 | sheet ReadMe, cells A13 and D13 | unit liter/m²/day

## 30262197-7679-4899-8ed2-2d3dc3ec6fd0

The February 2024 timestamp indicates when the external reference link was created in the RNB system, not when the building was constructed. It specifically dates the creation of the record in the RNB system on 2024-02-06T14:22:50.243728+00:00 for the building record and 2024-02-08T09:57:45.847973+00:00 for the topographic link.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].ext_ids[id=bdnb-bc-24H3-19UD-18RU] | bdnb bdnb-bc-24H3-19UD-18RU, 2023_01
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].ext_ids[id=BATIMENT0000000289807053] | bdtopo BATIMENT0000000289807053, bdtopo_2023_09

## 302f2280-31c8-4193-8679-c544e862c4e1

There are 61 rows with the Species "Suitable Planting Location," and 2 of those rows have a Condition of "Fair (Reduced Vitality/Some Defects)." This does not confirm them as existing trees because the record contains a contradictory planting location label rather than a living tree, and they would not be selected by the Poor-and-tall screening rule due to the "Fair" condition.

### Evidence
- SRC_a9426f7d7b10 | Species = "Suitable Planting Location" | 61 records
- SRC_a9426f7d7b10 | Species = "Suitable Planting Location" AND Condition = "Fair (Reduced Vitality/Some Defects)" | 2 records
- SRC_36c9e32d5795 | paragraph 2 | The Poor-and-tall screening rule selects Condition exactly "Poor (Low…
- SRC_36c9e32d5795 | paragraph 1 | They are complete selected historic inventory resources, not an asser…

## 305d78ae-c44e-4100-9629-82f6e03fa1e8

No, we are not justified in silently changing the stored maximum Act_height of 89 to 8.9 because the source documents explicitly state that recorded numerical statistics should not have unit conversions or undocumented class-code meanings altered, and the value can be flagged as a suspected outlier rather than silently corrected.

### Evidence
- SRC_3670aa7c7878 | Act_height = 89 (max) | Tree_code 194608, 205204
- SRC_36c9e32d5795 | paragraph 4 | Report the recorded numerical statistic without inventing unit conver…

## 30a08018-04e6-4e57-9d9f-077ae330da2c

No, the product of maximum kVA, 8760 hours, and the average monthly load factor does not recover exact annual kWh because the maximum kVA represents apparent power, not real power, and the load factor is a monthly ratio relative to each period's peak, not an annual load factor against the single maximum kVA. Additionally, the load factor is blank for the 1978/1979 period, which is required for a complete annual calculation.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells B42, J42, D42 and F42 | 2018/2019: kVA, load factor, sold, purchased
- SRC_fc4cf6b1c950 | page 1, entry 'Maximum kVA' | definition of 'Maximum kVA'
- SRC_fc4cf6b1c950 | page 1, entry 'Average monthly load factor (%)' | definition of 'Average monthly load factor (%)'

## 30da4003-e8d1-4a2e-80b1-f8321ca8d61e

The supplied markers inside the limit are 244.70 m (1ZCBVGT8J9B2), 321.98 m (9P9Q7A1KN78Z), and 360.38 m (F4MYKX9KMHRT), all located 400 metres from CG81TDJ17AXG's marker.

### Evidence
- SRC_c49f7085fa41 | point of all objects; origin [rnb_id=CG81TDJ17AXG].point | 3 markers within 400 m of CG81TDJ17AXG

## 30fe1345-21de-4df6-aa0b-1e739ec1e7db

No, not every date has all 24 hour labels; there are 165 absent date-hour pairs on 76 dates, and the dataset contains 0 blank cells.

### Evidence
- SRC_9653e8986c3b | dteday and hr columns grouped by date | 165 absent date-hour pairs on 76 dates
- SRC_9653e8986c3b | all columns, all rows | 0 blank cells

## 3127a6d0-73b5-4748-a1fe-54fabd44bba2

The matched 2024 sample represents 211.99 TWh of gas consumption, calculated from 18,942,019 dwellings with a mean consumption of 11,191.4 kWh per dwelling.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells L27, Y27 | 2024 All dwellings: 18,942,019 dwellings, mean 11,191.4 kWh gas
- SRC_7b50b79b250d | sheet Cover sheet, cell A20 | The HM Revenue & Customs (HMRC) Council Tax Database (formerly the Va…
- SRC_7b50b79b250d | sheet Cover sheet, cell A21 | For gas, only properties with an annual gas consumption in the range…

## 332b362d-7b4c-4fdc-aa49-3c4874d1e331

The actual mismatching headers are 'Heating_Energy' in the CSV file (column Z) and 'Total_Heating_Energy' in the workbook, while the workbook contains 'Heating_Usage' (row 23) which does not exist in the CSV file.

### Evidence
- SRC_89ab1f7a4441 | sheet ReadMe, column A (A2:A32) | 31 names; Heating_Usage (A23)
- SRC_e962e3fc4df4 | header line 1 | 31 columns; Heating_Energy present

## 3347be93-12d5-44fa-9a3c-e5ed45d80f83

No. The audit found 6,321 keys unique to the inventory group (E1) and 10,234 keys unique to the register group (E2), meaning the number of keys occurring only in the inventory BK_ group is 6,321. Furthermore, because the register baumnummer values are missing from the inventory group, the keys cannot be labeled as planted or felled trees (E3).

### Evidence
- SRC_2af3e1e5670c | properties.baumnummer starting 'BK_' (prefix removed) | 77,229 distinct BK_ keys
- SRC_6d18ee871a91 | properties.baumnummer | 81,142 distinct register baumnummer values
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'Count records, not inferred physical trees. ...' | Count records, not inferred physical trees

## 34e9567c-d99a-4cda-9b6e-e248ff1ac401

The supplied period with the largest reported average FBE claims figure is 15/16, which has a value of 125,304.

### Evidence
- SRC_023c01f251ef | sheet Sheet1, cell B9 | 15/16 = 125,304.00

## 350ff8f9-fcf5-442f-aed9-6e1bc555ec80

No, the supplier's promise of less than 1% error is not a fair reading because the report states this applies only to "almost all cases" for modern crystalline silicon modules and does not guarantee accuracy for thin film technologies. Additionally, the updated coefficients had not yet been rolled into the online model, as the study was only under review at the time of publication.

### Evidence
- SRC_bcf6d961527d | PDF page 18 (printed p. 16), section 4.2 PV performance modelling, sentence 'The results show that the PVGIS power ...' | ...ean Absolute Bias Error (MABE) of less than 1% in almost all cases…
- SRC_bcf6d961527d | PDF page 18 (printed p. 16), section 4.2 PV performance modelling, sentence 'For the thin film technologies, the updated ...' | For the thin film technologies, the updated coefficients allow for a…
- SRC_bcf6d961527d | PDF page 18 (printed p. 16), section 4.2 PV performance modelling, sentence 'The study was submitted to scientific journal ...' | The study was submitted to scientific journal and is under review.

## 3534cde7-793b-4c07-acdb-959b4c42ee0f

Adding an upper HVAC bound of 4 would exclude 11,081 shortlisted rows (values 4.1 through 4.5) and leave 9,261 rows; it is not merely a harmless formatting change but a substantive filter that also removes the current lowest-EUI row at line 6944.

### Evidence
- SRC_e962e3fc4df4 | shortlist rows, column HVAC_Efficiency | 11,081 shortlisted rows > 4
- SRC_e962e3fc4df4 | filter Wall_Insulation_U-Value <= 0.35, HVAC_Efficiency >= 3.5, Weather_File == Historical, Building_Type == Terraced, Renewable_Energy_Usage == Yes | 20,342 rows meet the shortlist

## 35422437-71cd-43c8-a266-e8395c04828e

We do not have hourly coverage for 30 October 2012; there are 11 recorded rows with hour labels 13 through 23, but the first recorded hour label is 13 and the last is 23, leaving hours 0-12 unrecorded.

### Evidence
- SRC_9653e8986c3b | dteday=2012-10-30, instant 15885-15895, hr column | 11 rows; absent hr 0-12
- SRC_7824dbf4af25 | dteday=2012-10-30, cnt | daily cnt 1096
- SRC_486d9b9703eb | section Associated tasks, Event and Anomaly Detection | mentions 2012-10-30 (event search example)

## 35914c48-64ca-42e0-bf62-33ba1f71c6eb

No, the match is invalid because objectid 1 in the crown drawing (baumnummer SE-5521) does not match objectid 1 in the register (baumnummer nn-1851). Instead, the correct key to inspect is the baumnummer, where 200 of the 200 crown drawing baumnummer values occur in the register.

### Evidence
- SRC_6d18ee871a91 | properties.objectid=1 | objectid 1 is baumnummer nn-1851
- SRC_abecc73b3d4f | properties.objectid=1 | objectid 1 is baumnummer SE-5521
- SRC_6d18ee871a91 | properties.baumnummer=SE-5521 | register objectid 33334 for SE-5521

## 35bf771d-aa1c-4454-8370-ca4f34dd067e

No, operator A alone is not the complete set of routes in the supplied Seremban package. Operator B contributes 11 additional route IDs (N10A, N10B, N11, N30A, N30B, N31, N32, N34, N53, N70, N71), resulting in a combined total of 22 distinct route IDs.

### Evidence
- SRC_e4d02c4824ef | routes.txt, route_id column | 11 routes: N10A, N10B, N11, N30A, N30B, N31, N32, N34, N53, N70, N71
- SRC_625739440a7f | routes.txt, route_id column | 11 routes: N50, N505, N508, N51, N513, N52, N54, N56, N57, N60A, N60B

## 36603af3-1907-40d1-8824-3a2326f19b1a

The national mean travel time in the pragmatic scenario is 183.0 minutes shorter than in walking only, representing a 67.68% reduction.

### Evidence
- SRC_4a8d9f329087 | page 12, section 'Results' | national mean travel time S7 = 87.4 min
- SRC_4a8d9f329087 | page 1, section 'Abstract' | abstract: rounded hours

## 371cf691-d5eb-4a90-b8fa-07efe34c4f3a

Among the 1,169 bus/coach vehicle records associated with Metropolitan Police collisions in 2025, there were 829 passengers, which constitutes 70.92% of that linked casualty group.

### Evidence
- SRC_65a39d9d2386 | casualty_class, joined on collision_index (+ vehicle_reference for linked) | pedestrians: 308 in bus collisions, 286 linked to bus vehicles
- SRC_e2c1af58e0f2 | police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1432 (vehicle vehicle_type) | vehicle_type 11 = Bus or coach (17 or more pass seats)
- SRC_a1c476447c98 | vehicle_type=11, joined to collision police_force | 1,361 bus/coach vehicle records in 1,343 collisions

## 377d1f5b-8dfb-4628-b237-c2182daa6d8e

Yes, GRDF changed the reference climate around 2024, effective from January 1, 2024, based on the period 1991-2020. The change occurred because the previous reference used 1986-2015 data, and the new one is based on a 30-year historical record. We must mention this change in before-and-after comparisons because corrected consumption figures before and after January 2024 are computed against different reference climates, which can introduce a component of change due to the reference shift rather than actual consumption variations.

### Evidence
- SRC_caab194617f5 | page 3, Définitions, 'Remarque' paragraph | reference climate changed 01/2024: 1986-2015 -> 1991-2020
- SRC_059cdbb8cd36 | metas.default.description | A partir de janvier 2024, le calcul de la correction climatique s'app…
- SRC_caab194617f5 | page 3 | reference climate definition

## 380d7c9a-6313-4924-9a31-3accae777a09

The marker coordinates for S9A8TZSDNXME are longitude 3.106101287774778 and latitude 50.628715222462205 in WGS84; the building outline should be defined by the shape field, which contains the MultiPolygon geometry.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=S9A8TZSDNXME].point.coordinates | point [3.106101287774778, 50.628715222462205] (lon, lat WGS84)
- SRC_c49f7085fa41 | [rnb_id=S9A8TZSDNXME].shape | shape type MultiPolygon
- SRC_e0d7a21e2e5b | paragraph 3 | Field meanings, paraphrased from the official API documentation linke…

## 380ee610-ae9b-49f3-85ad-a47ccfc21860

No, the report does not prove that 7.4 million different people used the service in 2024 because the footnote defines "unique visitors" as all views occurring from the same IP address per day, which includes spiders and bots, meaning one person on multiple devices or days counts as multiple unique visitors.

### Evidence
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'In 2024, PVGIS has had 819 million ...' | 7.4 million unique visitors in 2024
- SRC_bcf6d961527d | PDF page 23 (printed p. 21), section 6 Summary and Conclusions, sentence 'It again registered strong internet traffic, with ...' | Conclusions give a different unique-visitor count
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence '2 Unique visitors refer to all views ...' | 2 Unique visitors refer to all views occurring from the same IP addre…
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'Although this definition might be debatable, it ...' | Although this definition might be debatable, it is interesting to see…

## 38845aa6-21e5-40ac-848b-7713c8fe646f

The publisher metadata attaches the "Datenlizenz Deutschland - Zero - Version 2.0" (link: https://www.govdata.de/dl-de/zero-2-0) to this tree-register service. This data licence is not for map tiles or software packages, but specifically for the tree-register service. It is defined in the publisher's CSW metadata and confirmed in the WFS capabilities fees section. The source notes clarify that no map tiles or third-party photographs are included in this data.

### Evidence
- SRC_154de5e9512c | gmd:resourceConstraints/gmd:MD_LegalConstraints/gmd:otherConstraints (useConstraints) | Datenlizenz Deutschland - Zero - Version 2.0
- SRC_50064e431b16 | ows:ServiceIdentification/ows:Fees | Für die Nutzung der Daten ist die Datenlizenz Deutschland - Zero - Ve…
- SRC_19438b79f2d9 | paragraph 4 | No map tiles or third-party photographs are included.

## 39bbd4e0-719c-4cfe-abf0-b5cc4d6d3136

No, the briefing cannot state that almost 69% of Burgos bus stops were fully accessible because the available data indicates that only 68.91% of stops met all critical requirements, while none of the 431 stops met the seven critical stop requirements [E1, E2].

### Evidence
- SRC_4007ccef1d66 | page 9, section 'Critical requirements' | 68.91% of the bus stops meet all critical requirements for access to…
- SRC_4007ccef1d66 | page 10, section 'Critical requirements' | Regarding the critical stop requirements (CS), at the time of the stu…

## 39ebdbbd-e33d-408e-ae18-aa72548e47e5

The figures differ by 0.3 percentage points, and the 46% figure is not a contradiction of the 45.7% figure because 45.7% rounded to the nearest whole number is 46%.

### Evidence
- SRC_78771532494d | excerpt p.9 (original p.10, printed p.7) | eight counties = 46 percent of fatalities
- SRC_78771532494d | excerpt p.13 (original p.14, printed p.11) | 45.7 percent of fatalities in 8 of 47 counties

## 3bca02ef-98cd-49e4-bc6a-96234942dc84

The collision changed from a 1998 event to a 2022 revision; the event year is 1998 and the revision date is 28/09/2022. The old values for local_authority_district (594), location_easting_osgr (190800), and local_authority_ons_district (E07000023) were replaced with new values for local_authority_district (599), location_easting_osgr (90800), and local_authority_ons_district (E06000053). This collision must not be treated as a new 2022 collision because its original accident year was 1998.

### Evidence
- SRC_19af4c6b9290 | accident_index=199850A310813 (3 rows: variable, previously_published_value, replacement_value, effective_date_of_change) | 3 changes, effective 28/09/2022
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1826 | effective_date_of_change = date change made

## 3bd94b72-0c92-4770-b2c9-0854e6c1a928

The total hypothetical support budget for 29–30 October 2012 is 280.30 credits, calculated as 44.50 credits for casual rentals (89 events × 0.50 credits), 205.80 credits for registered rentals (1,029 events × 0.20 credits), and 30.00 credits for fixed dates with recorded rentals.

### Evidence
- SRC_7824dbf4af25 | dteday 2012-10-29, 2012-10-30, columns casual, registered, cnt | 2012-10-29: cas 2, reg 20; 2012-10-30: cas 87, reg 1009

## 3c58d4ae-a490-459d-8e0e-928d990ef5f1

No, the North quay and Eastern blocks pair does not fit the audit budget; it exceeds the budget by 997.01 units (11,504.55 + 12,492.46 = 23,997.01 vs 23,000.00). However, a better pair like North quay and Inspection corridor fits within the budget by 5,461.12 units, covering 20,871.13 m². Other affordable combinations include North quay and Northern pocket, and Eastern blocks and Inspection corridor.

### Evidence
- SRC_f717c60ec3d8 | feature_id=95c4250e-0f5e-451e-ae3b-43e00d23d466, hypothetical_audit_cost_units | North quay study cost 11,504.55
- SRC_f717c60ec3d8 | feature_id=34b39390-5589-4174-9cd2-af6fdd4d796e, hypothetical_audit_cost_units | Eastern blocks study cost 12,492.46
- SRC_f717c60ec3d8 | feature_id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c, hypothetical_audit_cost_units | Inspection corridor cost 6,034.33
- SRC_4d4d5999b8ba | paragraph 3 ('For raster analysis, read...') | for combined areas union the selection before counting pixels; thresh…

## 3ce08d55-47de-48fe-824f-1262dc817b52

No, the value cannot be published as 100.91 tonnes because the source data only specifies a unit of kgCO2 per m² per year without providing the denominator to calculate a total annual figure; while the dataset includes floor area (40,862 m²), the emission rate per square meter is not confirmed, so multiplying the given value by the floor area assumes an undocumented basis that cannot be trusted.

### Evidence
- SRC_cbb06cd08102 | Building=Civic Offices (line 2), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Civic Offices 2025: E1, 40,862 m², heat 83.13, elec 201.44
- SRC_965feae5515b | paragraph 4 | Do not infer missing units, geometries, fuel breakdowns or field defi…

## 3d73a427-58f6-42ec-acb0-19b0b1f455fe

Yes, the national figures for people within one hour (41.6 million, 87.4%) and people beyond two hours (3.2 million, 6.7%) are complementary groups, accounting for 100% of the population. However, the paper notes that the 1–2 hour band is excluded from these groups, representing 5.9% of the population (2.8 million).

### Evidence
- SRC_4a8d9f329087 | page 12, section 'Results' | 41.6 M (87.4%) within 1 h, pragmatic
- SRC_4a8d9f329087 | page 3, section 'Population distribution and urbanization' | 2019 population 47.6 million
- SRC_4a8d9f329087 | page 16, section 'Discussion' | beyond 1 h = over 6 M (12.6%)

## 3e02362a-1e94-48ae-84a4-c308c3f7a6c2

CG81TDJ17AXG has an external ID of bdnb-bc-24H3-19UD-18RU in source version 2023_01, and it also matches with the external ID BATIMENT0000000289807053 in source version bdtopo_2023_09.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].ext_ids[id=bdnb-bc-24H3-19UD-18RU] | bdnb bdnb-bc-24H3-19UD-18RU, 2023_01
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].ext_ids[id=BATIMENT0000000289807053] | bdtopo BATIMENT0000000289807053, bdtopo_2023_09

## 3f57d36f-903d-4830-905e-d2e8a38bfb7d

Occupancy_Level is a headcount representing the number of people (e.g., 1, 2, 3, 4, 5, 6), not people per square metre. The workbook explicitly defines this value as the total number of people regularly occupying the building, not a density metric. Therefore, you should not multiply this headcount by floor area to calculate total occupants. You must divide the headcount by the floor area to determine the occupancy level per square metre.

### Evidence
- SRC_e962e3fc4df4 | column Occupancy_Level (O), all data rows | 6 distinct values: 1, 2, 3, 4, 5, 6
- SRC_89ab1f7a4441 | sheet ReadMe, cells A16 and D16 | Occupancy_Level unit 'Person', Input
- SRC_89ab1f7a4441 | sheet ReadMe, cells E16 | Occupancy_Level: The number of people regularly occupying the buildin…

## 3f802599-d758-4899-8a21-c2b185a11a3c

Do not label it inaccessible; the parent station (vic:rail:BBN) has a wheelchair_boarding value of 1, which the child record (Lift 1) inherits, meaning it is not a "no boarding" (value 2).

### Evidence
- SRC_9d999a4195e2 | stop_id=vic:rail:BBN_LI1, location_type, parent_station, wheelchair_boarding | location_type=blank; wheelchair_boarding=blank
- SRC_9d999a4195e2 | stop_id=vic:rail:BBN, wheelchair_boarding | parent station wheelchair_boarding=1
- SRC_acc30d17ad8d | Reading conventions, sentence 6 | A child boarding flag 0/blank inherits its parent where specified; pa…
- SRC_acc30d17ad8d | Reading conventions, sentence 8 | Empty numeric fields are not zero.

## 3f951fa1-cc97-46b1-8f3f-21b4eaeaec31

The owner label recorded for these returned trees is 'Land Berlin', and there are 1233 trees with that label.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, eigentuemer | eigentuemer: Land Berlin 838
- SRC_3b4b65dd8e3d | all 395 wfs:member features, eigentuemer | eigentuemer: Land Berlin 395
- SRC_bcdbe3f3adae | xsd:element name=eigentuemer, xsd:documentation | eigentuemer = Eigentümer (owner)

## 3f9efa94-f7dc-4535-a916-a471b9e420dd

No; summing all 768 Y1 values (17,131.93) cannot represent annual heating consumption because the 768 rows represent 12 simulated building shapes rather than distinct real buildings, and no physical energy units or annual period are defined for these simulation alternatives.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns A:J | 768 Y1 values
- SRC_584fe4da9221 | data.additional_info.summary | Ecotect simulations of 12 shapes, 768 samples
- SRC_584fe4da9221 | data.variables[name=Y1].units | Y1 units null
- SRC_ef090e9a42da | paragraph 2 | simulation alternatives, not bills or municipal inventory

## 3fb0bfdb-6b77-47a2-a447-648f0f81a17e

We have 2980 Building records, of which 2919 distinct original CityGML IDs were generated (61 were reused or were source_gml_id).

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label Building, properties_json source_gml_id else id | 2919 distinct normalised CityGML IDs
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label Building | 2980 Building-labelled nodes

## 41f0526b-765c-4914-8059-b8c09d1561f6

Spandauer Straße has the most street-tree records with 55, but this is not a whole-street Berlin inventory total because the query window excludes trees of the same street outside the specified coordinates.

### Evidence
- SRC_3b4b65dd8e3d | all 395 wfs:member features, strname | Spandauer Straße: 55 records
- SRC_19438b79f2d9 | paragraph 2 | The frozen WFS query requested bbox391000,5819500,392000,5820500 in E…

## 41fbafa1-cff8-4e85-bb09-d7b747d76e45

The eight counties labelled on Figure 2 are Kakamega, Kericho, Nakuru, Kisumu, Kiambu, Machakos, Nairobi, and Makueni. The colour scale measures fatal crashes per kilometre of road annually, with red indicating the highest risk (more than 5 crashes per km). The red end of the legend represents the most dangerous road segments, showing a rate exceeding 5 fatal crashes per kilometre.

### Evidence
- SRC_78771532494d | excerpt p.12 (original p.13, printed p.10), Figure 2 | Figure 2. Top Eight High-Risk Counties in Kenya, 2021-23
- SRC_78771532494d | excerpt p.12 (original p.13, printed p.10), Figure 2 map labels (OCR) | 8 labels: Kakamega, Kericho, Nakuru, Kisumu, Kiambu, Machakos, Nairob…
- SRC_e8127c3e9140 | paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 4278567c-fe61-4757-a2f1-b3c29654fb35

There are 100 building records in the extract, and no RNB IDs repeat. However, two buildings (AFNXDGS3A76N and RPJ52H7SWNR2) are represented only as Points and therefore have no measurable footprint.

### Evidence
- SRC_19befa46a111 | feature id=RPJ52H7SWNR2, geometry | RPJ52H7SWNR2 shape is a Point
- SRC_19befa46a111 | feature id=AFNXDGS3A76N, geometry | AFNXDGS3A76N shape is a Point
- SRC_19befa46a111 | geometry.type of every feature | 98 polygon shapes, 2 Point shapes
- SRC_c49f7085fa41 | all 100 objects, field rnb_id | 100 building objects, 100 distinct rnb_id
- SRC_e0d7a21e2e5b | paragraph 3 | Field meanings, paraphrased from the official API documentation linke…

## 4283d79d-c385-4c7d-8837-e5e72a14db36

No, the timestamps are not an hour apart; they are separated by only 0.046 seconds.

### Evidence
- SRC_05a9394d05c7 | wfs:FeatureCollection @timeStamp | 2026-11-04T13:02:07.609+01:00
- SRC_532eef0afda1 | top-level timeStamp | 2026-11-04T12:02:07.655Z

## 42b16149-2be3-4d9f-99aa-bd3d340c10b4

The value '11,00' is French decimal notation representing 11.00, not 1,100, because the file uses a comma as the decimal separator; converting it to a dot yields 11.00, which falls within the observed data range of 0 to 146.

### Evidence
- SRC_18ad7d6486a3 | column DHP, first data row (row 2 of the file) | DHP = '11,00'
- SRC_18ad7d6486a3 | byte offset 408 (file line 2) | byte 0xF4 invalid in UTF-8; cp1252 'ô'

## 42ba3d19-558b-47b3-a615-4b305f8b8a34

The streets should be described as unpaved (earth) and the sidewalks as wooden boards, as the historical map sheets explicitly state "Streets not paved" and "Board Sidewalks."

### Evidence
- SRC_78ae4e9d8616 | sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes
- SRC_6bc0da1d4d44 | sentences 1, 4, 6 | historical snapshot

## 43979b89-70e6-433d-bca3-201f6a7144c9

MT_162 reached its highest reported load of 622.48 kW on 2012-01-16 09:30:00, with a power value of 622.48 kW.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10…
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## 43f6db7e-701c-4a06-9b90-34becebb1cdd

There are 18 German genus labels that are null (8 in the park layer and 10 in the street layer), while 0 Latin genus fields are null.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, gattung_deutsch and gattung null | 8 German nulls, 0 Latin
- SRC_3b4b65dd8e3d | all 395 wfs:member features, gattung_deutsch and gattung null | 10 German nulls, 0 Latin
- SRC_19438b79f2d9 | paragraph 3 | Do not silently fill nulls or reinterpret zero measurements as a remo…

## 4400acff-f3e4-4a81-a863-b2043ede2c2d

The 2021 Cape Town tree-cover share is 28.21% larger than the 2021 eThekwini share, but this does not prove Cape Town is greener because both datasets represent only a portion of their respective municipalities. The 2021 Cape Town data covers 70.4 km² out of 320.0 km², while the 2021 eThekwini data covers only 949.8 km² out of the total 2,555.9 km² boundary. The 2021 eThekwini map includes 20.02% of the boundary that lies outside the supplied raster window. Therefore, the comparison is skewed by the fact that eThekwini's total area is significantly larger and includes non-tree-cover areas not captured in the raster window.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary
- SRC_5150452c4fae | features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2021 V2.0.0 edition, valid cells inside the boundary
- SRC_a062e48f5968 | band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 10 | Tree cover (10): 12,757,918 cells, 949.79 km²
- SRC_a062e48f5968 | raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011

## 4440035f-dba6-4aa4-a40a-64da859133b5

Yes, the colleague's approach was incorrect. The correct pooled percentage is 35.52%, which accounts for the unequal distribution of records between the park and street layers. The simple average of the two layer percentages (31.50% and 44.05%) yields 37.78% because it incorrectly treats the 395 street records as having the same weight as the 838 park records. The correct weighting divides the total Tilia records by the total returned records (438 park + 395 street = 1233 total).

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, gattung | park-layer gattung counts
- SRC_3b4b65dd8e3d | all 395 wfs:member features, gattung | street-layer gattung counts

## 444c12be-3af3-4af7-8323-0e6269ce91ff

The street with the most Poor-and-tall screening records is BUSHY PARK with 33 qualifying records, and the street with the largest overall inventory is GRIFFITH AVENUE with 1005 records. No, the street with the largest overall inventory does not win the ranking because it has 25 Poor-and-tall records (rank 2), while BUSHY PARK has 33 (rank 1).

### Evidence
- SRC_a9426f7d7b10 | Street normalised = GRIFFITH AVENUE, all records | 1005 records, largest overall inventory
- SRC_a9426f7d7b10 | Poor-and-tall records grouped by normalised Street = BUSHY PARK | 33 qualifying records
- SRC_a9426f7d7b10 | Condition = "Poor (Low Vitality/Extensive Defects)" AND Height in 15 to 20m, 20 to 25m, Over 25m AND Species != "Suitable Planting Location" | 173 records meet the Poor-and-tall screen
- SRC_36c9e32d5795 | paragraph 2 | This is an organiser-defined inspection screen, not a diagnosis.

## 44e888ea-b127-45f0-809c-af4a7f9ef4e1

No, they did not move in the same direction. Requests decreased by 18.10% (from 1,000 million to 819 million), while unique visitors increased by 23.33% (from 6 million to 7.4 million).

### Evidence
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'The number of hits went down from ...' | previous year (2023): hits 1,000 million, visitors 6 million
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'In 2024, PVGIS has had 819 million ...' | 819 million hits, 7.4 million unique visitors

## 4561842e-c691-4087-ac83-b548f8da3c28

There are 77,229 inventory IDs from the BK_ namespace and 72,900 from the TLM3D_ namespace. They are not interchangeable because the BK_ namespace originates from the GSZ Baumkataster (tree register), while the TLM3D_ namespace originates from swisstopo's swissTLM3D landscape model, making them distinct input sources with different capture methods and accuracy levels.

### Evidence
- SRC_2af3e1e5670c | properties.baumnummer prefix (BK_ / TLM3D_) | BK_ 77,229, TLM3D_ 72,900
- SRC_2af3e1e5670c | properties.genauigkeit by baumnummer prefix | TLM3D_ rows carry 'TLM3D - ...' genauigkeit values
- SRC_9695810b87c3 | result.sszBemerkungen, sentence 'Auf Grund der Erfassungsgenauigkeit wird den ...' | Register information is given more weight because of its capture accu…

## 458438b2-6ab8-4519-aee1-fe4db5ecdb88

Montréal-Nord has 11,158 rows and 11,009 distinct Arrond/Invent/No_empl combinations. Yes, row counts silently overcount records because 149 rows represent keys that appear more than once, resulting in 129 keys covering 278 rows while 5 rows are exact duplicates.

### Evidence
- SRC_ed743ed98277 | columns Invent, Arrond, No_empl, all 11,158 data rows | 11,158 rows, 11,009 distinct Invent/Arrond/No_empl

## 459ba5de-4725-4d39-81fc-162853319778

No, the available facts cannot conclude that the OsmRoad inventory can be broken down into separate node, way, and relation counts because the provided facts only give the total OsmRoad record count (20666) and the counts of records that match other element types (5277 nodes, 15298 ways, 91 relations), but do not explicitly state that the OsmRoad inventory consists of a subset of these types or that all OsmRoad records are of a single element type.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmRoad, grouped by properties_json.osm_type | 20666 OsmRoad records: way 15298, node 5277, relation 91
- SRC_37c01579003b | paragraph 2 | Exact label membership matters: Building, OsmBuilding and OsmFeature…
- SRC_37c01579003b | paragraph 1 | It is not a new municipal survey.
- SRC_fe6123dfaea6 | paragraph 6 | Challenge adaptation: the supplied SQLite file is a projection of the…

## 45ef6630-1e6f-44e5-ac09-e047fff788e0

Based on the 2024 gas means, a hypothetical scenario with 80 detached homes and 120 purpose-built flats would result in a total consumption of 2,014.62 MWh. A 12% reduction in use would save 241.75 MWh, which translates to £16,922.78 in energy charges at £0.07 per kWh.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells O27, V27 | 2024 gas means: Detached 15,295.8, Purpose built flat 6,591.3
- SRC_68eec9486ea6 | line 2 | ODS and XLSX are alternative publisher representations of the corresp…

## 470ed480-8c9e-4639-94dc-bcf5892ee7f8

Wajir qualifies, as it is the only county among Garissa, Wajir, and Mandera with a scenario-7 one-hour access share below 30% even at the upper end of its published range (Wajir's upper bound is 27.23%, while Garissa's upper bound is 37.52% and Mandera's upper bound is 45.67%).

### Evidence
- SRC_4a8d9f329087 | page 14, Table 3, Scenario 7 column, rows Garissa, Wajir, Mandera | Garissa 35.35 [30.32–37.52]; Wajir 24.21 [21.47–27.23]; Mandera 40.72…
- SRC_4a8d9f329087 | page 10, section 'Modelling travel time' | speeds varied ±20% to define upper and lower uncertainty bounds

## 475a06f0-ccc0-47be-9ef4-7febad339fdb

On working days, the hour label with the highest mean count is 17 with a mean of 525.29; on other days, the hour label with the highest mean count is 13 with a mean of 372.73.

### Evidence
- SRC_9653e8986c3b | workingday=0 and hr=13, cnt column | mean cnt 372.73 over 231 rows
- SRC_9653e8986c3b | workingday=1 and hr=17, cnt column | mean cnt 525.29 over 499 rows

## 47cc824c-55f1-4fae-b4a0-214a1035315b

The average footprint among buildings with a polygon is 174.34 m², calculated from a total measurable footprint of 17,085.10 m² divided by 98 polygon buildings.

### Evidence
- SRC_19befa46a111 | geometry of all Polygon/MultiPolygon features | 98 polygon footprints, total 17,085.10 m²
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m²

## 48fc0042-3f5d-4c6b-9990-6f74fc9ad0b2

83.09% of CityGML Building records have at least one OSM enrichment link, with 2476 distinct buildings out of 2980 total buildings.

### Evidence
- SRC_022c9f4ad7d0 | table edges, relationship_type=ENRICHED_BY | 3011 edges, 2476 distinct start Buildings, 2484 distinct end OSM nodes
- SRC_37c01579003b | paragraph 3 | Use outgoing edge endpoints to follow graph relationships; use distin…

## 4955ecfb-703f-4b66-bc8c-d620413d0c46

405 stops received the full checklist, while 26 stops lacked any identification such as shelters, signage, or information displays. The 26 stops without identification were not entirely excluded from the analysis, as the presence of a line post and/or a shelter was assessed. For the remaining 405 stops, all requirements were reviewed.

### Evidence
- SRC_4007ccef1d66 | page 9, section 'Results' | Of these, 26 lacked any form of identification, such as shelters, sig…

## 4997f6a7-22f1-4bc1-9977-1587701bafb0

There are 2,320 blank DHP values, 150 present values equal to zero, and 0 present values negative.

### Evidence
- SRC_ed743ed98277 | column DHP, all 11,158 data rows | DHP: 2,320 blank, 150 zero, 0 negative

## 4a234914-4be4-4e6b-b32d-800b117c82e1

No, we cannot conclude that the 17.01% share represents the percentage of all service users who needed API help. This figure only reflects emails in the functional mailbox (33 out of 194 requests received), as many unique visitors never send emails and subject sorting was incomplete for 2024. The reported total of 194 emails is the denominator for the share of the mailbox, not the total number of service users.

### Evidence
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), Table 1, row API and row Total, column 2024 | API = 33, Total = 194 emails in 2024
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), section 3.2 User Queries, sentence 'In 2024 the JRC-PVGIS@ec.europa.eu functional mailbox received ...' | ...e JRC-PVGIS@ec.europa.eu functional mailbox received 194 email req…
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), section 3.2 User Queries, sentence 'Table 1 gives a subject breakdown, although ...' | ...ect breakdown, although for 2024 only a fraction of the emails wer…
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), Table 1, row Inbox (pending allocation), column 2024 | Inbox (pending allocation) = 19

## 4aae90b2-3a8c-46ef-aea4-fdb4f98f2e16

No, the register is not meant to cover every tree in Zürich, including all private gardens and woodland. It covers only city-maintained trees in street space, supplemented by selected private trees and fruit trees, while woodland and private land trees are excluded. The register contains 81,142 records, with 47,954 in Grünanlage, 23,257 in Strassenbaum, 7,608 in Obst, 2,312 in Kanton, and 7 in Strassenbaum (A). Even the city-wide inventory covers the city area excluding forest (Wald).

### Evidence
- SRC_6d18ee871a91 | properties.status (value counts) | Grünanlage 47954, Strassenbaum 23257, Obst 7608, Kanton 2312
- SRC_9695810b87c3 | result.notes, sentence 'Jedoch dient er als Kontroll- und ...' | The register is limited to city-maintained trees; there is no informa…
- SRC_9695810b87c3 | result.notes, sentence 'Deshalb soll zur Förderung interdisziplinären und ...' | Even the city-wide inventory covers the city area excluding forest (W…

## 4b3ce667-6def-49fa-af78-1792f43e0ad4

The GISID 00008100_00150580 is outside the inclusive box. It crosses the north edge (northing 5820500) by 0.38 metres.

### Evidence
- SRC_3b4b65dd8e3d | wfs:member gml:id=strassenbaeume.00008100_00150580, gml:pos | 00008100_00150580: E 391270.01759996, N 5820500.38479967
- SRC_05a9394d05c7 | all 838 wfs:member features, gml:pos | 838 of 838 points inside the box
- SRC_3b4b65dd8e3d | all 395 wfs:member features, gml:pos | 394 of 395 points inside the box
- SRC_19438b79f2d9 | paragraph 2 | A strict point-in-rectangle calculation must apply its stated coordin…

## 4b82882b-0564-45c9-9053-d72d7a0fd24c

The sum of the unfiltered flat-label selection for flat label 1 is 114.50 m², which includes spaces 1-2, 1-3, 1-1, and 105; however, if the standard category "Residential and Recreation" is also required, the sum becomes 36.10 m², excluding space 105 (KORIDOR) because its category is "Communication & Access".

### Evidence
- SRC_9d189c949620 | AR_Ruum.722_Eluruumi_number = '1' | 4 spaces: 1-2, 1-3, 1-1, 105
- SRC_9d189c949620 | AR_Ruum.722_Eluruumi_number on every IfcSpace | 80 distinct flat labels, 40 '-'

## 4bae11fa-4bef-4534-a5a5-710394f85ef1

When X7 changes from 0.10 to 0.40 with all other variables (X1 = 0.74, X6 = 2, X8 = 1) held constant, Y1 increases from 10.36 to 14.52, representing a 40.15% relative increase.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, row 74, columns A:J | X1 = 0.74, X6 = 2, X8 = 1, X7=0.1: 1 rows
- SRC_5d3e57420268 | sheet Φύλλο1, row 554, columns A:J | X1 = 0.74, X6 = 2, X8 = 1, X7=0.4: 1 rows
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 4bbadf49-1d40-4132-b402-b7fabe7e0a80

No, you should not move them into Saturday. The 172 collisions dated Sunday between 00:00 inclusive and 02:00 exclusive are kept on Sunday because the analysis convention defines these "Sunday-midnight questions" using the calendar date rather than shifting them to the previous day, even though the time falls within the Saturday night window.

### Evidence
- SRC_e2c1af58e0f2 | date, time, day_of_week=1, police_force filter | 172 Sunday 00:00-02:00 collisions
- SRC_6ff2cf7300da | paragraph 3 | analysis convention

## 4c061b01-0e8a-4db6-a47e-5a9b650af020

No, the authors did not state that the mere absence of a shelter breaks the legislative requirement; they explicitly stated that the presence of a bus shelter is not a legislative requirement. The authors treated shelter presence as a critical requirement for compliance with specific standards such as minimum step access (0.90 m), clear width (1.50 m to 25 cm in height), and headroom (1.35 m to 2.10 m), as detailed in Table 3 requirements [E2, E3, E4].

### Evidence
- SRC_4007ccef1d66 | page 8, Table 3, requirement CS.4 | CS.4 (critical, stop itself): Bus shelter clear width 1.50 m to 25 cm…
- SRC_4007ccef1d66 | page 11, section 'Critical requirements' | The presence of a bus shelter (CS2) at each stop is not a legislative…
- SRC_4007ccef1d66 | page 8, Table 3, requirement CS.2 | CS.2 (critical, stop itself): Existence of bus shelter
- SRC_4007ccef1d66 | page 8, Table 3, requirement CS.3 | CS.3 (critical, stop itself): Bus shelter side/ centre, min step acce…

## 4c7b0f6d-6d9e-4cb5-8efd-804d0d50128e

Yes, the historical Tree cover area from the 2020 City of Cape Town boundary can be used in a planning briefing, though it is not a current tree survey. The label should be "Mapped Tree cover class area, ESA WorldCover 2021 v2.0.0 (10 m), within the 2020 City of Cape Town boundary."

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²
- SRC_c0bd49744fb1 | section 2 (Classification values) | Tree cover includes areas dominated by trees with cover of at least 1…
- SRC_58d3e1c9a361 | paragraph 2 | These files support historical map-based analyses.
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## 4d72e11f-a726-4ad0-9216-df66b1215c51

32.47% of the 77 minibuses had telematics devices, while 52 minibuses had feedback collection without those devices. Collecting passenger comments is worthwhile because the data from sensors alone does not explain driver behavior, whereas open-ended comments reveal why drivers might be unsafe and what passengers prefer regarding amenities and service quality.

### Evidence
- SRC_78771532494d | excerpt p.26 (original p.27, printed p.24) | 77 minibuses with feedback; telematics on 25

## 4d96b5e9-bd18-4732-b3f0-3df0f60a1324

No, the supplied catalogue does not indicate which code means north. The X6 orientation codes appearing in the data are 2, 3, 4, and 5, but the metadata defines X6 as an unlabelled integer with no compass direction mapping provided in the source.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns F | X6 codes 2, 3, 4, 5
- SRC_584fe4da9221 | data.variables[name=X6] | X6: Orientation, Integer, units null
- SRC_ef090e9a42da | paragraph 2 | no compass legend to be added

## 4dbd5921-8a62-4012-ba55-4cf64d8acba2

No, MT_003 and MT_162 do not agree with the blanket statement that all points are zero during the spring missing hour at 01:15 on 2012-03-25. While MT_162 reports a value of 0.00 kW, MT_003 reports 1.74 kW. The source notes state that the blanket zero statement applies only to the specific time window of 01:00 to 01:45, and the FACTS confirm that MT_003 has non-zero values during this period, contradicting the claim that all points are zero.

### Evidence
- SRC_c895480d4a54 | columns MT_003, MT_057, MT_125, MT_162, MT_200, MT_279, MT_347, MT_370, timestamp 2012-03-25 01:15:00 (line 43110) | values of all eight clients at this label
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-03-25 00:00:00 to 2012-03-25 23:45:00 (lines 43105-43200) | MT_162 2012-03-25: 96 rows, sum 15,776.25 kW-values, energy 3,944.06…
- SRC_c895480d4a54 | column MT_003, rows timestamp 2012-03-25 00:00:00 to 2012-03-25 23:45:00 (lines 43105-43200) | MT_003 2012-03-25: 96 rows, sum 182.45 kW-values, energy 45.61 kWh
- SRC_c895480d4a54 | column timestamp, date labels 2011-03-27, 2012-03-25, 2013-03-31, 2014-03-30 | spring clock-change days, 96 rows each
- SRC_320634154ffe | data.additional_info.summary, line 4, sentence 3 | Every year in March time change day (which has only 23 hours) the val…

## 4dfaccaa-548c-48cd-8d45-a100c159515b

No, a value of 50 does not represent a 50% chance of there being a building; it indicates the cell is classified as 'Built-up', which includes buildings, roads, and other constructed surfaces, but is not a probability or a count of individual objects [E1, E2].

### Evidence
- SRC_64eab3416b2b | TIFF tag legend | 50 = Built-up
- SRC_c0bd49744fb1 | section 2 (Classification values) | Codes identify classes; they are not probabilities or individual-obje…

## 4e41abc3-3226-41de-b439-fac8b9f02480

There are 341 DLR records listed for Weston Park, and the mean of their recorded Act_height values is 7.54.

### Evidence
- SRC_3670aa7c7878 | Site_name = "Weston Park", Act_height | 341 records; raw mean Act_height 7.54
- SRC_36c9e32d5795 | paragraph 4 | DLR raw Act_height summaries use every matching numeric value, includ…

## 4e70ec57-1f46-4342-a8b6-aca5e515927c

The feed is published by Transport Victoria, and the stop times should be in the Australia/Melbourne time zone (AEDT, UTC+1100).

### Evidence
- SRC_179f38e05b94 | agency_id=1, agency_name and agency_timezone | agency_name=Transport Victoria; agency_timezone=Australia/Melbourne
- SRC_acc30d17ad8d | Reading conventions, sentence 3 | Use the agency time zone.

## 4e8a831e-db7e-4c5f-ba2a-38c43fff3c52

No, you cannot cite the two-date decline as proof that an energy-efficiency retrofit worked. The data shows a 9.54% reduction in energy from June 2012 to June 2013, but this change is likely due to natural day-to-day variation rather than a specific retrofit intervention. Without a record of the intervention, occupancy, or weather conditions, the difference cannot be attributed to a retrofit.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2013-06-18 00:00:00 to 2013-06-18 23:45:00 (lines 86305-86400) | MT_162 2013-06-18: 96 rows, sum 27,251.33 kW-values, energy 6,812.83…
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-06-18 00:00:00 to 2012-06-18 23:45:00 (lines 51265-51360) | MT_162 2012-06-18: 96 rows, sum 30,124.07 kW-values, energy 7,531.02…
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## 4e909e0b-34a7-4046-bc25-8e55cf2f88f7

The diameter of the trunk is 31.83 cm.

### Evidence
- SRC_bcdbe3f3adae | xsd:element name=stammumfg, xsd:documentation | stammumfg = Stamm Umfang in cm
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0014f10e, stammumfg | 00008100_0014f10e: stammumfg = 100

## 4f8a6762-e487-4eff-a17e-1439774d3641

No, there are 812,636 data rows in the supplied v3 CSV, which is fewer than one million; therefore, the description "more than a million records" is incorrect, and these rows should be described as simulation records or configurations, not as real homes surveyed.

### Evidence
- SRC_e962e3fc4df4 | header line 1 to last line 812,637 | 812,637 lines = header + 812,636 data rows
- SRC_63cc71defad6 | sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus…

## 4f9660d7-f3d2-4c7b-8f29-dcacafd1ca95

There are 5 Miners Cabins lettered beside the fire-engine house in block L. The yellow fill indicates a frame structure, and the "1 X" markings indicate one and a half stories of roof coverings; neither of these markings indicates that the cabins are closed.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, brown=ADOBE
- SRC_78ae4e9d8616 | sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols
- SRC_cd7894632d0a | sheet 2, label 'Miners Cabins' at pixels x3621-3658, y7075-7420, and the small yellow outlines beside it | 5 yellow cabin outlines
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid
- SRC_cd7894632d0a | sheet 2, label 'Fire Eng. Ho.' at pixels x3840-3940, y7013-7112 | Fire Eng. Ho.: building fill, storey number, roof mark

## 4fa4902f-c43a-4276-bbbb-ffa11b703f8d

The average daily count on working days is 4,584.82, which is 2,292,410 / 500, while the average on other days is 4,330.17, calculated as 1,000,269 / 231.

### Evidence
- SRC_7824dbf4af25 | workingday=0, cnt column | 231 dates, sum 1,000,269
- SRC_7824dbf4af25 | workingday=1, cnt column | 500 dates, sum 2,292,410

## 500b8f3b-c95a-498f-ac8a-94fde998e5f8

No, the stored centre for the building is not a normal longitude/latitude pin but a Cartesian coordinate in metres (Easting: 25498468.916, Northing: 6675083.217) within the EPSG:3879 projection system, which requires conversion to WGS84 for geographic coordinates (Longitude: 24.972404, Latitude: 60.188577).

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: center_x, center_y, location | stored centre E 25498468.916, N 6675083.217 (EPSG:3879); location sri…
- SRC_022c9f4ad7d0 | table nodes, label Dataset, properties_json.crs | crs = urn:ogc:drf:crs:EPSG::3879
- SRC_37c01579003b | paragraph 4 | Projected coordinates use EPSG:3879 metres; z is in metres.

## 505ad393-7830-46d5-ac76-5d9eb921eafd

The formula yields a hypothetical peak-power estimate of 1,690.92 MW (1,690,921.58 kW) for the 2018/2019 period.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells B42 and I42 | 2018/2019: max kVA 1,708,346.72, power factor 0.9898
- SRC_fc4cf6b1c950 | page 1, entry 'Power factor at system peak (%)' | definition of 'Power factor at system peak (%)'

## 509b3d77-2779-4b59-acf8-6651158deb64

The enrichment join contains 3,011 links, representing 2,476 CityGML Building records and 2,484 OSM objects. Out of 2,980 total Building records, 2,476 (83.09%) have at least one OSM enrichment link, while 504 records have none. Additionally, 2,712 links target OsmBuilding objects and 299 links target OsmPOI objects.

### Evidence
- SRC_022c9f4ad7d0 | table edges, relationship_type=ENRICHED_BY | 3011 edges, 2476 distinct start Buildings, 2484 distinct end OSM nodes
- SRC_37c01579003b | paragraph 3 | Use outgoing edge endpoints to follow graph relationships; use distin…

## 50c85974-22e1-408e-8d20-0000b21a8a1f

No, the dictionary does not support a kW label; it defines Photovoltaic_Power as 'kWh/year' based on the ReadMe_21022024.xlsx sheet where cell E28 states the unit is 'kWh/year' and describes the value as 'Energy generated annually by photovoltaic systems installed in the building,' which contradicts the 'Power' (kW) unit.

### Evidence
- SRC_89ab1f7a4441 | sheet ReadMe, cells A28 and D28 | Photovoltaic_Power unit 'kWh/year', Output
- SRC_e962e3fc4df4 | column Photovoltaic_Power (AA), all data rows | 65 distinct values: np.float64(0.0) to 1233.25
- SRC_89ab1f7a4441 | sheet ReadMe, cells E28 | Photovoltaic_Power: Energy generated annually by photovoltaic systems…

## 50e252e0-68ac-4ac1-a4c6-7b3863e53fde

The two conventions disagree by 6.56°C, with the Readme reporting 9.84°C and the publisher metadata reporting 3.28°C for the first hourly record (instant 1, 2011-01-01 hr 0).

### Evidence
- SRC_9653e8986c3b | instant=1 (first row), temp | temp = 0.24
- SRC_486d9b9703eb | section Dataset characteristics, field temp | temp: Normalized temperature in Celsius. The values are divided to 41…
- SRC_2b60cf6d4341 | data.variables[name=temp].description | temp: Normalized temperature in Celsius. The values are derived via (…
- SRC_2b60cf6d4341 | data.last_updated | last_updated = Sun Mar 10 2024
- SRC_2b60cf6d4341 | data.variables[name=temp].units | units = C

## 524c7138-8db1-4a99-9267-a3c34deff6c4

There are 6 N57 departures leaving Nilai Sentral from 07:00 up to, but not including, 09:00 on Tuesday 3 November 2026, with specific times being 07:05, 07:25, 07:45, 08:05, 08:25, and 08:45.

### Evidence
- SRC_625739440a7f | stop_times.txt, trip_id R1705003_T8 to R1705003_T13, stop_id NS_NS departure_time | 6 departures 07:05-08:45

## 5266a198-becd-4f58-b04d-0b6ed0d281e5

No, the PDF and the coverage CSV do not agree on the code for L'Île-Bizard / Sainte-Geneviève, as the PDF lists code 24 while the coverage CSV lists code 22. The PDF also incorrectly assigns code 24 to Lachine, whereas the coverage CSV correctly assigns code 22 to L'Île-Bizard / Sainte-Geneviève. To join files by borough number, one must verify the code against the data files rather than trusting either document alone.

### Evidence
- SRC_38ac8a9325e9 | page 1, Unité géographique list | L’Île-Bizard-Sainte-Geneviève (24)
- SRC_802b7f615d88 | row Numéro=22 (L'Île-Bizard / Sainte-Geneviève) | non; non; EXCEL; non; données non disponibles

## 52e3a554-e897-4d68-872f-0dd978231482

No, the width of a 3D crown model cannot be used as a measured canopy width for a clearance decision. This is because the 3D object's width is derived by scaling a standard tree model to the total height attribute, meaning it was not created through actual field measurements and is not verified against present-day physical measurements.

### Evidence
- SRC_9695810b87c3 | result.sszBemerkungen, sentence 'So stimmt das 3D-Objekt in der ...' | The 3D object matches the height attribute and has a fitting width, w…
- SRC_d4e2d2d292c6 | paragraph 2, sentence 'Model/drawing results are not verified present-day ...' | Model/drawing results are not verified present-day physical measureme…
- SRC_9695810b87c3 | result.sszBemerkungen, sentence 'Basierend auf dem Attribut "Hoehe", welches ...' | Standard trunk and crown parts are scaled to the total-height attribu…

## 52e3ea7a-fc8e-4731-94a8-b68248fc6257

There are 247 vehicle records and 190 casualty records explicitly e-scooter-flagged. The vehicle records belong to 246 collisions, while the casualty records span 184 collisions. The difference exists because vehicle and casualty records are separate units, an e-scooter can carry multiple casualties, and the vehicle flag was introduced in 2023 while the casualty flag was introduced in 2025.

### Evidence
- SRC_a1c476447c98 | escooter_flag=1, collision police_force filter | 247 flagged vehicles, 246 collisions
- SRC_65a39d9d2386 | escooter_flag=1, collision police_force filter | 190 flagged casualties, 184 collisions
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1678 (vehicle escooter_flag) | vehicle escooter_flag 1 = Vehicle was an e-scooter
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1815 (casualty escooter_flag) | casualty escooter_flag 1 = Casualty was using an e-scooter
- SRC_e2c1af58e0f2 | police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025

## 5368dab4-9404-4eca-84bc-0d772128861a

No, the old CSV's 2010 total cannot be converted straight to tonnes of CO2 without additional data; the provided file contains only the number of populated months (12) and a sum of 5,785,469, but lacks the necessary energy carrier unit, fuel type, geographical boundaries, and emission factors to perform the conversion.

### Evidence
- SRC_1ca120860499 | column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469
- SRC_1ca120860499 | row Totals (line 14), column 2010 | 2010 Totals = 5,785,469
- SRC_b12998e7aab5 | result.notes | dataset contains gas and electricity readings, electricity split by b…
- SRC_1ca120860499 | header row (line 1) and row labels | only year labels and month names; no unit or carrier
- SRC_965feae5515b | paragraph 4 | Do not infer missing units, geometries, fuel breakdowns or field defi…

## 536d820d-99e2-4282-9878-c362e849295d

A circular crown with a diameter between 6 m and 9 m results in an area range of 28.27 to 63.62 m², which is carried by 4,456 records; however, summing these circles would not give measured canopy cover because the export assumes an ideal geometry without observed canopy polygons or coordinates.

### Evidence
- SRC_a9426f7d7b10 | Spread = "6-9m (Diameter)" | 4456 records
- SRC_36c9e32d5795 | paragraph 3 | The circular-crown exercise explicitly assumes a circle and uses the…

## 538aff5b-c39d-4c0a-923b-04ef1a564ba3

4 entries have a planting year of 2000 or later (WD-10646, WD-10654, WD-11616, WD-11614), representing 33.33% of the 12 selected entries.

### Evidence
- SRC_6d18ee871a91 | all features within 75 m of WD-10651 (EPSG:2056) | 12 records within 75 m incl. anchor
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'Hypothetical computations do not certify current ...' | Hypothetical computations do not certify current ground conditions
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'For hypothetical planar distance/area questions, transform ...' | Euclidean metres in EPSG:2056, radius boundary included

## 53949fcf-9dc3-4002-95f9-db954b866796

No, the 95th percentile of code-2 point Z (9.86 m) is not a measure of height above ground; it is an elevation above the vertical datum. The admissible raster height difference (11.56 m) is also not a measure of height above ground; it is a measure of surface-above-terrain height. Both measures are derived from the Eastern blocks study data.

### Evidence
- SRC_f0fbee606ae6 | point records, fields Z and classification=2, inside Eastern blocks study | 1,648,477 code-2 records; p95 Z 9.859 m
- SRC_157f7bbe36d1 | feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study polygon geometry, EPSG:27700
- SRC_6341327af7f5 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | DSM-DTM values for p95
- SRC_d6fbb6c886a0 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | terrain values subtracted for Eastern blocks study
- SRC_4d4d5999b8ba | paragraph 1 ('This packet uses the...') | preserve source elevations and distinguish point Z from surface-minus…

## 53989afc-5210-405f-98ae-3e289be5c5d2

The spread is 0.27, calculated as the difference between the largest Y1 value of 32.53 (row 533) and the smallest Y1 value of 32.26 (rows 530 and 531).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 530, 531, 533, columns A:J | Y1 min 32.26, max 32.53 in subset
- SRC_5d3e57420268 | sheet Φύλλο1, rows 530, 531, 532, 533, columns A:J | X1 = 0.98, X7 = 0.4, X8 = 1: 4 rows
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 539eea94-8859-47f1-9050-8ac8958e1bd1

Harbour-crossing study selects 712,739 code-9 point records, while Northern pocket study selects 282,068 code-9 point records; Harbour-crossing study selects 430,671 more records.

### Evidence
- SRC_157f7bbe36d1 | feature id=e40bb16a-6a8a-45f2-8c7e-9d232ba64f68 (properties.name=Harbour-crossing study) | Harbour-crossing study polygon geometry, EPSG:27700
- SRC_157f7bbe36d1 | feature id=d07483f9-f50c-40ba-a795-fd69b7440af6 (properties.name=Northern pocket study) | Northern pocket study polygon geometry, EPSG:27700
- SRC_f0fbee606ae6 | point records X/Y on or inside Harbour-crossing study, classification field | 2,486,995 records in Harbour-crossing study
- SRC_f0fbee606ae6 | point records X/Y on or inside Northern pocket study, classification field | 556,423 records in Northern pocket study

## 54bf8891-5067-4f8a-931c-b2e0af56d50e

No, the larger count of 35136 rows with a 2012 timestamp is not evidence of duplicate readings because the file contains 0 duplicate timestamps; the extra 96 rows (366 - 365) represent the extra quarter-hours in the leap year.

### Evidence
- SRC_c895480d4a54 | column timestamp, rows starting 2012- | 35136 rows with a 2012 timestamp
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## 54cc3f4c-8d6f-43db-ba47-dc649495464b

There are 23 total requirements, split into 12 critical and 11 non-critical. The 12 critical requirements are divided into 5 critical access to stop requirements (CA.1 through CA.5) and 7 critical stop requirements (CS.1 through CS.7). The 11 non-critical requirements are divided into 2 non-critical access to stop requirements (NCA.1 and NCA.2) and 9 non-critical stop requirements (NCS.1 through NCS.9).

### Evidence
- SRC_4007ccef1d66 | page 7, section 'Data collection and methodology' | As a result, a total of 12 critical requirements and 11 non-critical…
- SRC_4007ccef1d66 | page 8, Table 3 (Requirements analysed) | requirement ids CA, CS, NCA, NCS

## 5681338e-d065-411c-bd8d-819de2da3453

Yes, 192 matched groups are created when features X1 through X5 and X7 through X8 are held fixed, and every group includes all four recorded orientations (codes 2, 3, 4, and 5) because all 192 groups contain the full set of X6 codes.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns A:J | 192 groups over X1, X2, X3, X4, X5, X7, X8
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 568f28d2-0503-4299-8c04-739e4cbaef2f

The authors did not mark the requirement as unmet because the shelters have five horizontal stripes; they marked it unmet because none of the installed shelters meet the specific requirement for 'transparent enclosure signage' (CS5), which mandates two horizontal stripes of 5–10 cm width at heights of 0.70–0.80 m and 1.40–1.70 m, whereas the current five stripes are narrower and do not satisfy the standard.

### Evidence
- SRC_4007ccef1d66 | page 8, Table 3, requirement CS.5 | CS.5 (critical, stop itself): Appropriate and clear identification of…
- SRC_4007ccef1d66 | page 11, section 'Critical requirements' | None of the installed bus shelters meet the requirement for ‘transpar…
- SRC_4007ccef1d66 | page 16, section 'Discussion' | While some shelters already include signage, they do not meet the req…

## 585a7a0d-238a-44eb-bd98-155733aa2f78

The record is identified as gisid 00008100_00229f65 in the park (Anlagenbäume) layer. These fields alone do not establish that the tree was removed because the schema has no removal, felling, or status field, and zero measurements are not interpreted as removal events.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_00229f65, kronedurch and baumhoehe | 00008100_00229f65: kronedurch=0, baumhoehe=0
- SRC_19438b79f2d9 | paragraph 3 | Do not reinterpret zero measurements as a removal event

## 59c283d8-8fbe-47f9-bba2-02dcdbb7ab1d

No, the supplied paper does not support treating "0.45 cm" as a reliable construction specification because the printed nominal value is smaller than its own ±2 cm tolerance, resulting in a range of -1.55 cm to 2.45 cm, which makes the figure not usable; the document only reports compliance with a non-critical checklist item rather than defining a construction standard.

### Evidence
- SRC_4007ccef1d66 | page 8, Table 3, requirement NCS.7 | NCS.7 (non-critical, stop itself): 0.45 cm seat height clearance from…
- SRC_4007ccef1d66 | page 15, section 'Non-critical Requirements' | The seat height requirement (NCS7) is met in the majority of cases (9…

## 5a6fdc12-8fa7-4a11-bd5d-f69cbeadfbb0

The gas series covers mid-May to mid-May (e.g., mid-May 2024 to mid-May 2025), and the electricity series covers February to January (e.g., February 2024 to January 2025).

### Evidence
- SRC_7b50b79b250d | sheet Cover sheet, cell A4 | The gas years from 2018 onwards are mid-May to mid-May. For example,…
- SRC_7b50b79b250d | sheet Cover sheet, cell A11 | The electricity years used cover the period February to January. For…

## 5a7896d5-f097-438b-b9ee-7f8fb2775283

No. Downloading the inventory today does not make its positions or heights 2026 observations; the positions are from the 2021 Baumkataster, the heights are from the 2018 LiDAR data, and the download timestamp is 2022.

### Evidence
- SRC_2af3e1e5670c | properties.datenstand | datenstand 2021-07-06 08:50 to 2022-12-15 15:57
- SRC_9695810b87c3 | result.sszBemerkungen, sentence '- Baumkataster von Grün Stadt Zürich; ...' | Data basis (Datengrundlage) of positions and heights
- SRC_9695810b87c3 | result.sszBemerkungen, sentence '- LIDAR-Daten vom Kanton Zürich (https://www.geolion.zh.ch/geodatensatz/show?gdsid=24); ...' | Tree heights come from cantonal LiDAR data
- SRC_d4e2d2d292c6 | paragraph 2, sentence 'Model/drawing results are not verified present-day ...' | Model/drawing results are not verified present-day physical measureme…

## 5affc88c-d748-4a5e-a23c-e02dbaf11868

No, the supplied graph does not provide a route without stairs from La Trobe St (vic:rail:FGS_EN2) to platform 10920 under our rule. While the graph lists a route via the DP2 station (vic:rail:FGS_DP2) with a total traversal time of 102 seconds, this path includes stairs (mode 2) at both the DP2 and DP3 stops. Furthermore, the step-free model specifically excludes mode 2 (stairs), meaning no valid route exists for the permitted modes (1, 5, 6, 7) in the provided data.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN2_vic:rail:FGS_DP2_stairs_1, vic:rail:FGS_DP2_vic:rail:FGS_DP3_stairs_1, vic:rail:FGS_DP3_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN2 -> 10920 legs total 102 s
- SRC_9d999a4195e2 | stop_id=vic:rail:FGS_EN2, wheelchair_boarding | wheelchair_boarding=1
- SRC_4777e72e4288 | rows with from_stop_id or to_stop_id=vic:rail:FGS_EN2 | 1 links touch vic:rail:FGS_EN2
- SRC_acc30d17ad8d | Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native…
- SRC_acc30d17ad8d | Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.

## 5b0c8179-f6af-4637-8085-4a13eb1d98aa

Among the 10,175 rows with blank Location, there are 32 records that have a nonblank Site_name and 10,143 records where both fields are blank.

### Evidence
- SRC_3670aa7c7878 | Location blank AND Site_name trimmed nonblank | 32 records
- SRC_3670aa7c7878 | Site_name: IS NULL vs trimmed empty | null 0; blank after trim 10143
- SRC_3670aa7c7878 | Location, trimmed nonblank | 6060 of 16235 records

## 5bb6e3a7-2393-4da6-bcb0-0f28e9015506

The published cumulative net total increased by 70,308 trees between the 2023 entry (43,893) and the 2025 entry (114,201), which exactly equals the sum of the 2024 annual net (25,782) and the 2025 annual net (44,526).

### Evidence
- SRC_6eef62cb8980 | annee=2024, solde_net_annuel | 2024 annual net = 25782
- SRC_6eef62cb8980 | annee=2025, solde_net_annuel | 2025 annual net = 44526
- SRC_6eef62cb8980 | annee=2023, solde_net_cumule | 2023 cumulative net = 43893
- SRC_6eef62cb8980 | annee=2025, solde_net_cumule | 2025 cumulative net = 114201
- SRC_82ce8e61c4e0 | dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of…

## 5c2a53c3-11cf-47c5-ac1d-c345cc0d7f1f

No, the remainder is not a verified living-tree census; it contains 16069 records excluding 166 excluded items, but it still includes "Suitable location" (53), "Mixed Broadleaves" (51), "Mixed Broad/Conifers" (49), "Unknown - Broadleaf" (6), "Mixed Conifers" (6), and is explicitly a partial historic inventory without condition verification [E1, E2, E3, E4].

### Evidence
- SRC_3670aa7c7878 | Common_nam in (Stump, Vacant tree pit, Unknown - Dead) | Stump 118; Vacant tree pit 40; Unknown - Dead 8
- SRC_36c9e32d5795 | paragraph 4 | It does not certify the remaining records as living trees.
- SRC_36c9e32d5795 | paragraph 1 | They are complete selected historic inventory resources, not an asser…
- SRC_2c9766a7c172 | result.notes | partial representation of the actual tree count

## 5c65005b-1ba0-46f1-b7ac-31b241392bba

No, the supplied Kenya study cannot identify which side of a street has a safe step-free route to the nearest town because it lacks data on pavement, kerbs, street-side features, or step-free accessibility, and its analysis is limited to 1 km spatial resolution which may not capture all relevant infrastructure.

### Evidence
- SRC_4a8d9f329087 | page 10, section 'Modelling travel time' | analysis at 1 km resolution
- SRC_4a8d9f329087 | page 18, section 'Limitations' | physical access only; not affordability
- SRC_4a8d9f329087 | page 17, section 'Limitations' | nearest centre may be bypassed

## 5d428a4f-e736-430a-8969-024ecdfd7ce9

98.00% of the supplied buildings can be included in a polygon-footprint total, while 2.00% would be left out because two buildings (AFNXDGS3A76N and RPJ52H7SWNR2) are represented only as points with no outline.

### Evidence
- SRC_19befa46a111 | feature id=RPJ52H7SWNR2, geometry | RPJ52H7SWNR2 shape is a Point
- SRC_19befa46a111 | geometry.type of every feature | 98 polygon shapes, 2 Point shapes
- SRC_19befa46a111 | feature id=AFNXDGS3A76N, geometry | AFNXDGS3A76N shape is a Point
- SRC_e0d7a21e2e5b | paragraph 3 | Field meanings, paraphrased from the official API documentation linke…

## 5d8c502c-b3a1-44f8-b688-79c0a144fa72

The minimum score is 32.66, achieved by row 532 (X6=4, Y1=32.49, Y2=32.83), while the maximum score is 32.82, achieved by row 530 (X6=2, Y1=32.26, Y2=33.37).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 530, 532, columns A:J | S min 32.66, max 32.815 in subset
- SRC_5d3e57420268 | sheet Φύλλο1, rows 530, 531, 532, 533, columns A:J | X1 = 0.98, X7 = 0.4, X8 = 1: 4 rows
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 5d9abeb5-baba-4125-8e96-42074f3559f2

No, the provided data does not constitute an inventory of every tree in Montréal, as it excludes private gardens and non-municipal trees, and some boroughs are missing street trees. The dataset covers only 14 boroughs (E2) and focuses solely on municipal public-domain trees (E1, E3, E5), with specific boroughs noted as having no street trees (E4).

### Evidence
- SRC_1da2ffe130b7 | result.territoire | 14 borough codes
- SRC_38ac8a9325e9 | page 1, Métadonnées | Description * Collection des données des arbres de propriété municipa…
- SRC_38ac8a9325e9 | page 3, Métadonnées | Pour certains arrondissements, les arbres de rue ne sont pas présents.
- SRC_38ac8a9325e9 | page 3, field Propriété | Propriété : Propriétaire de l’arbre : Ville Copropriété : Propriété r…
- SRC_1da2ffe130b7 | result.notes | Données sur les arbres appartenant à la municipalité, désignés du « d…

## 5f4214ba-e320-470b-80e9-f53564d45ba3

There were 727 casualties aged 0-15, 125 with age missing (age_of_casualty = -1), and 10 with age recorded as zero in West Midlands in 2025.

### Evidence
- SRC_65a39d9d2386 | age_of_casualty, joined to collision police_force via collision_index | West Midlands (police_force 20): 727 aged 0-15, 125 age -1, 10 age 0
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1699 (casualty age_of_casualty) | age_of_casualty -1 = Data missing or out of range
- SRC_6ff2cf7300da | paragraph 2 | analysis convention
- SRC_e2c1af58e0f2 | police_force=20 (collision_index) | West Midlands (police_force 20): 4,738 collisions in 2025
- SRC_f52a2b9b119f | sheet 2024_code_list, row 22 (collision police_force) | police_force 20 = West Midlands

## 5f8d6e69-a665-4e70-a3cc-e39083992323

No, it does not matter whether passengers receive a private leaflet or if the station publicly announces GPS tracking because the study found that providing information privately had no effect on behavior, while public announcements were required to change behavior. The 25% drop in speeding alerts fell by 25% among the lowest performing companies after the public signs were erected.

### Evidence
- SRC_78771532494d | excerpt p.25 (original p.26, printed p.23) | 25 percent drop in speeding alerts among lowest performing companies
- SRC_e8127c3e9140 | paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 5fe569fc-5b53-4f0f-a1e3-0f608a945aea

79,574 records remain after excluding 1,568 records, which is a difference of 1,568 records. This does not substitute for a boundary overlay because the exclusion is based on a label attribute rather than a geometric point-in-polygon test against the municipal boundary. The register scope includes records outside the city, so the label 'ausserhalb Stadtgebiet' does not represent a spatial boundary.

### Evidence
- SRC_6d18ee871a91 | properties.quartier='ausserhalb Stadtgebiet' | 1,568 records labelled ausserhalb Stadtgebiet
- SRC_a906ac21f742 | result.spatialRelationship | spatial scope: Stadt Zürich und angrenzende Gemeinden

## 5fece190-b44d-415c-9c65-c9e5fdfa723d

20,342 simulation rows meet the shortlist.

### Evidence
- SRC_e962e3fc4df4 | filter Wall_Insulation_U-Value <= 0.35, HVAC_Efficiency >= 3.5, Weather_File == Historical, Building_Type == Terraced, Renewable_Energy_Usage == Yes | 20,342 rows meet the shortlist

## 605fad4c-9bcf-491d-90f4-204eea7804c1

The 10/11 claims figure is 64,385.72 to two decimals, and this fractional value does not make it an invalid count of unique households because it represents an average of annual claims rather than a count of households.

### Evidence
- SRC_023c01f251ef | sheet Sheet1, cell B4 | 10/11 stored 64385.722222222226, format #,##0

## 629669a8-0e9e-4f32-a081-3751a4c9eae7

The hour.csv file contains 17,379 records, which is 10 fewer than the 17,389 records stated in the publisher's catalogue.

### Evidence
- SRC_2b60cf6d4341 | data.num_instances | num_instances = 17389
- SRC_9653e8986c3b | data rows, instant 1 to 17379 | 17379 data rows
- SRC_486d9b9703eb | section Files | hour.csv: Records: 17379 hours

## 62cce95b-4bf8-4c8d-bce4-4310a6faabd2

No, the 1,600 kW cap does not cover the combined reported power at every label on 16 January 2012. The largest excess is 5.64 kW at label 2012-01-16 18:45:00, where the combined power reaches 1,605.64 kW. This exceeds the 1,600 kW cap by 5.64 kW. The combined power of MT_125, MT_162, and MT_200 at this label is 1,605.64 kW.

### Evidence
- SRC_c895480d4a54 | columns MT_125, MT_162, MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | combined MT_125+MT_162+MT_200 on 2012-01-16: peak 1,605.64 kW at 18:45
- SRC_c895480d4a54 | column MT_125, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_125 2012-01-16: 96 rows, sum 3,416.54 kW-values, energy 854.14 kWh
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10…
- SRC_c895480d4a54 | column MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_200 2012-01-16: 96 rows, sum 74,732.38 kW-values, energy 18,683.09…
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## 62f14f1c-a218-4ad5-8fd2-356fc21de4e6

You cannot conclude the exact missing surface area in percentage terms because the source notes explicitly state that the reported top-down area of 69.1 m² is derived from the 3D vector area of 85.1 m² and that the difference (16.1 m²) represents 18.9% of the 3D surface, but the question asks how much surface would be missed in percentage terms using the focus roof's top-down area, which implies a comparison with the building's total defined surface area. The source notes clarify that the 18.9% figure is of the 3D roof surface, not necessarily the total building surface area (90.84 m²) used in the attributes, and the source notes cannot answer whether the top-down area is an accurate representation of the building's total surface area or if the 18.9% is the only applicable metric.

### Evidence
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid, RoofSurface faces 21-24, decoded with metadata.transform | 3D roof area 85.1 m²
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), attributes b3_opp_dak_plat and b3_opp_dak_schuin | flat 0.3 m² + sloping 90.54 m² = 90.84 m²

## 63004a12-c16e-4a51-843a-b913e418c071

For the North Eastern pilot prioritizing the largest share outside one hour under scenario 7, the order is Wajir (75.79%), followed by Garissa (64.65%), and finally Mandera (59.28%).

### Evidence
- SRC_4a8d9f329087 | page 14, Table 3, Scenario 7 column, rows Garissa, Wajir, Mandera | Garissa 35.35 [30.32–37.52]; Wajir 24.21 [21.47–27.23]; Mandera 40.72…
- SRC_4a8d9f329087 | page 10, section 'Modelling travel time' | speeds varied ±20% to define upper and lower uncertainty bounds

## 634441d4-dbab-4d2a-8af7-fddc9ca9966d

Yes, the count for total rental bikes (cnt) always equals the sum of casual and registered bikers. This holds true for both day.csv (731 rows, 0 mismatches) and hour.csv (17,379 rows, 0 mismatches), as confirmed by the dataset characteristics where cnt represents the total rental bikes including both categories.

### Evidence
- SRC_7824dbf4af25 | columns casual, registered, cnt, all rows | 0 of 731 rows where cnt != casual+registered
- SRC_9653e8986c3b | columns casual, registered, cnt, all rows | 0 of 17379 rows where cnt != casual+registered
- SRC_486d9b9703eb | section Dataset characteristics, field cnt | cnt: count of total rental bikes including both casual and registered

## 65723dc8-1570-43a3-9105-d0fe5fdb0400

No, they are not measuring the same thing; one estimates the percentage of households feeling green spaces are depleting (643 out of 1914, or 33.6%), while the other estimates the percentage of households whose green spaces have lost or are losing their greenness (503 out of 1914, or 83.8%).

### Evidence
- SRC_f2859e17ab7b | page 11, Table 5, block 'Feeling of green spaces depleting in neighbourhood/community' | Feeling of green spaces depleting in neighbourhood/community (n = 191…
- SRC_f2859e17ab7b | page 8, Table 3, block 'Green spaces lost/losing its greenness' | Green spaces lost/losing its greenness (n = 600): Yes 503, No 97
- SRC_f2859e17ab7b | page 6, section 'Results' | text describing 33.6%

## 6590af32-fc29-4938-af66-f2357003950b

If the 1 interior hole(s) were filled, the footprint would be overstated by 37.49 m².

### Evidence
- SRC_19befa46a111 | feature id=2NFE43TWFY9K, geometry (MultiPolygon) | 2NFE43TWFY9K footprint in EPSG:2154 = 325.40 m²

## 65aae79b-da56-4e5b-a238-6044443bc8ce

No, one combined mean tree height cannot be published by averaging the DCC Height-band midpoints with DLR Height values because the inputs are fundamentally incompatible: the DCC data consists of text band midpoints for imputed data, while the DLR data consists of integer codes for observed data, they cover different councils and years, and the DLR mean is not an observed mean.

### Evidence
- SRC_a9426f7d7b10 | Height (value counts) | text bands incl. open-ended top band; nulls
- SRC_3670aa7c7878 | Height vs Act_height by code | Height is integer code 0-5; Act_height numeric
- SRC_9478c20ac637 | result['Date Range'] | Date Range 2024
- SRC_2c9766a7c172 | result.title / notes | Trees DLR 2019
- SRC_36c9e32d5795 | paragraph 3 | This is a conservative band-bound calculation, not midpoint imputatio…

## 65c108a6-5076-4888-b8cb-e7a16890e87d

The destination row arrives at 27:49:00 on Saturday 7 November 2026, which corresponds to 2026-11-07 16:49:00 UTC.

### Evidence
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3084, stop_sequence=27, arrival_time | stop 11214 arrives 27:49:00
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3084, stop_sequence=1, departure_time | first stop 11120 departs 26:38:00
- SRC_acc30d17ad8d | Reading conventions, sentence 2 | Hours beyond 24 extend the same service day.
- SRC_acc30d17ad8d | Reading conventions, sentence 3 | Use the agency time zone.

## 6644b254-578e-45bc-958b-82afa3a42abb

The hypothetical peak capacity is 17.8 kWp (17,845.9 Wp), calculated by applying 60% of the total 148.7 m² roof surface area to the 200 Wp/m² panel rating.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_b9470154-bb15-4253-bdb2-85f01a22d195_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 2: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2
- SRC_37c01579003b | paragraph 4 | A ring pos_list contains whitespace-separated x y z coordinates with…

## 6676a336-d798-47ae-bf5b-9df552cb4831

Yes, the 2025 entry for Swan Leisure (ID 448) has no Previous Rating value, but this does not establish that the building is new or that it is its first certificate. The FACTS state that an empty cell only shows the value is missing in the file, and the SOURCE NOTES confirm there is no construction or first-certification date, so a blank Previous Rating establishes neither a first certificate nor a new building.

### Evidence
- SRC_cbb06cd08102 | Building=Swan Leisure (line 24), column Previous Rating (empty) | Swan Leisure: Previous Rating blank

## 6705ba92-037d-46a7-9974-448a3958be9e

There are 9,270,522 records with code 2, which represents 38.55% of all point records (9,270,522 of 24,049,593); there are 5,169,935 records with code 9, representing 21.50% of all point records.

### Evidence
- SRC_f0fbee606ae6 | point records, classification field (all records) | 24,049,593 records; codes [1, 2, 7, 9, 21]
- SRC_4d4d5999b8ba | paragraph 4 ('Raw height differences retain...') | do not infer a semantic label for an unexplained classification code;…

## 675135cc-0a6d-49b4-8774-c33cdc0cc064

No, there are no rows where the Simple_Building_Energy_Rating disagrees with the first letter of Building_Energy_Rating, as all 812,636 rows match their respective first letters (A, B, C, D, E, F, G). No agreement proves these are official certificates for real addresses because the dataset consists of physics-based simulations without address, certificate, or assessor fields.

### Evidence
- SRC_e962e3fc4df4 | columns Simple_Building_Energy_Rating (A) and Building_Energy_Rating (J), all data rows | 0 rows where the simple rating differs from the first letter
- SRC_89ab1f7a4441 | sheet ReadMe, cells B2 and E2 | Simple_Building_Energy_Rating: Output; This indicates the overall ene…
- SRC_89ab1f7a4441 | sheet ReadMe, cells B11 and E11 | Building_Energy_Rating: Input; A categorical assessment of the buildi…
- SRC_63cc71defad6 | sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus…

## 67693a5a-f893-4859-a3ce-fe3fae33cb5a

No, the export is not an as-built record because the file's project phase is 'Eelprojekt' (preliminary design), and the source guide explicitly states that the workbook describes modelling requirements while the IFC is a separate export, meaning neither is a current operational certificate.

### Evidence
- SRC_9d189c949620 | IfcProject #68 'Maleva tänav 18 korterelamu', attribute Phase | Phase = 'Eelprojekt'
- SRC_2b362a842800 | sheet AR_Ruum, row 7 (G7:K7) | phase columns ES, EP, PP, TP, TJ
- SRC_cac67f78bb13 | SourceGuide.txt, scope sentence | The workbook describes modelling requirements and examples; the IFC i…

## 69b883f7-9a9a-41ce-a1d3-b7ba86f6619f

No, we should not drop the invalid row; we must report the geometry failure for tree WD-13735 (objectid 69, objid 171668) with the specific error Ring Self-intersection at coordinates [2680698.55499141, 1247600.92006605].

### Evidence
- SRC_abecc73b3d4f | feature baumkataster_kronendurchmesser.69 (baumnummer=WD-13735, objectid=69) | invalid polygon: Ring Self-intersection[2680698.55499141 1247600.9200…
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'Do not repair invalid geometries or ...' | Do not repair invalid geometries or silently drop them

## 69df102e-4242-4f81-b38a-0916e9bd8076

2,178,672 records were removed, leaving 4,194,400 remaining. Adding the withheld flag count (2,178,672) to the noise counts (20,748 + 2,143,054 = 2,163,802) does not work because those class 7 and 18 records with the withheld flag are already included in the removal total, leading to double-counting.

### Evidence
- SRC_43a81f2c544c | point records, withheld flag and classification field | withheld 2,178,672; class 7 20,748; class 18 2,143,054
- SRC_736da2a3bcf3 | paragraph 'Teaching grids' | Teaching grids: exclude records with the withheld flag or classificat…

## 6a0c9fc4-2aab-4589-914a-8797c2a32c4f

No, they do not tell the same story. For the common cohort (22 buildings), the simple mean increased by 7.99% (from 165.42 to 173.41 kWh/m²/yr) while the floor-area-weighted mean decreased by 1.17% (from 193.30 to 191.04 kWh/m²/yr). This divergence occurs because the simple mean is sensitive to small buildings with high intensity, whereas the weighted mean is dominated by the largest floor areas.

### Evidence
- SRC_132890ec7ad3 | columns Total m² and Electricity kWh/m²/yr (common cohort, 22 rows) | 2023: simple 165.42, weighted 193.30 kWh/m²/yr
- SRC_cbb06cd08102 | columns Total m² and Electricity kWh/m²/yr (common cohort, 22 rows) | 2025: simple 173.41, weighted 191.04 kWh/m²/yr
- SRC_965feae5515b | paragraph 1 | Building names are exact unique strings within each supplied certific…
- SRC_965feae5515b | paragraph 2 | A floor-area-weighted electricity mean is sum(area × electricity inte…

## 6a3f0926-6fb3-4d59-98be-db5c8bad264e

The supplied Stamm geometry for BK_WD-10651 has a vertical extent of 4.50 m (from Z 426.917 to 431.417), which is 15.50 m shorter than the whole-tree height attribute of 20.00 m, representing 22.50% of the total height.

### Evidence
- SRC_3f651df50a11 | feature bauminventar_3d.2 (baumnummer=BK_WD-10651, baumteil=Stamm) | Z 426.917 to 431.417; span 4.50 m; hoehe_baum_total 20.0
- SRC_2af3e1e5670c | properties.baumnummer=BK_WD-10651 | hoehe 20.0 m
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'Height extents are max(Z) minus min(Z) ...' | Height extents are max(Z)-min(Z) within the named 3D part, not automa…
- SRC_9695810b87c3 | result.sszBemerkungen, sentence 'Basierend auf dem Attribut "Hoehe", welches ...' | Standard parts are scaled to the total-height attribute Hoehe

## 6a453029-bb63-428b-99a3-d53c19ba7cd7

The average recorded building height is 13.59 meters, based on 2972 records that contain a measured height; 8 records are missing the height field entirely rather than having a zero value.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label Building, properties_json.measured_height | 2972 values, mean 13.59 m, 8 missing

## 6b837e1a-d1a3-40d4-a8db-b4bdbcec7547

No, Heyington's station-level flag of 0 does not settle access for all its stops; only the specific child stops have explicit values, with Heyington Rail Replacement Bus Stop (26194) having a wheelchair boarding flag of 1 and the two rail platforms (12263 and 12264) having a wheelchair boarding flag of 2.

### Evidence
- SRC_9d999a4195e2 | stop_id=vic:rail:HEY, wheelchair_boarding | parent station wheelchair_boarding=0
- SRC_9d999a4195e2 | stop_id=12263, location_type, parent_station, wheelchair_boarding | location_type=blank; wheelchair_boarding=2
- SRC_acc30d17ad8d | Reading conventions, sentence 6 | A child boarding flag 0/blank inherits its parent where specified; pa…
- SRC_9d999a4195e2 | stop_id=12264, location_type, parent_station, wheelchair_boarding | location_type=blank; wheelchair_boarding=2
- SRC_9d999a4195e2 | stop_id=26194, location_type, parent_station, wheelchair_boarding | location_type=blank; wheelchair_boarding=1

## 6bacba06-7493-4abb-820a-e94f7a3b28a2

No, the calculation of lighting plus equipment minus photovoltaic generation does not reproduce the Total_Electricity_Energy; the calculated value is 1,422.23 kWh/year while the reported total is 1,483.884 kWh/year, resulting in a gap of 61.65 kWh/year. This gap cannot be assigned to a particular missing component because the ReadMe documents define no further electrical end use beyond the three listed components. The largest absolute gap across all 812,636 data rows is 61.67 kWh/year, which is observed to be 5.00% of Photovoltaic_Power in 489,709 rows.

### Evidence
- SRC_e962e3fc4df4 | line 3, columns Interior_Lighting_Energy, Interior_Equipment_Energy, Photovoltaic_Power, Total_Electricity_Energy | Interior_Lighting_Energy=319.98, Interior_Equipment_Energy=2335.5, Ph…
- SRC_89ab1f7a4441 | sheet ReadMe, cells A29 and E29 | Total_Electricity_Energy: The total electrical energy consumed by the…
- SRC_89ab1f7a4441 | sheet ReadMe, cells A25 and E25 | Interior_Lighting_Energy: Annual energy usage for interior lighting.
- SRC_89ab1f7a4441 | sheet ReadMe, cells A26 and E26 | Interior_Equipment_Energy: Annual energy consumed by equipment inside…
- SRC_89ab1f7a4441 | sheet ReadMe, cells A28 and E28 | Photovoltaic_Power: Energy generated annually by photovoltaic systems…

## 6bcde794-45f9-4050-8bb0-b3a950921e42

11.99% of West Midlands casualties were under 16, calculated from 727 total under-16 cases out of 6,061 total casualties; using only known ages, the percentage is 12.25%, calculated from 727 under-16 cases out of 5,936 casualties with a known age.

### Evidence
- SRC_65a39d9d2386 | age_of_casualty, joined to collision police_force via collision_index | West Midlands (police_force 20): 727 aged 0-15, 125 age -1, 10 age 0
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1699 (casualty age_of_casualty) | age_of_casualty -1 = Data missing or out of range
- SRC_6ff2cf7300da | paragraph 2 | analysis convention

## 6bf68aff-e5be-4b75-8cb5-a0c24fbbcff0

Yes, you can reach KLIA2 by 08:45. You should use connection N52 (trip R1705016_T2) departing at 07:30, which arrives at 08:15 and allows a 10-minute wait at the interchange to catch N57 (trip R1705003_T12) departing at 08:25 and arriving at 08:45.

### Evidence
- SRC_625739440a7f | stop_times.txt, trip_id=R1705016_T2, stop_sequence 1 (T1_T1) to 46 (NS_57R) | N52 dep 07:30 TERMINAL ONE, arr 08:15 NILAI SENTRAL
- SRC_625739440a7f | stop_times.txt, trip_id=R1705003_T12, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 08:25 NILAI SENTRAL, arr 08:45 KLIA2
- SRC_625739440a7f | stop_times.txt, trip_id=R1705003_T9, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 07:25 NILAI SENTRAL, arr 07:45 KLIA2
- SRC_625739440a7f | stop_times.txt, trip_id=R1705007_T4, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 07:30 TERMINAL ONE, arr 08:15 NILAI SENTRAL
- SRC_625739440a7f | stop_times.txt, trip_id=R1705003_T13, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 08:45 NILAI SENTRAL, arr 09:05 KLIA2

## 6c3d4728-148b-44cc-b895-0fb0468bddec

For the hypothetical score $S = \alpha Y_1 + (1-\alpha)Y_2$, the scores tie at $\alpha = 0.40$, where the common score is 8.97. Row 26 is preferred for $\alpha \le 0.40$ and Row 28 is preferred for $\alpha > 0.40$.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, cells A26:J26 | row 26 values
- SRC_5d3e57420268 | sheet Φύλλο1, cells A28:J28 | row 28 values
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 6c65faf4-e945-43fd-a168-074c8d017147

No, these pages cannot be treated as the complete building inventory for the area. The API reports 60 and 58 matching buildings respectively, but each page contains only 2 and 3 features due to pagination and different bounding boxes, while the total distinct identifier count across all retrieved data is only 4.

### Evidence
- SRC_535ab8cab643 | numberMatched, numberReturned and features array | numberMatched 60, numberReturned 3, 2 features
- SRC_535ab8cab643 | links (rel=self, rel=next) | query bbox 85000,446700,85100,446800; a next page link exists
- SRC_a3f4365c0e45 | numberMatched, numberReturned and features array | numberMatched 58, numberReturned 6, 3 features
- SRC_a3f4365c0e45 | links (rel=self, rel=next) | query bbox 85000,446800,85100,446900; a next page link exists
- SRC_fba9b1d4b960 | paragraph '3DBAG' | page counters are not a substitute for inspecting the feature array

## 6ccf53c8-5cb9-44c0-b94c-8e1462c1a0c9

The document does not explicitly state the construction material for Arizona Brewery or its position relative to Fifth and Allen Streets because the OCR failed to locate the building's label or the specific street names on Sheet 2; Analysis.md requires preserving combined/uncertain source categories rather than inventing a single material or current observation, and OCR is an imperfect aid.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols
- SRC_78ae4e9d8616 | sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, brown=ADOBE
- SRC_6bc0da1d4d44 | sentence 14 | preserve combined categories
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid

## 6d57ac5d-6dba-43e9-a83a-57a659773b9f

There are 30 DCC entries with the label "Ancient (Ruin)" and 120 with "Over Mature (In natural decline)". No, these labels cannot be averaged to report an average age in years because the DCC Age is a descriptive life-stage category, not a numeric field of years.

### Evidence
- SRC_a9426f7d7b10 | Age = "Ancient (Ruin)" | 30 records
- SRC_a9426f7d7b10 | Age = "Over Mature (In natural decline)" | 120 records

## 6dce37d5-973b-45be-be55-2d7c79508b27

No, the figures are not a contradiction because the monthly average of 11.4 TB (11.42 TB when rounded) multiplied by 12 months equals 136.8 TB, which rounds to 137 TB. The graph is not a sound basis for claiming growth because the report explicitly states that the measurement method varied along the period considered, and the graph is intended only to show broad data volume rather than variations over time.

### Evidence
- SRC_bcf6d961527d | PDF page 12 (printed p. 10), section 3.1 Internet Access, sentence 'In 2024, 11.4 TB of data were ...' | 11.4 TB average monthly, 137 TB total for the year
- SRC_bcf6d961527d | PDF page 12 (printed p. 10), section 3.1 Internet Access, sentence 'Please note that the way this is ...' | Please note that the way this is measured has varied along the period…

## 6e23617a-ea38-4504-aa24-f13f77b73ef9

No, exact property-name matching would not reliably join the workbook's heated-area requirement to the export because the requirement name in the workbook ('720_Köetav-pind') differs from the model property name ('AR_Ruum.720_Köetav_pind') due to a hyphen versus an underscore. To handle this mismatch, one should normalize the names by converting hyphens to underscores and adjusting case sensitivity, then join on the specific property set identifier (AR_Ruum) combined with the numeric code (720) before verifying the data type (IfcBoolean) and the actual flag value (True for 285 spaces).

### Evidence
- SRC_9d189c949620 | AR_Ruum.720_Köetav_pind on every IfcSpace | True 285, False 0
- SRC_2b362a842800 | sheet AR_Ruum, row 14 (B14, L14) | 720_Köetav-pind: Kas tegemist on köetava pinnaga?
- SRC_2b362a842800 | sheet AR_Ruum, cell B14 | requirement name 720_Köetav-pind
- SRC_9d189c949620 | IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 720_Köetav_pind | model property name AR_Ruum.720_Köetav_pind

## 6f153d11-7949-472b-8630-67ae37cf72d2

H stands for "Hors rue" (off-street) trees, and R stands for "Rue" (street) trees, as defined in the inventory type code found in dictionary.pdf. The counts confirm this: the current snapshot contains 219,419 R records and 116,876 H records, while the north snapshot contains 8,573 R records and 2,585 H records.

### Evidence
- SRC_0de361fa3c73 | column INV_TYPE, value counts over 336,295 data rows | R 219,419, H 116,876
- SRC_ed743ed98277 | column Invent, value counts over 11,158 data rows | R 8,573, H 2,585
- SRC_38ac8a9325e9 | page 2, Dictionnaire des données, field Invent / INV_TYPE | Invent / INV_TYPE: Type d’arbre inventorié : H pour Hors rue R pour a…

## 701a5247-54c4-49ad-9203-373c79467ea9

No, Table 2 does not support that the newer release provides a finer solar-radiation grid, as both the satellite and reanalysis data maintain a 5 km resolution for SARAH-3 and 31 km for ERA5 respectively. The only change between the 2024 and 2025 reports is that sea coverage was added to the coastal zone.

### Evidence
- SRC_bcf6d961527d | PDF page 15 (printed p. 13), Table 2, row Solar radiation (satellite) | CMSAF SARAH-2 5 km -> CMSAF SARAH-3 5 km (unchanged)
- SRC_bcf6d961527d | PDF page 15 (printed p. 13), Table 2, row Solar radiation (reanalysis) | ECMWF ERA5 31 km -> ECMWF ERA5 31 km (unchanged)
- SRC_bcf6d961527d | PDF page 15 (printed p. 13), Table 2, row T2m, wind speed, wind direction, RH, SLP | Land: ERA5-Land & ERA5 9 km

## 70257725-5800-42d0-a7bd-4333572bee3e

No, electricity connectivity was measured in 2019, but under-five mortality was measured in 2014; the correlation between electricity connectivity and under-five mortality was not significant (p = 0.0834), whereas all other correlations were significant at p < 0.05.

### Evidence
- SRC_4a8d9f329087 | page 13, section 'Results' | all correlations significant except under-five mortality
- SRC_4a8d9f329087 | page 11, Table 2, SDG 3 indicator 3.2.1 | Under mortality rate: data year 2014
- SRC_4a8d9f329087 | page 11, Table 2, SDG 7 indicator 7.1.1 | Electricity connectivity: data year 2019
- SRC_4a8d9f329087 | page 11, section 'County level metrics and correlation with SDGs indicators' | indicator data from different years

## 70af7ec3-d8d2-4410-93b9-03db53278e24

Green fills in this key denote a specific building category rather than vegetation, so they cannot provide park or tree-cover totals. The map legend defines green as 'specials' (a building type), while the source notes confirm there is no separate park or tree-layer data. Therefore, the count of green buildings does not equate to the number of trees or park areas. This distinction is further supported by the analysis that symbols and mapped uses are not vegetation measurements.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, brown=ADOBE
- SRC_78ae4e9d8616 | sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols
- SRC_6bc0da1d4d44 | sentence 4 | symbol is not a vegetation measurement
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid

## 70c29c7b-c86a-4f17-994a-4c9296016a36

There are 15,962 DCC rows and 15,824 distinct ID values, with 22 ID values occurring more than once. An ID-only deduplication would discard 138 rows.

### Evidence
- SRC_a9426f7d7b10 | ID (all records) | 15962 rows, 15824 distinct IDs, 22 repeated
- SRC_36c9e32d5795 | paragraph 1 | Preserve literal IDs, JSON nulls and source categories.

## 70c7007e-b1f6-4bc1-8f1b-d194678c3797

For X1 = 0.74, X7 = 0, and X8 = 0, the orientation with the lowest Y1 is Code X6 = 4 with a value of 6.01, and the orientation with the lowest Y2 is Code X6 = 2 with a value of 10.90.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26, 27, 28, 29, columns A:J | X1 = 0.74, X7 = 0, X8 = 0: 4 rows
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26, 28, columns A:J | Y1 min 6.01, max 6.07 in subset
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26, 27, columns A:J | Y2 min 10.9, max 11.19 in subset
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 714cbc1b-8f9f-40ac-bf99-5ec7b136a61f

The record for woodland relation 76186 shows that access is tagged as "yes" (OsmVegetation natural=wood, access=yes), but this does not establish legal protection because there is no "protect_class" or "protected" tag present; missing properties are not zero or negative observations.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/76186, properties_json (osm_* and other_tags) | tags natural=wood, access=yes, hoitoluokitus_viheralue=C1, type=multi…
- SRC_37c01579003b | paragraph 3 | Missing properties are not zero or negative observations.

## 720e41c9-ca3e-467d-995b-0e0fb77546a6

The residential gas consumption per delivery point in Île-de-France in 2023 was 10.68 MWh per point, calculated from a total consumption of 24,748,592.780 MWh distributed across 2,318,107 delivery points.

### Evidence
- SRC_d760112284e3 | dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2023, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2023 Résidentiel: 24,748,592.780 MWh, 2,318,107 points
- SRC_f96336b9f842 | fields nombre_points_de_livraison, consommation_annuelle_en_mwh; metas.default.description | Consommation annuelle de gaz par région et code NAF (depuis 2018)

## 7278acdc-d691-4adc-88fc-7019be3bd9a4

No, the supplied files do not contain the necessary information to assign records to their nearest bus stops. The `north.csv` file contains 11,158 data rows with complete X/Y pairs in the NAD83 MTM zone 8 projection, but the metadata explicitly states that geographic positioning (XY or lat/long) is not available in the borough file. Without tree coordinates, a nearest-stop assignment cannot be computed from these files.

### Evidence
- SRC_1da2ffe130b7 | result.methodologie, field `Coord_X` | Coord_X: (coordonnée spatiale) Coordonnée X NAD 83 MTM8.
- SRC_38ac8a9325e9 | page 2, fields Coord_X and Coord_Y, Projection | Projection : Québec Modified Transverse Mercator (NAD83) – Québec MTM…
- SRC_ed743ed98277 | columns X/Y | complete X/Y pairs 0
- SRC_1da2ffe130b7 | result.methodologie, field `Longitude` | Longitude: (coordonnée spatiale) Longitude WGS84.
- SRC_1da2ffe130b7 | result.methodologie, field `Latitude` | Latitude: (coordonnée spatiale) Latitude WGS84.

## 7320ef84-d64d-4174-aff6-c85f158d5ea0

For a 160.5 m² building, the Domestic_Hot_Water_Usage implies 80.25 litres per day and 29,291.25 litres per year.

### Evidence
- SRC_e962e3fc4df4 | line 2, column Domestic_Hot_Water_Usage | Domestic_Hot_Water_Usage = 0.5
- SRC_89ab1f7a4441 | sheet ReadMe, cells A13 and D13 | unit liter/m²/day

## 73266d38-1194-4260-9a05-5cd77e0cde03

There are 140 blank diameters and 383 values equal to zero in the current.csv file, totaling 523 records. The negative values are 0.

### Evidence
- SRC_0de361fa3c73 | column DHP, all 336,295 data rows | DHP: 140 blank, 383 zero, 0 negative

## 7357a6a2-b1cc-407e-a4ab-381869d4bd2e

Yes, a trim-aware check identifies 10,143 missing Site_name entries as blank strings, whereas SQL's IS NULL check reports 0 nulls.

### Evidence
- SRC_3670aa7c7878 | Site_name: IS NULL vs trimmed empty | null 0; blank after trim 10143
- SRC_36c9e32d5795 | paragraph 1 | A null-only check differs from a trim-aware missing-text check.

## 73c301d2-20f9-4828-9f3a-56aafd6f5a8f

No, there is no valid street-versus-off-street split for Outremont because the INV_TYPE field is blank in all 7,683 data rows in outremont.csv.

### Evidence
- SRC_18ad7d6486a3 | column INV_TYPE, all 7,683 data rows | INV_TYPE blank in every row
- SRC_38ac8a9325e9 | page 2, Dictionnaire des données, field Invent / INV_TYPE | Invent / INV_TYPE: Type d’arbre inventorié : H pour Hors rue R pour a…

## 748e2730-e33b-400b-8134-546047cdf1b8

For Wajir in scenario 7, 75.79% of the population is outside the one-hour zone, with a range of 72.77% to 78.53% based on the paper's sensitivity analysis.

### Evidence
- SRC_4a8d9f329087 | page 14, Table 3, Scenario 7 column, rows Wajir | Wajir 24.21 [21.47–27.23]
- SRC_4a8d9f329087 | page 10, section 'Modelling travel time' | speeds varied ±20% to define upper and lower uncertainty bounds

## 74b88ae4-e699-4ec5-8365-c2f57953b96b

Yes, the pair INV_TYPE and EMP_NO identifies one row in this consolidated snapshot because every unique combination of INV_TYPE and EMP_NO occurs exactly once, resulting in 336,295 distinct combinations out of 336,295 total data rows.

### Evidence
- SRC_0de361fa3c73 | columns INV_TYPE, EMP_NO, all 336,295 data rows | 336,295 rows, 336,295 distinct INV_TYPE/EMP_NO

## 7502cb43-2364-4b9b-93e7-a0709d9acf8a

The published 2025 cumulative entry stands at 114,201 trees, which is 14,201 trees above the 100,000 net additional trees benchmark (114.2%).

### Evidence
- SRC_6eef62cb8980 | annee=2025, solde_net_cumule | 2025 cumulative net = 114201
- SRC_6eef62cb8980 | annee=2025, plantes_annuel and abattus_annuel and solde_net_annuel and solde_net_cumule | 2025: planted 44635, removed -109, net 44526, cumulative 114201
- SRC_82ce8e61c4e0 | dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of…
- SRC_1a80f3e7097f | paragraph 1 (flows, stock, negative removals, June 2025 update) | annual counts are flows; cumulative net is a stock; CSV stores remova…

## 75a152e3-5bb3-4cb1-af98-e702161c6cfb

The energy for MT_162 on 18 June 2012 was 7,531.02 kWh, and the energy for 18 June 2013 was 6,812.83 kWh, resulting in a decrease of 718.19 kWh or -9.54% from the 2012 value.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-06-18 00:00:00 to 2012-06-18 23:45:00 (lines 51265-51360) | MT_162 2012-06-18: 96 rows, sum 30,124.07 kW-values, energy 7,531.02…
- SRC_c895480d4a54 | column MT_162, rows timestamp 2013-06-18 00:00:00 to 2013-06-18 23:45:00 (lines 86305-86400) | MT_162 2013-06-18: 96 rows, sum 27,251.33 kW-values, energy 6,812.83…
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## 76114296-9a50-4c3f-b5b6-508671a9a4d3

The parking object is approximately 539.3 metres from the office centre in a straight line, but it cannot be quoted as the walking distance because the projection does not hold a routed path between them, meaning real walking routes are normally longer.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/14189463, properties_json center_x, center_y | centre E 25498657.802, N 6674578.071
- SRC_022c9f4ad7d0 | table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json center_x, center_y | Lautatarhankatu 10 centre E 25498468.916, N 6675083.217

## 76163b71-e58f-4f82-9914-9d10989d2637

The average FBE claims indicator for 2017/2018 is 13.46% (103,378 claims divided by 768,064 customer accounts). This is not a proven coverage rate among eligible households because the numerator includes all customer accounts regardless of eligibility, while the denominator excludes indigent households who are the target of the program; furthermore, the source files do not contain a specific count of eligible households to validate the coverage rate.

### Evidence
- SRC_023c01f251ef | sheet Sheet1, cell B11 | FBE 17/18 = 103,378
- SRC_2c00a653a45a | sheet Sheet1, cell K41 | 2017/2018 customers = 768,064
- SRC_e7bcea2ef31f | resources[4].description (Annual Free Basic Electricity Claims (2008/2009 - 2017/2018)) | catalogue resource 'Annual Free Basic Electricity Claims (2008/2009 -…
- SRC_fc4cf6b1c950 | page 1, entry 'Number of customers' | definition of 'Number of customers'

## 76b2cf40-48e9-43a5-96e8-b289e6e33f61

No, you cannot label the dashboard "all buildings in Lille" because the collection record explicitly states that city_complete is False and random_sample is False. The actual support is limited to the first 100 buildings returned by the API for Lille (INSEE 59350), acquired on 2026-11-04, and the acquisition was deliberately stopped before completing the city.

### Evidence
- SRC_4d411f4ccabb | selection_method | Consecutive native API cursor prefix:20pages of5objects; acquisition…
- SRC_4d411f4ccabb | city_complete, random_sample, continuation_available | city_complete=False, random_sample=False

## 76e8dde8-8a64-45b2-aa67-27a887be01d0

The dashboard should show 81.00% relative humidity.

### Evidence
- SRC_486d9b9703eb | section Dataset characteristics, field hum | hum: Normalized humidity. The values are divided to 100 (max)
- SRC_2b60cf6d4341 | data.variables[name=hum].description | hum: Normalized humidity. The values are divided to 100 (max)
- SRC_9653e8986c3b | instant=1 (first row), hum | hum = 0.81
- SRC_2b60cf6d4341 | data.variables[name=hum].units | units = null

## 770b31bf-26e9-4f8b-8b77-bf5b3b5044a0

The visit of every building with more than one address link results in 17 visits and a total budget of €3,680.00.

### Evidence
- SRC_c49f7085fa41 | all objects, addresses[] | 17 buildings with address links > 1, 41 address links

## 77a19e2e-ec71-477e-bee0-8e2794b762e4

No, Christmas Day 2012 (2012-12-25) was not a working day because it is flagged as a holiday (holiday = 1), even though it falls on a Tuesday (weekday = 2) according to the dataset's internal logic.

### Evidence
- SRC_7824dbf4af25 | dteday=2012-12-25, columns holiday, weekday, workingday | holiday=1, weekday=2, workingday=0
- SRC_486d9b9703eb | section Dataset characteristics, field workingday | workingday: if day is neither weekend nor holiday is 1, otherwise is…
- SRC_486d9b9703eb | section Dataset characteristics, field holiday | holiday: weather day is holiday or not (extracted from http://dchr.dc…

## 78088205-9547-4e76-acae-a70afc6e0b5a

No, the record's inclusion does not establish council ownership or current public access because the dataset is a partial representation of the actual tree count from 2019, and the specific record explicitly states the tree is in the "Back Garden of neighbouring hse" with no ownership or access field.

### Evidence
- SRC_2c9766a7c172 | result.notes | A dataset containing trees in the DLR area in 2019. This dataset is o…
- SRC_36c9e32d5795 | paragraph 4 | Report the recorded numerical statistic without inventing unit conver…

## 78c765f9-ce5a-4215-9be0-178278627d02

No, you cannot assume all 24 pairs are present; only 16 distinct (X7, X8) pairs actually occur. Distribution code 0 occurs in 48 rows, which is always paired with X7 = 0, and conversely, X7 = 0 occurs only with X8 = 0.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns G:H | 16 distinct (X7,X8) pairs
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 79b9a1c9-14ff-460c-bfb8-e3b4666b3f32

Put January 2022 next to the household interviews; the NDVI image from 2020/08/13 (Landsat 8) should be used instead of the 2023 publication date.

### Evidence
- SRC_f2859e17ab7b | page 5, section 'Generation of Normalized Difference Vegetation Index (NDVI) maps' | NDVI images 2000/02/12, 2015/01/01, 2020/08/13
- SRC_f2859e17ab7b | page 4, section 'Study population, sampling and data collection' | household data collected January 2022
- SRC_f2859e17ab7b | page 1, citation box | Published June 23, 2023

## 79c5834d-c34e-49e9-a797-2cf411182019

No, the horizontal footprints of room 3-1 and room 3-3 do not touch, with a shortest planar separation of 0.12 metres. This geometric distance does not establish a usable walking route because the model's space geometry indicates no doors or openings exist between the rooms, and the export boundaries are set to 'Off', meaning the wall thickness is the only separation.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'
- SRC_9d189c949620 | IfcPropertySet #18864 AR_Ruum of IfcSpace #18843 '3-3', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-3: area label '5,8', flat '3'
- SRC_9d189c949620 | IfcSpace #10599 Name='3-1' (GlobalId 2ca_7fVdg1tnEoP7lRg$Lz), Body representation (IfcFacetedBrep), world coordinates | footprint 25.25 m², Z 14.30-17.30 m
- SRC_9d189c949620 | IfcSpace #18843 Name='3-3' (GlobalId 0DZrYnGRYctwGbrsm$W9WM), Body representation (IfcFacetedBrep), world coordinates | footprint 5.83 m², Z 14.30-17.30 m

## 7b96f9b6-3662-4fad-8181-8023c7ba8517

No, the tall-height screen should not treat those 18 Poor DCC records with no height band as measured zero-height trees because records with unknown height values do not satisfy known height-band criteria and are not considered measured zero heights.

### Evidence
- SRC_a9426f7d7b10 | Condition = "Poor (Low Vitality/Extensive Defects)" AND Height is null | 18 records
- SRC_a9426f7d7b10 | Height is null | 1029 of 15962 records have no Height value
- SRC_36c9e32d5795 | paragraph 2 | A record with unknown height does not satisfy a known height-band cri…

## 7c4fff15-32d3-44a6-aa13-6659f186e5b4

No, you cannot say women had a 6.92 times higher probability; the adjusted odds ratio of 6.92 indicates women had 6.92 times higher odds of using green spaces compared to men. The estimate adjusted for population density of district, income level of district, and neighbourhood greenness.

### Evidence
- SRC_f2859e17ab7b | page 12, Table 6, row Gender: Female | Female: crude OR 5.91, adjusted OR 6.92
- SRC_f2859e17ab7b | page 9, section 'Results' | text reports the odds ratio

## 7d20894b-e4bc-45eb-8b95-4b6bb4d262f4

Row 28 has the smallest Y1 value of 6.01, which is the smallest Y1 among all rows where Y2 ≤ 11.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26, 28, columns A:J | Y2 <= 11: 2 rows
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 7d5799b2-65da-41ce-87fc-b23eebe85767

The calculation yields 2,888.41 kWh of energy removed, based on a cap of 1,250.00 kW applied to the highest simultaneous total of 1,605.64 kW on 2012-01-16 18:45:00.

### Evidence
- SRC_c895480d4a54 | columns MT_125, MT_162, MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | combined MT_125+MT_162+MT_200 on 2012-01-16: peak 1,605.64 kW at 18:45
- SRC_c895480d4a54 | column MT_125, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_125 2012-01-16: 96 rows, sum 3,416.54 kW-values, energy 854.14 kWh
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10…
- SRC_c895480d4a54 | column MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_200 2012-01-16: 96 rows, sum 74,732.38 kW-values, energy 18,683.09…

## 7dd4a2f7-5084-4ff9-afb1-2e9d9c00ca98

No, subtracting the two counts is not a valid estimate of trees removed because the history file contains 375,064 distinct identifier pairs while the current file has 336,295 rows, a difference of 38,769 that includes missing boroughs (LaSalle, Saint-Laurent) and current-only boroughs (Lachine), making the count net two different groups rather than a direct count of removals.

### Evidence
- SRC_6df6aac073d6 | columns RAD_TYPE and RAD_EMP_NO | 375,064 distinct pairs in 811,555 rows
- SRC_0de361fa3c73 | columns INV_TYPE and EMP_NO | 336,295 rows
- SRC_1da2ffe130b7 | result.resources[1].description | history covers 14 boroughs
- SRC_1da2ffe130b7 | result.methodologie, field `EMP_NO` | EMP_NO: (numérique) Numérotation correspondant à l'identification uni…

## 7ebfcde9-f954-44b1-bcc0-6890102a40c3

The crown of tree 00008100_0014f10e has a diameter of 7.0 meters, resulting in a disc area of 38.48 square metres.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0014f10e, kronedurch and gml:pos | 00008100_0014f10e: kronedurch 7.0 m, point
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)

## 7ed885b2-f4f4-43b6-a461-9d6b6dfa71d7

The lowest daily count was 22 rentals on 2012-10-29, with 2 casual and 20 registered rentals. Only 1 hourly row exists for that day (label 0), so the missing 22 rows cannot be read as proof of service closure.

### Evidence
- SRC_7824dbf4af25 | dteday=2012-10-29, columns casual, registered, cnt | cnt 22, casual 2, registered 20
- SRC_9653e8986c3b | dteday=2012-10-29, hr column | 1 hourly rows
- SRC_486d9b9703eb | section Associated tasks, Event and Anomaly Detection | mentions 2012-10-30 (event search example)

## 7fe12ae7-c3af-47b2-ba34-1cb522e66608

No, sales and purchases did not move in the same direction. Energy sold decreased by 1.99% while energy purchased increased by 1.32%, resulting in a reported loss share that increased by 3.01 percentage points.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells D38, D39 and E39 | energy sold 2014/2015 10,186,830,978.35, 2015/2016 9,984,286,923.12
- SRC_2c00a653a45a | sheet Sheet1, cells F38, F39 and G39 | energy purchased 2014/2015 11,036,257,466.64, 2015/2016 11,182,249,95…
- SRC_2c00a653a45a | sheet Sheet1, cells H38 and H39 | percent loss 2014/2015 7.70%, 2015/2016 10.71%

## 8037ac50-eaff-491a-836e-afcfa37e7507

There are 19 buildings with no address at all and 17 buildings with an address but missing a ban_id, for a total of 36 buildings in separate cleanup queues.

### Evidence
- SRC_c49f7085fa41 | all objects, addresses[].ban_id = null | 17 addressed buildings missing a ban_id
- SRC_c49f7085fa41 | all objects, addresses = [] | 19 buildings with an empty addresses list

## 812a8e8e-ff16-44fe-a8a8-072933dac94e

No, we should not record its roof height as zero or drop the roof from the model; instead, we should keep the LoD 2.2 roof and use the roof height fields (b3_h_dak_70p = 9.51 m, b3_h_dak_max = 9.79 m NAP).

### Evidence
- SRC_a3f4365c0e45 | features[0] (Building NL.IMBAG.Pand.0503100000004561), attributes b3_h_nok, b3_n_nok, b3_dak_type, b3_h_dak_50p, b3_h_dak_70p, b3_h_dak_max, b3_h_dak_min, b3_h_maaiveld, b3_opp_dak_plat, b3_opp_dak_schuin | b3_h_nok = null, b3_n_nok = 0, b3_dak_type = slanted
- SRC_a3f4365c0e45 | features[0] (Building NL.IMBAG.Pand.0503100000004561), child BuildingPart LoD 2.2 Solid, RoofSurface faces | 2 roof faces, 99.0 m² roof area

## 81ab7dfe-339e-41de-b284-13003750fb76

Yes, energy use has increased since the 2023 file. Using all listed rows, the annualised proxy grew by 22.57% (from 37,573,009.07 kWh/yr in 2023 to 46,053,632.59 kWh/yr in 2025). However, when comparing only the common cohort of 22 buildings present in both files, the change was a decrease of 5.11% (from 37,573,009.07 kWh/yr in 2023 to 35,653,481.57 kWh/yr in 2025). The difference arises because the 2025 data includes 10,400,151.03 kWh/yr of energy from buildings not present in the 2023 file.

### Evidence
- SRC_132890ec7ad3 | Total m² x heating/electricity columns (all listed rows, 22 rows) | 2023 all listed rows: heating-plus-electricity proxy 37,573,009.07 kW…
- SRC_132890ec7ad3 | Total m² x heating/electricity columns (common cohort, 22 rows) | 2023 common cohort: heating-plus-electricity proxy 37,573,009.07 kWh/…
- SRC_cbb06cd08102 | Total m² x heating/electricity columns (common cohort, 22 rows) | 2025 common cohort: heating-plus-electricity proxy 35,653,481.57 kWh/…
- SRC_cbb06cd08102 | Total m² x heating/electricity columns (all listed rows, 42 rows) | 2025 all listed rows: heating-plus-electricity proxy 46,053,632.59 kW…
- SRC_965feae5515b | paragraph 1 | Building names are exact unique strings within each supplied certific…

## 823836bf-9f47-41d5-8f07-5331ee0e3a6c

No, they cannot be placed reliably on a map from this supplied export alone. The exported records show that while the maximum Act_height is 89, the Location and Site_name fields are blank, and Tree_locn holds only a fragment such as "between 5/7," making the data insufficient for reliable geographic mapping.

### Evidence
- SRC_3670aa7c7878 | Act_height = 89 (max) | Tree_code 194608, 205204
- SRC_446335db0716 | paragraph 4 | The selected exports contain tabular records;no coordinates have been…

## 828abd00-8f62-4644-9e4c-eae906cee74c

For MT_162, the energy represented by the rows labelled 16 January 2012 is 9,392.10 kWh.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10…
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## 82d74f9a-8a44-44ee-8e9f-c20bd3adec1d

No, you cannot route a present-day pedestrian shortcut through the open space around Pioneer Livery simply because the plan leaves it uncoloured; the uncoloured ground on the historical fire-insurance map indicates no building existed there in July 1886 and says nothing about current public right of way, ownership, or legal access.

### Evidence
- SRC_6bc0da1d4d44 | sentences 1, 4, 6 | historical map; not current condition or access
- SRC_78ae4e9d8616 | sheet 1, INDEX, entry 'Pioneer Livery' | Pioneer Livery: sheet 2
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid

## 839480ab-e2cb-40e9-bd84-6cd484eebee9

No, the 145 respondents who selected "not suitable for children to play" do not all fit in a hypothetical 150-person pilot because the count is 145, leaving only 5 places to spare, yet the pilot would still need to accommodate other non-users. The non-users represent 26.70% of the total sample (n=543) and account for 27.1% of the "Other reasons" category.

### Evidence
- SRC_f2859e17ab7b | page 9, Table 3, block 'Reasons for not using green spaces' | Reasons for not using green spaces (n = 543): Having to travel long d…

## 83d428f2-313f-4787-83e2-9b6d1a57e477

No, the arithmetic is not consistent because 29% of the total 307 urban areas equals 89.0, whereas the printed claim states that 79 areas represented 29% of the total, which contradicts the implied count of approximately 272 areas.

### Evidence
- SRC_4a8d9f329087 | page 1, section 'Abstract' | total 307
- SRC_4a8d9f329087 | page 12, section 'Results' | printed 79 (29%)

## 842e0d30-d1b2-46f9-ac00-73268ad39981

There are 70,908 keys that occur in both the inventory and the register after stripping the leading 'BK_' prefix from inventory IDs and comparing them with register baumnummer values.

### Evidence
- SRC_2af3e1e5670c | properties.baumnummer starting 'BK_' (prefix removed) | 77,229 distinct BK_ keys
- SRC_6d18ee871a91 | properties.baumnummer | 81,142 distinct register baumnummer values

## 8457add5-d359-438e-b95f-4ddbec5bcfcb

For the 2009/2010 period, the published loss percentage is 5.00%, while the calculated value using the formula 100×(purchased−sold)/purchased is 4.97%.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells F33, D33 and H33 | 2009/2010: purchased, sold, published loss 5.00%
- SRC_fc4cf6b1c950 | page 1, entry 'Percent loss (%)' | definition of 'Percent loss (%)'

## 84a433c1-06b2-4a0e-ad6b-ef618e766cfd

Yes, the two coordinate-derived roof planes have a tilt of 40.0° above horizontal, and you can copy the stored roofpitch value of 50.0° because it represents the same physical tilt (90° minus the 40.0° tilt).

### Evidence
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_b9470154-bb15-4253-bdb2-85f01a22d195_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 2: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2

## 851c36d1-e79e-4a51-953c-18d52af14a5e

No, the high-income district row does not clearly show lower odds after adjustment because the adjusted odds ratio is 0.97 with a 95% confidence interval of 0.63 to 1.50, which includes 1 and is therefore not statistically significant.

### Evidence
- SRC_f2859e17ab7b | page 14, Table 8, row Income level of district: High-income | High-income: crude OR 0.27, adjusted OR 0.97

## 85253c5b-7f85-43e1-ad73-49c3dbb06691

The spaces assigned to flat label 1 are 1-2 (5,1 m²), 1-3 (5,8 m²), 1-1 (25,2 m²), and 105 (78,4 m²), totaling 114.50 m². A room-name-prefix filter would miss entry 105, which carries the flat label '1' but has a different name.

### Evidence
- SRC_9d189c949620 | AR_Ruum.722_Eluruumi_number = '1' | 4 spaces: 1-2, 1-3, 1-1, 105
- SRC_9d189c949620 | AR_Ruum.722_Eluruumi_number on every IfcSpace | 80 distinct flat labels, 40 '-'

## 8532ae9f-788c-4392-8df5-bfaaaf09d393

The rule yields a capacity of 480.30 kWp and an annual generation of 432,268.38 kWh (or approximately 432.27 MWh) per year.

### Evidence
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m²
- SRC_e0d7a21e2e5b | paragraph 4 | No height, measured roof surface, occupancy or metered energy consump…

## 8720ea1f-8abd-498a-b47b-a82daad8ab58

The 2025 Civic Offices building offers the largest annualised electricity reduction at 823,124.13 kWh/yr, but it is not the highest-intensity building; the Markievicz Leisure Centre has the highest intensity at 484.43 kWh/m²/yr with a reduction of 68,837.50 kWh/yr.

### Evidence
- SRC_cbb06cd08102 | Building=Markievicz Leisure Centre (line 19), Electricity kWh/m²/yr | Markievicz Leisure Centre: electricity 484.43 kWh/m²/yr (highest)
- SRC_cbb06cd08102 | Building=Civic Offices (line 2), Total m² and Electricity kWh/m²/yr | Civic Offices: 40,862 m² x 201.44
- SRC_cbb06cd08102 | Building=Tara Street Fire Station (line 3), Total m² and Electricity kWh/m²/yr | Tara Street Fire Station: 5,571 m² x 290.15
- SRC_cbb06cd08102 | Building=O'Brien Institute (line 6), Total m² and Electricity kWh/m²/yr | O'Brien Institute: 3,666 m² x 263.7
- SRC_965feae5515b | paragraph 2 | For an annualised energy proxy, multiply the listed floor area in m²…

## 884b9cbd-a0aa-4273-800b-620f2895cbd8

Adding Heating_Energy (9548.84 kWh/year) and Water_Systems_Energy (3460.44 kWh/year) results in a sum of 13,009.28 kWh/year, which differs from the reported Total_Heating_Energy (13,009.29 kWh/year) by 0.01 kWh/year.

### Evidence
- SRC_e962e3fc4df4 | line 2, columns Heating_Energy, Water_Systems_Energy, Total_Heating_Energy | Heating_Energy=9548.84, Water_Systems_Energy=3460.44, Total_Heating_E…
- SRC_89ab1f7a4441 | sheet ReadMe, cells A27 and E27 | Total_Heating_Energy: The total annual energy usage for heating incud…

## 8868f281-b628-4dd9-86cb-9d4c90c3d449

No, the metadata indicates that the boundary metadata has a 2023 build date but represents 2020 district boundaries, not 2023 ones. The source notes confirm that the boundaries are from 2020, with a build date of December 12, 2023, and the source data update date of January 19, 2023. The boundaries are in ADM2 units, which the metadata calls 'District municipality', and the supplied subset has 2 features: City of Cape Town, eThekwini.

### Evidence
- SRC_8d80d2687aeb | boundaryYearRepresented, buildDate, sourceDataUpdateDate | year represented 2020; build Dec 12, 2023
- SRC_8d80d2687aeb | boundaryType, boundaryCanonical | ADM2 = District municipality
- SRC_07b71d116ce1 | boundary_source | geoBoundaries gbOpen ZAF ADM2, 2020 boundaries, native source OCHA RO…

## 8902580b-6dfc-4166-a9a0-51590c7e7d57

No, the paper does not establish that residents can afford the journey; it explicitly states that physical access does not guarantee affordability or economic access to urban services, and travel time is computed only to the nearest urban centre which may be bypassed.

### Evidence
- SRC_4a8d9f329087 | page 18, section 'Limitations' | physical access only; not affordability
- SRC_4a8d9f329087 | page 17, section 'Limitations' | nearest centre may be bypassed

## 891eeaf0-e4e6-47ce-9ae4-947adaac1d09

Yes, 99.19% of the 6,373,072 total records in this tile are first returns, with 6,321,269 specific records matching this criterion.

### Evidence
- SRC_43a81f2c544c | point records, return number and number of returns fields | first returns 6,321,269; last returns 6,321,209
- SRC_43a81f2c544c | public header block, number of point records and points by return | 6,373,072 records; 6,321,269 with return number 1

## 89bdc4d2-0e98-4a9e-bc64-aa16d7519be7

DCC exports 518 distinct non-null Species labels (with 152 nulls), while DLR exports 181 distinct non-null Common_nam labels (with 1 blank label excluded). The larger label count of 518 is not sufficient to rank the two areas' biodiversity because the systems use different naming conventions (scientific vs. common), the data are partial representations from different years and areas, and label counts do not account for tree abundance or evenness.

### Evidence
- SRC_a9426f7d7b10 | Species (distinct non-null values) | 518 distinct labels; 152 null
- SRC_3670aa7c7878 | Common_nam (distinct non-null values) | 181 distinct non-null strings
- SRC_2c9766a7c172 | result.notes | partial representation of the actual tree count

## 8ae7968d-cec5-477f-87c0-df83c84cfe2b

No, the spreadsheet does not select the same 36th record; the full-precision sort selects line 459140, while the rounded CSV line sort selects line 351531. The competing CSV lines are line 459140 (Energy_Use_Intensity 13.672237716462025) and line 351531 (Energy_Use_Intensity 13.674370350901556). The difference arises because full-precision sorting treats the exact values as distinct, whereas the rounded-then-line sort creates a tie at 13.67 and defaults to the lower line number.

### Evidence
- SRC_e962e3fc4df4 | line 351531, column Energy_Use_Intensity | Energy_Use_Intensity = 13.674370350901556 (rounds to 13.67)
- SRC_e962e3fc4df4 | line 459140, column Energy_Use_Intensity | Energy_Use_Intensity = 13.672237716462025 (rounds to 13.67)
- SRC_e962e3fc4df4 | filter Wall_Insulation_U-Value <= 0.35, HVAC_Efficiency >= 3.5, Weather_File == Historical, Building_Type == Terraced, Renewable_Energy_Usage == Yes | 20,342 rows meet the shortlist

## 8b1ec48a-4683-4133-a2f2-8bf94bae743f

No, you cannot assume the default horizon calculation accounts for neighboring buildings; the report states that the default horizon is terrain-only and requires manual input of surrounding building data for each case. The report also notes that the default horizon uses a Digital Elevation Model (DEM) database with a spatial resolution of 90 m x 90 m. To include buildings, you must insert manually the corresponding data per each case that you want to evaluate.

### Evidence
- SRC_bcf6d961527d | PDF page 18 (printed p. 16), section 4.3 Horizon shading profiles, sentence 'Currently, PVGIS uses the Digital Elevation Model ...' | ...Digital Elevation Model (DEM) database “SRMT-3 DEM” with a spatial…
- SRC_bcf6d961527d | PDF page 18 (printed p. 16), section 4.3 Horizon shading profiles, sentence 'Based in this data it calculates the ...' | ...take into consideration surrounding buildings, he/she needs to ins…
- SRC_bcf6d961527d | PDF page 18 (printed p. 16), section 4.3 Horizon shading profiles, sentence 'This approach considers the impact of both ...' | ...pact of both terrain and built structures on shading profiles, wit…

## 8be76725-66fe-4a0e-9121-96860e4a156d

No, you cannot place 45,000 distinct crashes in the combined summary as a single count because the source data explicitly states that adding the 15,000 police reports and 30,000 distinct crowdsourced crashes results in 45,000 total records, not unique crashes, and no cross-source de-duplication was performed.

### Evidence
- SRC_78771532494d | excerpt p.8 (original p.9, printed p.6) to excerpt p.9 (original p.10, printed p.7) | 870,000 tweets; 45,000 crash reports; 30,000 unique crashes
- SRC_78771532494d | excerpt p.8 (original p.9, printed p.6) | 15,000 paper police reports from 14 stations

## 8bf7bd6f-9118-4127-ba3c-be4948a914bd

September 2012 had the most recorded rentals with a total of 218,573.

### Evidence
- SRC_7824dbf4af25 | cnt summed over dteday 2012-09-01 to 2012-09-30 | 2012-09 total cnt 218,573

## 8d0b8fd5-3660-413c-92f7-bf422c3d7907

The total adjusted serious casualties plus recorded fatalities is 792.04, calculated by adding the adjusted serious total of 734.04 to the 58 recorded fatalities. No, zero adjusted serious values on fatal rows do not mean there were no fatalities; they mean the fatal casualties were not given an adjustment probability because they are excluded from the adjustment model.

### Evidence
- SRC_65a39d9d2386 | police_force=43 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Thames Valley: recorded serious 677, adjusted 734.04, fatal 58, IBRS…
- SRC_c7df263a4ff2 | paragraph 3 | severity guidance: definition

## 8d75f85c-6583-401a-b04f-20548606683f

No, residential gas use per delivery point in Île-de-France did not change at the same rate as total consumption between 2022 and 2023. The consumption per point decreased by 3.98% (11.12 MWh to 10.68 MWh), while total consumption decreased by 5.54% (11.12 MWh to 10.68 MWh).

### Evidence
- SRC_d760112284e3 | dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2022, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2022 Résidentiel: 26,200,821.770 MWh, 2,356,345 points
- SRC_d760112284e3 | dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2023, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2023 Résidentiel: 24,748,592.780 MWh, 2,318,107 points

## 8d950ba0-a72d-42cf-8802-b14d47ff390e

For bare-earth returns only, there are 419,634 class-2 records with a minimum elevation of 1.81 metres and a maximum elevation of 9.63 metres.

### Evidence
- SRC_43a81f2c544c | point records, classification = 2, Z field | class 2: 419,634 records
- SRC_ba4d4f7707e8 | lidar/lasinfo/lasclass (clascode 2) | class 2 = Bare earth ground

## 8da04745-8126-44dc-9f65-b1ffbe501415

Yes, there are 52 Metropolitan Police collisions on March 30, 2025. No, you cannot simply subtract one hour to convert every recorded time to UTC because the data consists of local clock times only, and a time-zone policy must be established before any conversion is performed.

### Evidence
- SRC_f52a2b9b119f | sheet 2024_code_list, row 72 (collision date) | date format (DD/MM/YYYY)
- SRC_e2c1af58e0f2 | date=30/03/2025, police_force filter | 52 collisions
- SRC_e2c1af58e0f2 | police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_f52a2b9b119f | sheet 2024_code_list, row 80 (collision time) | time format (HH:MM), no zone

## 8dfeceb1-c59c-4825-bebd-c71d072dad8c

The LAZ header declares 24,049,593 point records and does not provide an embedded coordinate reference system; however, the supplied EPSG:27700 download assigns these points to that system.

### Evidence
- SRC_f0fbee606ae6 | LAS header: number of point records; VLR list | 24,049,593 point records declared
- SRC_4d4d5999b8ba | paragraph 1 ('This packet uses the...') | the LAZ header does not embed a CRS; for this exercise its supplied E…

## 90267fa9-7b1f-4c84-b5d3-37986bb3fd53

Yes, the native record for tree 00008100_0022a4bf still identifies its Latin genus, which is Prunus.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0022a4bf, gattung_deutsch absent, gattung and art_bot | 00008100_0022a4bf: gattung_deutsch null, gattung=Prunus
- SRC_19438b79f2d9 | paragraph 3 | Do not silently fill nulls or reinterpret zero measurements as a remo…
- SRC_bcdbe3f3adae | xsd:element name=gattung_deutsch, xsd:documentation | gattung_deutsch = Gattung (Deutsch), nillable

## 917d20c9-3708-4254-b7d0-399679c22ee0

3,402 records survive because the first and last return totals overlap, as a single-return record is counted in both categories, whereas the correct count is the total minus the double-counted single-return records (6,373,072 total records minus 6,321,269 first returns minus 6,321,209 last returns plus the 6,272,808 single-return records already subtracted once).

### Evidence
- SRC_43a81f2c544c | point records, return number and number of returns fields | first returns 6,321,269; last returns 6,321,209
- SRC_43a81f2c544c | public header block, number of point records and points by return | 6,373,072 records; 6,321,269 with return number 1

## 91aa028e-88bf-42ff-ac8c-37b7b44f2b43

There are 811,555 measurements and 375,064 distinct RAD_TYPE/RAD_EMP_NO pairs. No, the first number cannot be called a tree count because EMP_NO identifies a location rather than an individual tree, and there are 4,877 exact duplicate rows.

### Evidence
- SRC_6df6aac073d6 | columns RAD_TYPE, RAD_EMP_NO, all 811,555 data rows | 811,555 rows, 375,064 distinct RAD_TYPE/RAD_EMP_NO
- SRC_38ac8a9325e9 | page 2, Dictionnaire des données, field EMP_NO | EMP_NO: Numérotation correspondant à l’emplacement de l’arbre dans la…

## 91da2fe8-0d17-47f2-b7de-e9abf8e419a7

You should use July 1886, as this is the edition date found in the map title and stamp, whereas the copyright line of 1885 refers to the map's registration year, not the survey month.

### Evidence
- SRC_cd7894632d0a | sheet 2, oval stamp upper right | JULY 1886
- SRC_6bc0da1d4d44 | sentence 1 | map dated July 1886
- SRC_8a48d73d425b | sentence 1 | map dated July 1886
- SRC_78ae4e9d8616 | sheet 1, title block date line under the scale line | edition date

## 9215659b-3154-43a2-9be4-9ad6c0f675b0

The 6,373,072 point records in the USGS King County 2021 survey are not buildings because the source files explicitly state that this inventory is not a current building or tree inventory and contains classification codes rather than object identifiers.

### Evidence
- SRC_43a81f2c544c | public header block, number of point records | 6,373,072 point records
- SRC_736da2a3bcf3 | paragraph 1 | This is not a current building or tree inventory.
- SRC_736da2a3bcf3 | paragraph 'USGS minimum classification definitions' | These are classification codes, not object identifiers.
- SRC_ba4d4f7707e8 | lidar/lasinfo/lasclass (clascode, clasitem) | class list: 1, 2, 7, 9, 17, 18, 20

## 92a82540-a8ca-427f-980b-517453b015f4

838 park records and 394 street records remain, totaling 1232 records, while 1 record (00008100_00150580) is removed due to crossing the boundary.

### Evidence
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)
- SRC_3b4b65dd8e3d | all 395 wfs:member features, gml:pos | 394 of 395 points inside the box
- SRC_3b4b65dd8e3d | wfs:member gml:id=strassenbaeume.00008100_00150580, gml:pos | 00008100_00150580: E 391270.01759996, N 5820500.38479967
- SRC_05a9394d05c7 | all 838 wfs:member features, gml:pos | 838 of 838 points inside the box

## 9310d50e-6908-47a0-91ec-bb2cd3223b6f

Yes, a DLR record with Act_height=0 can be non-Stump. There are 359 total records with Act_height=0, of which 264 are not labelled "Stump" (359 total minus 95 "Stump" records).

### Evidence
- SRC_3670aa7c7878 | Act_height = 0 | 359 records; 264 not Common_nam Stump

## 932968c4-46a9-496e-bce8-7f3bf19ccabe

The candidate fails to meet the requirement for covered parking because the record explicitly states "covered=no". The candidate meets the requirement for free parking because the record shows "fee=no". The candidate fails the capacity requirement because the recorded capacity is 20, which is greater than the 12 people needing parking.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/14189463, properties_json (osm_* and other_tags) | tags amenity=bicycle_parking, bicycle_parking=stands, capacity=20, co…
- SRC_37c01579003b | paragraph 3 | Missing properties are not zero or negative observations.

## 93b6b84e-860b-4431-9f28-7d22767d6cde

The reported percentage of 9.5% applies only to the subset of household heads who mentioned green space availability (31%), not the total household sample of 600. The actual percentage among all 600 respondents using green spaces is 2.98% (57 out of 1914 total household heads), which is significantly lower than the 9.5% figure because the 9.5% figure represents the proportion of the 31% who mentioned availability, not the proportion of the entire sample.

### Evidence
- SRC_f2859e17ab7b | page 8, Table 3, block 'Use of green spaces in community/neighbourhood' | Use of green spaces in community/neighbourhood (n = 600): Yes 57, No…
- SRC_f2859e17ab7b | page 6, section 'Results' | text describing 9.5%

## 9485d254-000a-4ec5-8325-e8f7e217cadc

No, not all of the zero rows for MT_162 on 25 March 2012 are confined to time labels from 01:00 up to but not including 02:00. There are 8 total zero rows (01:00, 01:15, 01:30, 01:45, 02:00, 02:15, 02:30, 02:45), with 4 falling outside the specified window (02:00, 02:15, 02:30, 02:45).

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-03-25 00:00:00 to 2012-03-25 23:45:00 (lines 43105-43200) | MT_162 2012-03-25: 96 rows, sum 15,776.25 kW-values, energy 3,944.06…
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…
- SRC_320634154ffe | data.additional_info.summary, line 4, sentence 3 | Every year in March time change day (which has only 23 hours) the val…

## 94e61108-ddd9-4456-9755-0c573da75e97

The total is 865 records, split between 451 records with the literal spelling "Fairview Park" and 414 records with the spelling "FAIRVIEW PARK".

### Evidence
- SRC_a9426f7d7b10 | Street, case-insensitive trimmed match = FAIRVIEW PARK | 865 records ("Fairview Park" 451; "FAIRVIEW PARK" 414)
- SRC_36c9e32d5795 | paragraph 1 | Ignore English letter case when a question asks for street normalisat…

## 94fee40c-16b7-419f-afdc-e8f1713ce410

No, a complete reported-area total cannot be produced without repairing source values; the valid-entry subtotal is 840.40 m² for 59 spaces, but the invalid label '18-5' on space 23-2 prevents a complete total.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #166579 AR_Ruum of IfcSpace #166558 '23-2', property 120_Pindala | 23-2 label '18-5'
- SRC_9d189c949620 | IfcBuildingStorey #109228 '2.korrus' aggregated IfcSpace, AR_Ruum.120_Pindala | 60 spaces, 59 valid labels, sum 840.40 m²

## 953f38f1-f263-4aec-a6e7-38cc9885f292

Based on the provided FACTS, the two named streets are bushy park and fairview park, which cover a total of 50 Poor-and-tall screening records within the 550-credit limit at a total cost of 550 credits.

### Evidence
- SRC_a9426f7d7b10 | Poor-and-tall records, Street normalised in (BUSHY PARK, FAIRVIEW PARK) | 33 + 17 = 50 records
- SRC_a9426f7d7b10 | Condition = "Poor (Low Vitality/Extensive Defects)" AND Height in 15 to 20m, 20 to 25m, Over 25m AND Species != "Suitable Planting Location" | 173 records meet the Poor-and-tall screen
- SRC_5f982faa8874 | columns street, hypothetical_cost_credits (all rows) | bushy park 440; griffith avenue 280; herbert park 250; fairview park…

## 95a0bbc8-35d7-48f3-91d7-66bf3044bd78

No, there is no separate 2024 gas mean for homes between 201 and 250 m²; the available data only provides a mean of 23,590 kWh for dwellings over 200 m², and the specific count and mean for the 201-250 m² band are [no data].

### Evidence
- SRC_7b50b79b250d | sheet Table_1, cells F27, Q27, AB27, G27, R27, AC27 | 2024 Over 200 count 487,937, mean 23,589.8, median 22,449.1; 201 - 25…
- SRC_7b50b79b250d | sheet Notes, cell B4 | Note 1: Properties with a floor area over 200 square metres were spli…

## 95e3380b-89e4-4558-ba91-095524bb6688

The dates '03/04/2025' and '04/03/2025' refer to Thursday 3 April 2025 and Tuesday 4 March 2025, respectively, with 64 and 65 Metropolitan Police collisions recorded on each date.

### Evidence
- SRC_f52a2b9b119f | sheet 2024_code_list, row 72 (collision date) | date format (DD/MM/YYYY)
- SRC_e2c1af58e0f2 | date=03/04/2025, police_force filter | 64 collisions
- SRC_e2c1af58e0f2 | date=04/03/2025, police_force filter | 65 collisions
- SRC_e2c1af58e0f2 | police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police

## 9609bdcb-3de5-43bc-ba0f-a52dd0d695e5

No, excluding all lift links alone cannot establish that the real station is closed because the step-free model (modes 1, 6, 7) still provides a route of 330 seconds via walkways and elevators, whereas the model without stairs (modes 1, 5, 6, 7) has no route in the supplied data.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN1_26168_walkway_1, vic:rail:FGS_LII_26168_walkway_1, vic:rail:FGS_LII_vic:rail:FGS_DP1_elevator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_elevator_1 | vic:rail:FGS_EN1 -> 10920 legs total 330 s
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN1_vic:rail:FGS_DP1_escalator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN1 -> 10920 legs total 90 s
- SRC_4777e72e4288 | rows with from_stop_id or to_stop_id=vic:rail:FGS_EN1 | 2 links touch vic:rail:FGS_EN1
- SRC_acc30d17ad8d | Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native…

## 968e0e92-15e1-461d-a408-121e6adfb525

Yes, the measurement of 1.6 inches on the original printed map translates to 80.0 feet and 24.384 metres. No, a measurement of 1.6 inches on a resized screen image would not give the same guarantee because the scale of a resized image depends on the zoom level and display, unlike the original printed map.

### Evidence
- SRC_6bc0da1d4d44 | sentences 8, 9, 15 | scale exercise assumes original printed map
- SRC_78ae4e9d8616 | sheet 1, title block, scale line under the company name | scale 50 ft to an inch
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid

## 96b19d08-10d6-405c-8ff5-de30bf6d6aff

The map indicates that the Huachuca Water Co. provides water from a reservoir 26 miles away and 1800 feet above Allen Street, delivering it via 7-inch pipes to town limits with 35 hydrants. The City Water Works pipes belong to a separate domestic supply system, not the same fire-service provision.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid

## 97eb78f5-c53a-46de-bea9-15f7ebcc5de1

No, you cannot add the areas simply because the sum exceeds the correct union. The naive sum is 23,406.88 m², the correct union is 20,871.13 m², and the double counting amount is 2,535.75 m².

### Evidence
- SRC_6341327af7f5 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | raw DSM-DTM values in the union selection
- SRC_d6fbb6c886a0 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study
- SRC_157f7bbe36d1 | feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700
- SRC_157f7bbe36d1 | feature id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c (properties.name=Inspection corridor) | Inspection corridor polygon geometry, EPSG:27700
- SRC_4d4d5999b8ba | paragraph 3 ('For raster analysis, read...') | for combined areas union the selection before counting pixels.

## 983581ce-6200-466e-8b75-f9f80e440eec

The closest entrance is the "Spencer St" entrance at stop vic:rail:SSS_sEN4, which is located 119.62 metres from platform 9 in a straight line.

### Evidence
- SRC_9d999a4195e2 | stop_id=vic:rail:SSS_sEN4 and stop_id=22188, stop_lat/stop_lon | vic:rail:SSS_sEN4 Spencer St is 119.62 m from 22188
- SRC_acc30d17ad8d | Study assumptions, sentence 5 | Use WGS84 geodesic point distances for radius/nearest queries.

## 98596035-9ecf-481c-abc4-b404ca895601

No, it is not possible to calculate the tree-covered area per resident from the provided files alone because the supplied sources contain no population or resident counts, and the available data only includes tree cover cell counts and total mapped area without resident information.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## 997501b5-df7f-4ded-811c-25db89dd17f0

Yes, Pioneer Livery and the Occidental Hotel are in the same block. The Occidental Hotel is in block 38, bounded by Allen Street on the north and Tough-nut Street on the south, while Pioneer Livery is located in the same block cell bounded by Allen Street on the north and Tough-nut Street on the south.

### Evidence
- SRC_cd7894632d0a | sheet 2, block number '38' at pixels (2784, 5371, 2864, 5456) | block 38
- SRC_cd7894632d0a | sheet 2, label 'Occidental Hotel' at pixels x1233-1766, y5063-5167 | Occidental Hotel location

## 99786b9c-586f-4219-b7c1-658988f021e9

No, we cannot promise a wheelchair-accessible bus for that airport journey. Neither archive contains a "wheelchair_accessible" column in trips.txt nor a "wheelchair_boarding" column in stops.txt, so the availability of such buses is unknown from these files. The source files are historical snapshots, not real-time predictions.

### Evidence
- SRC_fba9b1d4b960 | paragraph 'Seremban' | historical scheduled snapshots, not real-time
- SRC_625739440a7f | trips.txt and stops.txt header rows | trips: route_id, service_id, trip_id, shape_id, direction_id
- SRC_e4d02c4824ef | trips.txt and stops.txt header rows | trips: route_id, service_id, trip_id, shape_id, direction_id

## 99ca2ec3-9369-4cc9-9fd7-24b5dcb0263e

There are 518 distinct non-null Species labels in DCC, with 152 rows containing no label. No, the distinct-label count does not necessarily represent biological species because 29 of those labels are genus-only, unknown, or non-tree entries such as Prunus sp. or Ulmus sp.

### Evidence
- SRC_a9426f7d7b10 | Species (distinct non-null values) | 518 distinct labels; 152 null

## 9a1a2f89-cc16-4d4b-9c7b-57bc40c3389b

No, there are not enough pixels in the Inspection corridor with a raw-difference value of >= 6 m to definitively conclude the route is obstructed. The specific area is 3,752.5 m² (or 3,752.50 m²), which represents only 29.02% of the total support area. Additionally, the DSM is the top surface, so this threshold cannot show whether there is clearance beneath or if the obstacle lies in a carriageway.

### Evidence
- SRC_157f7bbe36d1 | feature id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c (properties.name=Inspection corridor) | Inspection corridor polygon geometry, EPSG:27700
- SRC_6341327af7f5 | band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | Inspection corridor: 60,040 of 206,874 selected pixels >= 6 m
- SRC_d6fbb6c886a0 | band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | terrain values subtracted for Inspection corridor

## 9a2e8722-f2f3-477d-ac3d-ad207032b261

No; Space 3-1 has a standard category of 'Residential and Recreation' and a custom 115_Kategooria field value of 'elutuba/köök'. These should not be merged as identical values because they represent distinct data elements (a broad category versus a specific room-type label). The standard category is 'Residential and Recreation' while the custom field is 'elutuba/köök'. The difference between these values is that the standard category is a broad classification, whereas the custom field specifies the exact room type.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'
- SRC_9d189c949620 | IfcPropertySet #10604 Pset_SpaceCommon and #10620 AR_Ruum of IfcSpace #10599 | Category 'Residential and Recreation'; 115_Kategooria 'elutuba/köök'
- SRC_2b362a842800 | sheet AR_Ruum, row 11 (C11, D11, L11) | 115_Kategooria -> Pset_SpaceCommon.Category

## 9a369e5e-aaa3-422c-85a5-5b45d3012909

We have a total roof surface of 148.7 m². This is calculated from two distinct roof surfaces (RoofSurface 1 and RoofSurface 2) with coordinates in EPSG:3879, excluding interior holes, and their combined 3D area is 148.7158 m², rounded to 148.7 m².

### Evidence
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_b9470154-bb15-4253-bdb2-85f01a22d195_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 2: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2
- SRC_37c01579003b | paragraph 4 | A ring pos_list contains whitespace-separated x y z coordinates with…

## 9b9f36d6-51bc-4a56-bc64-d3510a82df7f

The historical revisions CSV contains 824 change rows and 127 distinct accident_index values, of which 608 distinct collision IDs can be reconstructed by rebuilding IDs from accident_year and accident_ref_no. Neither of these numbers should be added to the 2025 collision total because the rows are corrections to previously published records, not newly reported collisions.

### Evidence
- SRC_19af4c6b9290 | all data rows (accident_index, accident_year, effective_date_of_change) | 824 change rows, 127 distinct accident_index
- SRC_19af4c6b9290 | accident_index, accident_year, accident_ref_no | 667 rows with ID like 2.0175E+12; 608 rebuilt distinct IDs
- SRC_4c615a5c9e17 | Changes and revisions section | revisions apply to previous years' data

## 9c31aaef-bf3c-46e3-b77f-b9fd8b88ff36

The period with the highest energy sold is 2007/2008, with a value of 11,163.19 GWh.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells D31 and A31 | energy sold 2007/2008 = 11,163,191,491.69 kWh

## 9c6c053b-075a-4f49-ae45-eda77edb0423

X4 as a percentage of X2 is 21.43%, and X3 + X4 is 404.25, which is 110.25 units below X2.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, cells A2:J2 | row 2 values
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## 9d24effd-5648-43b0-8ac9-cf3e70b2b0af

No, DLR entries with Age code 0 cannot be counted as the same age group as DCC's "Newly Planted (Within 5 years)" label because DCC's label is an explicit text description while DLR's Age code 0 is an integer with no documented meaning in the provided metadata. The DLR records with Age code 0 total 451, while DCC's explicit Newly Planted label shows 617 records. The document explicitly states that Age 0 cannot be equated with newly planted due to undocumented class-code meanings.

### Evidence
- SRC_3670aa7c7878 | Age = 0 | 451 records
- SRC_a9426f7d7b10 | Age = "Newly Planted (Within 5 years)" | 617 records
- SRC_2c9766a7c172 | result.notes | A dataset containing trees in the DLR area in 2019. This dataset is o…
- SRC_36c9e32d5795 | paragraph 4 | Report the recorded numerical statistic without inventing unit conver…

## 9d7d21f4-f480-4335-a3ec-4b48d26e390e

For Boxing Day (Saturday 26 December 2026), there are 1,992 active trip IDs after exceptions, and 3,984 trip IDs if ordinary weekday flags were used while ignoring exceptions.

### Evidence
- SRC_26d049dc8687 | service_id in ['UI'] | 1,992 trips active on 20261226
- SRC_acc30d17ad8d | Reading conventions, sentence 1 | Apply weekday/service windows, then calendar-date additions/removals.

## 9e697cb0-cace-4829-b87d-542a67a77dcf

In 2024, 25,966 trees were planted and 184 trees were removed, resulting in a net addition of 25,782 trees.

### Evidence
- SRC_6eef62cb8980 | annee=2024, plantes_annuel and abattus_annuel and solde_net_annuel and solde_net_cumule | 2024: planted 25966, removed -184, net 25782, cumulative 69675
- SRC_82ce8e61c4e0 | dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of…
- SRC_1a80f3e7097f | paragraph 1 (flows, stock, negative removals, June 2025 update) | annual counts are flows; cumulative net is a stock; CSV stores remova…

## 9ee9edec-5d11-4273-be24-1beda194895a

No, the difference between the electricity sample (23,484,625 dwellings) and the gas sample (18,942,019 dwellings) is not the number of homes without gas because both samples are filtered by consumption ranges (100–50,000 kWh for gas and 100–25,000 kWh for electricity), and households with missing or imputed data are excluded.

### Evidence
- SRC_7b50b79b250d | sheet Cover sheet, cell A21 | For gas, only properties with an annual gas consumption in the range…
- SRC_7b50b79b250d | sheet Table_5, cell L27 | 2024 gas sample, all dwellings: 18,942,019
- SRC_7b50b79b250d | sheet Table_6, cell L27 | 2024 electricity sample, all dwellings: 23,484,625

## a1058c3d-3747-4ccb-b196-c8de3f3419b1

No, it is not fair to say the city gained that much actual tree cover because the difference between the 2020 (249.6 km²) and 2021 (320.0 km²) map totals is due to different classification algorithms rather than real land-cover change.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2021 V2.0.0 edition, valid cells inside the boundary
- SRC_c0bd49744fb1 | section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, s…

## a106b266-075d-4e01-a9f0-9565d5c81f99

Measuring from above yields a combined sloping surface area of 148.7 m², which understates the true area by 23.3% (or 34.7 m² less than the actual 3D value of 148.7 m²).

### Evidence
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_b9470154-bb15-4253-bdb2-85f01a22d195_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 2: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2
- SRC_37c01579003b | paragraph 4 | A ring pos_list contains whitespace-separated x y z coordinates with…

## a19321b2-0f6a-427a-99cd-83f2b4da5554

One legend calls season 1 spring while another calls it winter because the Readme.txt file uses a springer label for season 1, whereas the publisher_metadata.json file explicitly defines season 1 as winter. The documents agree that season 1 covers months 1, 2, 3, and 12, which corresponds to the astronomical winter period in the data.

### Evidence
- SRC_486d9b9703eb | section Dataset characteristics, field season | season: season (1:springer, 2:summer, 3:fall, 4:winter)
- SRC_2b60cf6d4341 | data.variables[name=season].description | season: 1:winter, 2:spring, 3:summer, 4:fall
- SRC_7824dbf4af25 | season and dteday columns | season code changes on 2011-03-21, 2011-06-21, 2011-09-23, 2011-12-21

## a2173b58-9992-4aeb-ac54-c0550ac0a2fe

WD-6294 has the largest planar area at 139.83 m², compared to SE-5521's 41.64 m² and WO-5718's 73.93 m².

### Evidence
- SRC_abecc73b3d4f | feature baumkataster_kronendurchmesser.1 (baumnummer=SE-5521) | planar area 41.64 m² in EPSG:2056
- SRC_abecc73b3d4f | feature baumkataster_kronendurchmesser.2 (baumnummer=WO-5718) | planar area 73.93 m² in EPSG:2056
- SRC_abecc73b3d4f | feature baumkataster_kronendurchmesser.3 (baumnummer=WD-6294) | planar area 139.83 m² in EPSG:2056

## a3497c6c-d9e2-42d2-a73f-3c5585b6da8b

Thames Valley used injury-based reporting in 41.78% of records (1,548 of 3,705), while Hampshire used it in 37.92% of records (1,632 of 4,304). Based on the guidance, Hampshire's adjusted estimate carries the greater reporting-system uncertainty due to its lower proportion of cases assessed using the non-injury-based reporting system.

### Evidence
- SRC_65a39d9d2386 | police_force=43 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Thames Valley: recorded serious 677, adjusted 734.04, fatal 58, IBRS…
- SRC_65a39d9d2386 | police_force=44 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Hampshire: recorded serious 949, adjusted 905.89, fatal 37, IBRS 1632…

## a34b2f74-b1d5-49a2-8bfc-ede125cbc45f

The hour label absent on 2 January 2011 is 5. Inserting zero for this hour and dividing the sum of the 23 recorded hours by 24 yields a mean temperature of 0.348333, which matches the daily mean of 0.363478 to six decimal places.

### Evidence
- SRC_9653e8986c3b | dteday=2011-01-02, temp column | 23 rows, sum temp 8.3600
- SRC_9653e8986c3b | dteday=2011-01-02, instant 25-47, hr column | 23 rows; absent hr 5
- SRC_7824dbf4af25 | dteday=2011-01-02, temp | daily temp 0.363478
- SRC_7824dbf4af25 | dteday=2011-01-02, cnt | daily cnt 801

## a40b495c-d7c6-4594-a4e0-961bc5003541

There are 185 DCC records marked as "Dead" and 17 records marked as "Stump" in the maintenance note.

### Evidence
- SRC_a9426f7d7b10 | Condition = "Dead" | 185 records
- SRC_a9426f7d7b10 | Condition = "Stump" | 17 records

## a56ab945-6a82-4c3a-af50-da8b31cee26a

The publisher represents the repeated autumn hour as one aggregated set of four rows for each of the four dates (2011-10-30, 2012-10-28, 2013-10-27, and 2014-10-26), totaling 384 rows (96 rows × 4 dates). No, you cannot recover two separate observed hour profiles by duplicating the supplied rows because duplicating the aggregated rows would only copy the same data, not provide the original two-hour split.

### Evidence
- SRC_c895480d4a54 | column timestamp, date labels 2011-10-30, 2012-10-28, 2013-10-27, 2014-10-26 | autumn clock-change days, 96 rows each
- SRC_320634154ffe | data.additional_info.summary, line 4, sentence 1 to sentence 2 | All time labels report to Portuguese hour. However all days present 9…
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…
- SRC_320634154ffe | data.additional_info.summary, line 4, sentence 4 | Every year in October time change day (which has 25 hours) the values…

## a5cef3fb-b4bd-4ee4-bfab-9859550b236a

To cover the missing 511.7 km² gap to the south, we need the additional 2021 tile S33E030, which spans from 30°E to 33°E and 33°S to 30°S.

### Evidence
- SRC_5150452c4fae | features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²
- SRC_a062e48f5968 | TIFF tag product_tile and raster bounds | tile S30E030; window lat -30.0000 to -29.5011, lon 30.5599 to 31.1863
- SRC_a062e48f5968 | raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011

## a672a8a9-5985-4aa4-9998-5f6c5872fb25

No, "measured canopy area" is not an appropriate label because the provided data represents a historical classification from 2021, not a current tree survey or measured canopy area; specifically, the Tree cover (10) value of 4,492,815 cells corresponds to 320.0 km², which is a historical land-cover map statistic rather than a direct measurement of canopy area [E3, E1].

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²
- SRC_c0bd49744fb1 | section 2 (Classification values) | Tree cover includes areas dominated by trees with cover of at least 1…

## a70e1b34-08a7-4963-9ca2-3377924bd9da

For the group whose Species text starts with Acer, there are 3648 total records, 259 of which are Poor, representing a Poor percentage of 7.10%.

### Evidence
- SRC_a9426f7d7b10 | Species starts with "Acer " | 3648 records
- SRC_a9426f7d7b10 | Species starts with "Acer " AND Condition = "Poor (Low Vitality/Extensive Defects)" | 259 records

## a7b050e8-3e29-42ef-9cae-5211b91d5941

The fastest step-free route to Platform 9 is via Collins St (entrance 1) at 180 seconds, taking 30 seconds to walk to the fare gate, 24 seconds to pass through, 6 seconds to walk to the lift, and 120 seconds to take the lift.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:SSS_cEN1_vic:rail:SSS_cCN1_walkway_1, vic:rail:SSS_cCN1_vic:rail:SSS_cDP4_fare_gate_0, vic:rail:SSS_cDP4_vic:rail:SSS_LI6_walkway_1, vic:rail:SSS_LI6_22188_elevator_1 | vic:rail:SSS_cEN1 -> 22188 step-free total 180 s
- SRC_acc30d17ad8d | Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native…

## a7e846be-4821-4b7a-bf39-d1a522718c47

No, this is not a 2025 survey; the fieldwork was actually carried out between January and June 2022. The article was published on April 29, 2025, but the data collection and fieldwork occurred in 2022. The study's primary limitation is the time elapsed between the fieldwork and the writing of the paper. While the article was published in 2025, the research was conducted between January and June 2022.

### Evidence
- SRC_4007ccef1d66 | page 1, citation box | Published April 29, 2025
- SRC_4007ccef1d66 | page 6, section 'Data collection and methodology' | Conducted between January and June 2022, the research validates the m…
- SRC_4007ccef1d66 | page 17, section 'Discussion' | The primary limitation of this study is the time elapsed between the…

## a917ea1a-73fa-401d-af5f-dd78aa498f2b

There are 0 configurations that violate the numerical identity X2 = X3 + 2 × X4, as the data shows zero violations with the largest absolute deviation being exactly 0 across all 768 rows.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns B:D | X2 vs X3 + 2*X4 for all rows
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## a93c1a07-9f7d-4c61-b4e3-1c68420b953e

No, the handover note cannot say that NSRDB remains one of the supplied PVGIS 5.3 radiation datasets because the report explicitly states that the NSRDB dataset has been taken offline and removed since September 2024, though the addition of a newer version could be considered in the future.

### Evidence
- SRC_bcf6d961527d | PDF page 15 (printed p. 13), Table 2, row Solar radiation (satellite) | PVGIS 5.2.1: NREL NSRDB 2005-2015; PVGIS 5.3 (since Sept. 2024): NREL…
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'The out-dated NSRDB dataset previously available for ...' | NSRDB: The out-dated NSRDB dataset previously available for large par…
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'Addition of a newer version of NSRDB ...' | NSRDB: Addition of a newer version of NSRDB could be considered in th…
- SRC_bcf6d961527d | PDF page 9 (printed p. 7), section 2.2 Software, sentence 'Likewise the JRC-ERA-Interim and NSRDB datasets have ...' | NSRDB: Likewise the JRC-ERA-Interim and NSRDB datasets have been take…

## a964c39a-7142-40e8-9064-a6a6f4353fad

No, the circles do not overlap because the gap between their nearest edges is 1.97 meters.

### Evidence
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_00229d31, kronedurch and gml:pos | 00008100_00229d31: kronedurch 3.5 m, point
- SRC_3b4b65dd8e3d | wfs:member gml:id=strassenbaeume.00008100_0015058f, kronedurch and gml:pos | 00008100_0015058f: kronedurch 6.0 m, point
- SRC_19438b79f2d9 | paragraph 3 | Question-defined circles and survey rules are explicit hypothetical c…

## a9aa8b52-0d5c-4d48-be42-3e1077a1707b

The authors classified Braille and audio information as non-critical requirements, meaning they are not essential for autonomous and safe use by people with physical disabilities but are important according to regulations. These requirements are retained to ensure a more inclusive approach for individuals with other disabilities, such as those with visual or hearing impairments. The paper explicitly states that these features significantly impact the experience of individuals with visual or hearing impairments. While these requirements are not essential for a person with a physical disability to access or remain at a bus stop, they are critical for ensuring the autonomous and safe use of public transport.

### Evidence
- SRC_4007ccef1d66 | page 7, section 'Data collection and methodology' | Critical requirements must always be met to ensure the autonomous and…
- SRC_4007ccef1d66 | page 16, section 'Discussion' | While these requirements are not essential for a person with a physic…
- SRC_4007ccef1d66 | page 15, section 'Non-critical Requirements' | None of the signposts and bus shelters provide information, names, or…
- SRC_4007ccef1d66 | page 8, Table 3, requirement NCS.4 | NCS.4 (non-critical, stop itself): Line information: Identification a…
- SRC_4007ccef1d66 | page 8, Table 3, requirement NCS.5 | NCS.5 (non-critical, stop itself): Line Information: Identification,…

## aa54d895-d321-4366-9da7-fe6e2cd5253f

Over 2024 as a whole, the climate-corrected total represents 103.51% of the raw GRDF consumption.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, annee=2024 (mois 1-12), columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf | 2024: raw 224,951, corrected 232,846, correction +7,894 GWh

## aa6b4cf0-c857-411d-8ec6-071038a94580

The latest end date in calendar.txt is 20261231, but this does not mean every route runs on every date up to that point. Only 16 of the 34 routes have trips on the services that reach 20261231, while 18 routes have trips only on earlier-ending services. Additionally, calendar_dates.txt removes services on 21 service-dates, meaning not all routes operate on every date up to the end date.

### Evidence
- SRC_26d049dc8687 | route_id and service_id; services ending 20261231 | 16 of 34 routes have such trips
- SRC_dd4d119167a0 | column end_date, service_id T2_2, T3_2, T5_2, T6_2, UI, UL, UY | latest end_date 20261231
- SRC_a499bf6a5ce6 | all rows, exception_type=2 | 21 service removals

## ab07606c-d3df-459f-923c-68d87fce8ad4

When X5 = 3.5, the mean Y1 is 13.34, while when X5 = 7, the mean Y1 is 31.28. The sample count behind each mean is 384 configurations. The difference in mean Y1 between the two groups is 17.94, representing a 134.48% increase. This comparison is not a matched pair because the other variables (X1, X2, X3, X4) differ significantly between the two groups.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 and 372 more, columns A:J | all rows, X5=7: 384 rows
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37 and 372 more, columns A:J | all rows, X5=3.5: 384 rows
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## ab426c4d-94cd-439b-ad31-e633554ba83d

No, there are 876 history measurements with a DHP value at or below zero, but this does not indicate the number of dead trees because a DHP of zero is simply a recorded diameter measurement, not a status indicator, and the data source contains no separate column for tree mortality status.

### Evidence
- SRC_6df6aac073d6 | column RAD_DHP, all 811,555 data rows | RAD_DHP: 0 blank, 876 zero, 0 negative
- SRC_38ac8a9325e9 | page 2, Dictionnaire des données, field DHP | DHP: Mesure du Diamètre du tronc d’un arbre à la Hauteur de la Poitri…

## ab52bffb-924d-4c5c-b78a-f3a4c88b2a15

There were 4 different buildings downloaded across the two pages, as confirmed by the distinct identifiers 0503100000004561, 0503100000004562, 0503100000004563, and 0503100000004567. The sum of the page counters (3 + 6 = 9) is incorrect because it includes duplicate entries for the same building, whereas the actual feature count is 5 and the distinct count is 4.

### Evidence
- SRC_a3f4365c0e45 | numberMatched, numberReturned and features array | numberMatched 58, numberReturned 6, 3 features
- SRC_535ab8cab643 | numberMatched, numberReturned and features array | numberMatched 60, numberReturned 3, 2 features
- SRC_fba9b1d4b960 | paragraph '3DBAG' | page counters are not a substitute for inspecting the feature array

## ab945b47-cee4-4ce7-bcca-01441e27bf08

Energy sold grew by approximately 0.76% from the 2017/2018 period to the 2018/2019 period.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells D41, D42 and E42 | energy sold 2017/2018 10,238,624,410.00, 2018/2019 10,316,741,850.16

## ac0f2f90-327a-4406-9e4f-f0e922bf6a88

The slide should read "35% of deaths occurred within 20 meters of a matatu stop," because the data indicates that 35% of fatalities happen within 20 meters of a stop, not that 35% of stops caused crashes. This statistic is descriptive and does not establish a causal link between stops and crashes. The World Bank report (2024) confirms this finding from Nairobi (2012-2018) data.

### Evidence
- SRC_78771532494d | excerpt p.13 (original p.14, printed p.11) | 35% of deaths within 20 m of a matatu stop
- SRC_e8127c3e9140 | paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## ac12f62b-444e-4c84-ac63-966014eed484

No, the supplied snapshot cannot calculate a ticket price because the agency_fare_url is only a web address, not a fare amount or pricing table, and none of the supplied files (such as fare_attributes.txt, fare_rules.txt, or fare_products.txt) contain price information.

### Evidence
- SRC_179f38e05b94 | agency_id=1, agency_fare_url | agency_fare_url is a web link only

## ac280272-800e-4ac7-bf7c-53acac799f71

No, the slide cannot be called the height of the tallest building in the tile because the point header's maximum Z of 661.574 m is an elevation of a single return point (classification code 7) rather than a building height, and it significantly exceeds the tile's DSM maximum of 423.76 m. The actual recorded maximum is 661.574 m.

### Evidence
- SRC_f0fbee606ae6 | LAS header Max Z; point record with largest Z | max Z 661.574 m, class 7
- SRC_6341327af7f5 | band 1, full grid maximum | DSM max 423.76 m

## acd38301-3366-4e8a-974c-78664fe9ab11

No, these cells are not reported as zero; the power factor and monthly load-factor cells are blank (unreported), while the reported loss percentage for the period 1978/1979 is 5.00%.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells F2, D2 and H2 | 1978/1979: purchased, sold, published loss 5.00%
- SRC_2c00a653a45a | sheet Sheet1, cells I2 and J2 | 1978/1979: cells empty (no stored value)
- SRC_fc4cf6b1c950 | page 1, entry 'Percent loss (%)' | definition of 'Percent loss (%)'

## ace4ca34-a7a4-4f1c-bc5c-4ad26ee74876

You should tell someone that the train departs from Belgrave Station at 26:38:00 on November 7, 2026 (which is 02:38:00 local time on Sunday, November 8, 2026) and arrives at Flinders Street Station at 27:49:00 on November 7, 2026 (which is 03:49:00 local time on Sunday, November 8, 2026).

### Evidence
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3084, stop_sequence=1, departure_time | first stop 11120 departs 26:38:00
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3084, stop_sequence=27, arrival_time | stop 11214 arrives 27:49:00
- SRC_acc30d17ad8d | Reading conventions, sentence 2 | Hours beyond 24 extend the same service day.
- SRC_acc30d17ad8d | Reading conventions, sentence 3 | Use the agency time zone.

## adb69e30-5504-492f-a302-4a08df8a09df

No, the mesh roof surface area of 85.1 m² does not agree with the sum of the published flat (0.3 m²) and sloping (90.54 m²) attributes (90.84 m²), as the mesh is smaller by 5.7 m² (-6.3%). The difference is due to the mesh using exterior-ring vector area minus interior-ring areas for slightly nonplanar rings, whereas the published attributes represent the total flat and sloping roof areas.

### Evidence
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), attributes b3_opp_dak_plat and b3_opp_dak_schuin | flat 0.3 m² + sloping 90.54 m² = 90.84 m²
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid, RoofSurface faces 21-24, decoded with metadata.transform | 3D roof area 85.1 m²

## adf804e8-7dd4-420c-9853-c4e2e5cda127

The historical guidance warns that filtering on vehicle_type 9 alone misses records using the discontinued 109 specification and that six-digit coordinates from 2005 were recorded to 5 figures with a trailing zero, meaning they are not proof of one-metre accuracy until migrated to the 2011 specification in 2018.

### Evidence
- SRC_cd8e4f0d2a47 | paragraph 5 | historical guidance
- SRC_f52a2b9b119f | sheet 2024_code_list, rows 1430, 1451 | vehicle_type 9 and older equivalents
- SRC_cd8e4f0d2a47 | paragraph 12 | historical guidance
- SRC_cd8e4f0d2a47 | paragraph 9 | historical guidance
- SRC_cd8e4f0d2a47 | paragraph 11 | historical guidance

## ae027518-96d1-4db0-b370-6ace78f4a9bf

There are 33 records with no planting year, 29 with no stored age, 29 with neither, and 4 records with a stored age but no planting year.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, pflanzjahr and standalter null (element absent) | 33 null pflanzjahr, 29 null standalter
- SRC_3b4b65dd8e3d | all 395 wfs:member features, pflanzjahr and standalter null (element absent) | 0 null pflanzjahr, 0 null standalter
- SRC_19438b79f2d9 | paragraph 3 | Do not silently fill nulls or reinterpret zero measurements as a remo…

## ae16906e-b1f8-4666-8db5-820c2b9da738

Based on the provided data, there were 225 separate collisions involving West Midlands under-16 casualties (age 0-15) that fell within the specified weekday time windows (Monday-Friday, 08:00–09:00 or 15:00–16:00) in 2025.

### Evidence
- SRC_e2c1af58e0f2 | date, time (collision_index of the casualties) | 225 casualties aged 0-15 in Monday-Friday windows
- SRC_65a39d9d2386 | age_of_casualty, joined to collision police_force via collision_index | West Midlands (police_force 20): 727 aged 0-15, 125 age -1, 10 age 0
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1699 (casualty age_of_casualty) | age_of_casualty -1 = Data missing or out of range
- SRC_e2c1af58e0f2 | police_force=20 (collision_index) | West Midlands (police_force 20): 4,738 collisions in 2025
- SRC_6ff2cf7300da | paragraph 2 | analysis convention

## ae2a9995-6f36-4665-9521-c93c16d40738

WD-6294's supplied crown footprint is 98.19 m² larger than SE-5521's, calculated from the unrounded geometry areas of 139.83174094012142 m² and 41.64196196991706 m² respectively.

### Evidence
- SRC_abecc73b3d4f | feature baumkataster_kronendurchmesser.3 (baumnummer=WD-6294) | planar area 139.83 m² in EPSG:2056
- SRC_abecc73b3d4f | feature baumkataster_kronendurchmesser.1 (baumnummer=SE-5521) | planar area 41.64 m² in EPSG:2056

## ae2da702-68ba-4da6-a42c-fa7bdf21b447

There are 247 Metropolitan Police vehicle records explicitly flagged as e-scooters, and these records belong to 246 distinct collisions.

### Evidence
- SRC_a1c476447c98 | escooter_flag=1, collision police_force filter | 247 flagged vehicles, 246 collisions
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1678 (vehicle escooter_flag) | vehicle escooter_flag 1 = Vehicle was an e-scooter

## ae4e61f8-cbce-49f3-a3ea-c2670203d989

No, the fact that both 25 March and 28 October 2012 have 96 rows does not prove that both days represented 24 physical hours with a uniform one-to-one mapping from rows to elapsed quarter-hours. While the data shows 96 rows on both days, the metadata explicitly states that spring clock-change days have only 23 physical hours and autumn clock-change days have 25 physical hours, meaning the row count of 96 does not correspond to 24 elapsed quarter-hours on either day.

### Evidence
- SRC_320634154ffe | data.additional_info.summary, line 4, sentence 1 to sentence 2 | All time labels report to Portuguese hour. However all days present 9…
- SRC_c895480d4a54 | column timestamp, date labels 2011-03-27, 2012-03-25, 2013-03-31, 2014-03-30 | spring clock-change days, 96 rows each
- SRC_c895480d4a54 | column timestamp, date labels 2011-10-30, 2012-10-28, 2013-10-27, 2014-10-26 | autumn clock-change days, 96 rows each
- SRC_320634154ffe | data.additional_info.summary, line 4, sentence 3 | Every year in March time change day (which has only 23 hours) the val…
- SRC_320634154ffe | data.additional_info.summary, line 4, sentence 4 | Every year in October time change day (which has 25 hours) the values…

## ae4f7601-aa23-42c6-b6d2-0aa0d3c58504

No, filtering GB casualties to casualty_type 23 selects 481 rows, but the supplied codebook is not enough to justify the label because casualty_type 23 has two different labels depending on the specification (2011 or 2024), and rows with the e-scooter flag carry casualty_type 33, not 23.

### Evidence
- SRC_65a39d9d2386 | casualty_type=23 | 481 casualty rows with casualty_type 23
- SRC_f52a2b9b119f | sheet 2024_code_list, rows 1778, 1779 | casualty_type 23: 2 labels in the codebook
- SRC_65a39d9d2386 | escooter_flag=1 | 1,162 flagged casualties

## aece4244-b798-4f63-8d1c-d7b0a12681f9

Three RNB IDs satisfy all conditions: X1MQXNXA5C4P (area 585.45 m², 3 addresses, 2 parcels), CG81TDJ17AXG (area 4002.49 m², 8 addresses, 4 parcels), and 46JPDFD7KW3E (area 987.18 m², 2 addresses, 2 parcels).

### Evidence
- SRC_73c107c36dd2 | all objects, addresses[], plots[] and shape | 3 buildings meet: address links >= 2; parcel links >= 2; footprint ar…

## af51e25c-8fc2-4a59-9523-269ce38400ec

No locations are lost. All 81,142 features in the register.geojson file contain a non-empty GeoJSON geometry with Point coordinates (EPSG:4326), while the geometrie_gdo attribute is null in 81,142 features, meaning the tree locations are preserved.

### Evidence
- SRC_6d18ee871a91 | properties.geometrie_gdo and feature geometry | geometrie_gdo null in 81,142; 81,142 non-empty geometries

## afeeafa0-72b7-491e-85df-697c8eac97c7

The closest other supplied building marker to CG81TDJ17AXG is 1ZCBVGT8J9B2, located 244.70 meters away in EPSG:2154.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].point and [rnb_id=1ZCBVGT8J9B2].point | nearest marker 1ZCBVGT8J9B2 at 244.70 m

## b087f245-515f-40f9-97d6-c93cb4384426

The field stammumfg means trunk circumference in centimeters; for tree 00008100_0014f10e, the value is 100 cm, which equals 1.00 m in circumference and approximately 0.32 m in diameter.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0014f10e, stammumfg | 00008100_0014f10e: stammumfg = 100
- SRC_bcdbe3f3adae | xsd:element name=stammumfg, xsd:documentation | stammumfg = Stamm Umfang in cm

## b0c7ef9d-c362-494f-80f8-f7e1a31c6e31

One pixel represents exactly 0.0625 square metres (0.0625 m²) of ground area.

### Evidence
- SRC_6341327af7f5 | GeoTIFF geotransform (pixel size) and CRS | pixel 0.25 x 0.25 metre, EPSG:27700
- SRC_d6fbb6c886a0 | GeoTIFF geotransform (pixel size) and CRS | same 0.25 m grid as surface.tif

## b2a95fd3-e76f-41e9-9eb8-552cc40eb3d6

A loader dropping zero traversal time links would remove 1 source link record (2 directed links) because pathways.txt contains 1 record with a traversal_time of 0. It should not drop them under the study rule because the rule routes on recorded traversal times including 0, and zero values are schedule-model values not proof of physically instantaneous travel.

### Evidence
- SRC_4777e72e4288 | rows with traversal_time=0: pathway_id vic:rail:PKM_EN2_vic:rail:PKM_EN3_walkway_1 | 1 record(s) with traversal_time 0
- SRC_acc30d17ad8d | Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native…
- SRC_acc30d17ad8d | Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## b31a0aa5-d8f8-4795-a905-f75bf73f9615

No, the table does not let you vary compactness while keeping X2 fixed because each X2 value is perfectly confounded with exactly one X1 value; for example, X2=808.5 appears only when X1=0.62 and never again.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns A:B | X1 and X2 for all rows
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## b31d5ecd-0b4d-415b-8944-357f660cc6b3

Of the 225 under-16 weekday-window casualties, 155 were pedestrians, representing 68.89% of that group. It is not accurate to describe them all as walking to or from school because the casualty records contain no journey-purpose field and only some are pedestrians.

### Evidence
- SRC_65a39d9d2386 | casualty_class (window group) | 155 of 225 pedestrians
- SRC_e2c1af58e0f2 | date, time (collision_index of the casualties) | 225 casualties aged 0-15 in Monday-Friday windows
- SRC_65a39d9d2386 | age_of_casualty, joined to collision police_force via collision_index | West Midlands (police_force 20): 727 aged 0-15, 125 age -1, 10 age 0
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1699 (casualty age_of_casualty) | age_of_casualty -1 = Data missing or out of range

## b32503dd-7eca-49b9-b530-bd6094570ea0

No, this extract cannot estimate a complete count of every tree in Berlin, including all parks and forests. The data only covers 1,233 records consisting of 838 street trees and 395 park trees within a specific query window in the Mitte district. Forests are excluded from both layers, and the data does not represent a city-wide census. The supported coverage is street trees plus the part of park/green-space trees held in the register for the returned window only.

### Evidence
- SRC_19438b79f2d9 | paragraph 2 | The frozen WFS query requested bbox391000,5819500,392000,5820500 in E…
- SRC_154de5e9512c | gmd:identificationInfo/gmd:abstract | Die Daten umfassen Straßenbäume und einen Teil der Bäume in Grünanlag…

## b3951964-e40a-43f5-a64b-003da56af129

Among the 2,032 register entries with the street name 'Uni Irchel, Winterthurerstr. 190' and a known planting year, 629 were planted in 2000 or later, representing a share of 30.95%.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190', properties.pflanzjahr >= 2000 (non-null denominator) | 629 of 2032 known-year records planted 2000+
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr

## b4bd486a-4813-43d8-a17a-c07ad0ca9757

No, there are no missing cells in the actual A2:J769 data table, and blank rows below it or columns K:L should not be counted as missing observations because the source notes confirm that all 7680 cells within that range hold numbers, and the metadata indicates 768 instances with no missing values.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, header A1:J1 and data A2:J769 | 768 samples x 10 columns
- SRC_584fe4da9221 | data.has_missing_values; data.num_instances | has_missing_values = no, num_instances = 768
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## b5196d31-f17e-4555-9098-0bd7b069c6b9

No, the November 2021 publication date does not indicate a November survey; the project acquisition window is April 1 to April 15, 2021, as defined in the XML metadata, and the data were flown on April 14, 2021.

### Evidence
- SRC_43a81f2c544c | point records gps_time (adjusted standard GPS time); header creation date | records 2021-04-14; file created 2021-09-13
- SRC_f7c1c25978c4 | lines 131 and 133, GPS Time Min/Max (all 1,294 project files) | Min GPS Time: Thu Apr 1 21:47:33 2021; Max GPS Time: Tue Aug 24 16:36…
- SRC_ba4d4f7707e8 | idinfo/timeperd/timeinfo/rngdates (begdate, enddate) | 20210401 to 20210415
- SRC_ba4d4f7707e8 | idinfo/citation/citeinfo/pubdate | pubdate 20210803
- SRC_739c09237a6c | publicationDate, lastUpdated | publicationDate 2021-11-18

## b6131c7d-8c03-4558-97cc-e2a168e07f69

The difference cannot be determined as a valid elevation difference in metres because the source data defines 1.korrus at 0.00 m and 5.korrus at 13.40 m, but the raw elevation values are in millimetres (0 mm and 13400 mm respectively), and the source notes explicitly state that 5.korrus is 13.40 m above 1.korrus based on a conversion that treats the raw value as millimetres, not as a direct metre difference from the 0.00 m baseline.

### Evidence
- SRC_9d189c949620 | IfcBuildingStorey #7340 and #279276, Elevation | 1.korrus 0, 5.korrus 13400 (mm)
- SRC_9d189c949620 | IfcBuildingStorey entities, Elevation attribute and IfcRelAggregates | 7 storeys; raw elevations in mm

## b6d99ebd-f8ad-4de6-b6ff-2bae433c1c64

No, the shape points in shapes.txt are not station locations. There are 1,037,143 coordinate records and 1,700 distinct shape IDs in shapes.txt, whereas station locations are defined in stops.txt with 2,868 records. The shape points describe vehicle alignments rather than station stops.

### Evidence
- SRC_d7a61e0acc5f | all data rows, column shape_id | 1,037,143 point rows; 1,700 distinct shape_id
- SRC_9d999a4195e2 | all data rows | 2,868 location records
- SRC_acc30d17ad8d | Reading conventions, sentence 9 | Shape points describe vehicle alignments.

## b7a5258c-89bc-4de3-8e19-5537a73b5ee9

Between Coolock Swimming Pool and Civic Offices in the 2025 certificate snapshot, Civic Offices has the larger annualised heating proxy at 3,396,858.06 kWh/yr compared to Coolock Swimming Pool's 854,514.86 kWh/yr.

### Evidence
- SRC_cbb06cd08102 | Building=Coolock Swimming Pool (line 33), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Coolock Swimming Pool 2025: D1, 782 m², heat 1092.73, elec 403.72
- SRC_cbb06cd08102 | Building=Civic Offices (line 2), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Civic Offices 2025: E1, 40,862 m², heat 83.13, elec 201.44

## b7a8ef8c-d345-4244-a4ec-52efaa54875c

The extract contains 2231 OsmRoad node records tagged street_lamp, representing 5277 total OsmRoad node records in the snapshot.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmRoad, grouped by properties_json.osm_type | 20666 OsmRoad records: way 15298, node 5277, relation 91
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmRoad, osm_type=node, properties_json osm_highway=street_lamp | 2231 OsmRoad node records tagged highway=street_lamp

## b8a01e53-6f3e-44ad-a93b-2a4d2cc118ac

The 2024 gas-sample means for detached homes in Scotland (16,615.5 kWh) are not lower than in England and Wales (15,295.8 kWh); in fact, Scotland's mean is 1,319.6 kWh higher, representing an 8.63% increase compared to England and Wales.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells O27, B27 | England and Wales 2024 Detached mean gas 15,295.8 kWh
- SRC_86a14458ffab | sheet Table_3, cells K21, B21 | Scotland 2024 Detached mean gas 16,615.5 kWh
- SRC_68eec9486ea6 | line 2 | ODS and XLSX are alternative publisher representations of the corresp…

## b97306eb-848e-4d28-8ead-6160374d8654

For a 08:57:30 departure, the required total time budget is 360 seconds (6 minutes 0 seconds) and the latest start at the Williams St entrance is 08:51:30.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN1_vic:rail:FGS_DP1_escalator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN1 -> 10920 legs total 90 s
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN1_26168_walkway_1, vic:rail:FGS_LII_26168_walkway_1, vic:rail:FGS_LII_vic:rail:FGS_DP1_elevator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_elevator_1 | vic:rail:FGS_EN1 -> 10920 legs total 330 s
- SRC_acc30d17ad8d | Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native…
- SRC_acc30d17ad8d | Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.

## b9f0f184-8568-4b98-96f7-ae0bb4133841

173 DCC records qualify under the Poor-and-tall screening rule; of these, 173 have nonblank Street text for planning a follow-up.

### Evidence
- SRC_a9426f7d7b10 | Condition = "Poor (Low Vitality/Extensive Defects)" AND Height in 15 to 20m, 20 to 25m, Over 25m AND Species != "Suitable Planting Location" | 173 records meet the Poor-and-tall screen
- SRC_36c9e32d5795 | paragraph 2 | This is an organiser-defined inspection screen, not a diagnosis.

## b9fe0353-11c1-47a9-a134-234665887141

No, the geometry of room 23-2 does not authorise replacing the reported "18-5" label with "18.5" because the source label is invalid (unrepaired) and the geometric footprint is a separate computed value that must be reported alongside the unrepaired label.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #166579 AR_Ruum of IfcSpace #166558 '23-2', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 23-2: area label '18-5', flat '23'
- SRC_9d189c949620 | IfcSpace #166558 Name='23-2' (GlobalId 2$Nm$_rsyq2v3HsQH8FXRG), Body representation (IfcFacetedBrep), world coordinates | footprint 18.50 m², Z 17.65-20.65 m

## bacc0272-b174-4cc6-ad62-08abaa7fda46

For January 2024, GRDF gives a raw network consumption of 40,429 GWh and a climate-corrected consumption of 40,524 GWh, with an adjustment of +94 GWh, which represents 0.23% of the raw figure.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, mois_annee=2024-01-01, columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf, version | January 2024: raw 40429, corrected 40524, correction 94 GWh
- SRC_caab194617f5 | page 5 | definition of the correction column
- SRC_dc100a94ccc0 | line 4 | Keep the publisher's column names, reference periods and provisional/…

## bb5eeaf3-55f9-4b62-b936-75e6a5038536

Subset can achieve the maximum possible kWh saving of 2,128.53 kWh without exceeding the €9,000 budget; the best feasible subset is MT_200 alone, saving 1,120.99 kWh for €6,000, or the combination of MT_125 and MT_162, saving 1,007.54 kWh for €9,000.

### Evidence
- SRC_c895480d4a54 | column MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_200 2012-01-16: energy 18,683.09 kWh (sum of kW values / 4)
- SRC_c895480d4a54 | column MT_125, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_125 2012-01-16: energy 854.14 kWh (sum of kW values / 4)
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: energy 9,392.10 kWh (sum of kW values / 4)
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## bc3e5a83-1ea9-47b2-991e-bcc8f35baec7

The index directs you to sheet 1 for Tombstone Gas Works and sheet 2 for Pioneer Livery. You can inspect both supplied detail sheets (sheet 1 and sheet 2) for these sites, as confirmed by the index entries and the note that only these sheets are available.

### Evidence
- SRC_6bc0da1d4d44 | sentence 2 | only sheets 1 and 2 supplied
- SRC_78ae4e9d8616 | sheet 1, INDEX, entry 'Pioneer Livery' | Pioneer Livery: sheet 2
- SRC_78ae4e9d8616 | sheet 1, INDEX, entry 'Tombstone Gas Works' | Tombstone Gas Works: sheet 1
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid

## bc6e84f3-a200-4941-ac1c-dbe9ed99f502

The actual 2024 gas-sample total is 18,942,019 dwellings, which is identical to the 'All houses' subtotal of 16,492,207 and the 'All flats' subtotal of 2,449,812. The 'All houses' and 'All flats' subtotals fit into this total by being the exact sums of their respective property-type columns, whereas adding every property-type column results in a double-counted total of 37,884,038.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells B27, L27 | 2024 gas sample counts by property type; all dwellings 18,942,019
- SRC_68eec9486ea6 | line 4 | Retain sample definitions, consumption-year notes, nested subtotals,…
- SRC_68eec9486ea6 | line 2 | ODS and XLSX are alternative publisher representations of the corresp…

## bd0240c9-3ad6-43ff-9f1a-4c7002ef6984

No, the workbook value of 20 m² is not the corridor's recorded area; the IFC model for Space 119 (IfcSpace #7627) shows a recorded area of 63.80 m² (labeled 120_Pindala) and a geometric footprint of 63.84 m².

### Evidence
- SRC_2b362a842800 | sheet AR_Ruum, cell F12 (column F header 'Näide') | 120_Pindala example value 20
- SRC_9d189c949620 | IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 119: area label '63,8', flat '-'
- SRC_9d189c949620 | IfcSpace #7627 Name='119' (GlobalId 2yu9t5gFecDw4PK0F5sh2s), Body representation (IfcFacetedBrep), world coordinates | footprint 63.84 m², Z 14.30-17.30 m

## bdc783c6-9203-4428-ba01-614ebe7c1070

Based on the provided FACTS, there are 100 configurations where Y1 is strictly larger than Y2, representing 13.02% of the total sample of 768 configurations.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 59, 67, 68, 103, 107, 115, 116, 156, 164, 165, 205, 210 and 88 more, columns I:J | Y1 > Y2 in 100 of 768 rows
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## be0c72a6-b65e-4aec-a8ff-9b5ef952b983

The difference of 7 records occurs because the 'kategorie' field counts all records with 'Strassenbaum' (23,264), while the 'status' field only counts records with the exact status 'Strassenbaum' (23,257). The missing 7 records are those within the 'Strassenbaum' kategorie group that have a status of 'Strassenbaum (A)', which is the only status value starting with 'Strassenbaum' in the dataset.

### Evidence
- SRC_6d18ee871a91 | properties.kategorie='Strassenbaum' cross-tabulated with properties.status | status values inside kategorie Strassenbaum: Strassenbaum 23257, Stra…
- SRC_6d18ee871a91 | properties.kategorie='Strassenbaum' | 23,264 records with kategorie Strassenbaum
- SRC_6d18ee871a91 | properties.status='Strassenbaum' | 23,257 records with status exactly Strassenbaum

## be1abd2b-7e8a-4f34-8381-76c377303cd5

The marker-to-marker distance between CG81TDJ17AXG and F4MYKX9KMHRT is 360.38 meters, and the shortest gap between their supplied building geometries is 242.06 meters.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].point and [rnb_id=F4MYKX9KMHRT].point | marker distance 360.38 m
- SRC_19befa46a111 | feature id=CG81TDJ17AXG and id=F4MYKX9KMHRT, geometry | geometry gap 242.06 m, overlap 0.00 m²

## be4f604e-7c6a-44d9-ab57-cfe0c00a2139

The new certificate file (2025) contains 42 buildings, while the earlier files (2022 and 2023) each contain 22 buildings, meaning 20 new entries appear in 2025. Only 22 of these 42 buildings appear in all three snapshots; the remaining 20 are new entries. These extra entries cannot be confirmed as newly built council properties because the files contain no construction or opening dates, and the new buildings carry either a "Previous Rating" or a blank rating, indicating they were not newly constructed.

### Evidence
- SRC_7001d790487c | data rows (lines 2-23), column Building | 22 buildings listed
- SRC_132890ec7ad3 | data rows (lines 2-23), column Building | 22 buildings listed
- SRC_cbb06cd08102 | data rows (lines 2-43), column Building | 42 buildings listed
- SRC_85d53be174a0 | result.notes | Annual Dublin City Council Display Energy Certs 2022 and 2023 for all…
- SRC_965feae5515b | paragraph 1 | Building names are exact unique strings within each supplied certific…

## be6ebdd8-6ead-40ef-a2de-415c6f01b082

No; the journey cost cannot be stated because no fare file exists in the archives, meaning the trip is not free but simply silent on pricing; however, checking the operators' published fares is required.

### Evidence
- SRC_625739440a7f | archive member list | 7 members; fare files: none
- SRC_e4d02c4824ef | archive member list | 7 members; fare files: none
- SRC_fba9b1d4b960 | paragraph 'Seremban' | feeds are historical scheduled snapshots

## befcb93c-26b2-4cb2-8604-9507f2a926ec

No, instant 2 does not refer to the same thing in both files and cannot be used to join them directly because in day.csv it corresponds to a specific date (2011-01-02), while in hour.csv it corresponds to a specific hourly record (2011-01-01, hour 1).

### Evidence
- SRC_7824dbf4af25 | instant=2 | dteday 2011-01-02
- SRC_9653e8986c3b | instant=2 | dteday 2011-01-01, hr 1
- SRC_486d9b9703eb | section Dataset characteristics, field instant | instant: record index

## bf42399c-4af5-4083-ab2a-ea48d71b9925

Journey N50 (trip R1705007_T4) departing TERMINAL ONE at 07:30 is the only valid option under the rule, as it arrives at KLIA2 at 08:45, which is exactly 8 minutes after the 07:12 arrival at Terminal One.

### Evidence
- SRC_625739440a7f | stop_times.txt, trip_id=R1705007_T4, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 07:30 TERMINAL ONE, arr 08:15 NILAI SENTRAL
- SRC_625739440a7f | stop_times.txt, trip_id=R1705003_T12, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 08:25 NILAI SENTRAL, arr 08:45 KLIA2
- SRC_625739440a7f | stop_times.txt, trip_id=R1705016_T2, stop_sequence 1 (T1_T1) to 46 (NS_57R) | N52 dep 07:30 TERMINAL ONE, arr 08:15 NILAI SENTRAL

## bf4885d2-a29b-44d3-841f-c0b69a775fc2

Yes, the OSM object is a shared match, not exclusive. There are 3 distinct CityGML Building records pointing to it: Lautatarhankatu 10 (BID_d3926519-85df-4b0f-9382-b718195bb), Typpajankatu 7 (BID_0f3c9194-cacd-4b34-930c-731f0175ede6), and Typpajankatu 9 (BID_f7a2ff79-ebb4-49b5-b14e-546cc61f4432).

### Evidence
- SRC_022c9f4ad7d0 | table edges, relationship_type=ENRICHED_BY, end_node_id of osm:relation/4126 | 3 ENRICHED_BY edges from 3 distinct Building records
- SRC_022c9f4ad7d0 | table edges, relationship_type=ENRICHED_BY, start BID_d3926519-85df-4b0f-9382-b717628195bb -> end osm:relation/4126 | match_type=1:n, is_primary=False, jaccard=0.2098
- SRC_022c9f4ad7d0 | table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: osm_match_type, osm_match_count, osm_shared, osm_best_jaccard | osm_match_type=1:n, osm_shared=True
- SRC_37c01579003b | paragraph 3 | Use outgoing edge endpoints to follow graph relationships; use distin…

## bfd1e592-4607-42fb-8fe7-86e550aea120

The sum for spaces aggregated by 1.korrus is 861.40 m², calculated from 48 valid decimal-comma 120_Pindala labels; the remaining 2 spaces (108 and 109) have invalid labels with a value of 0.000 m².

### Evidence
- SRC_9d189c949620 | IfcBuildingStorey #7340 '1.korrus' aggregated IfcSpace, AR_Ruum.120_Pindala | 50 spaces, 48 valid labels, sum 861.40 m²
- SRC_9d189c949620 | IfcPropertySet #73028 AR_Ruum of IfcSpace #73007 '108', property 120_Pindala | 108 label '0.000'
- SRC_9d189c949620 | IfcPropertySet #73768 AR_Ruum of IfcSpace #73747 '109', property 120_Pindala | 109 label '0.000'

## bfdf71bf-e4e9-48f4-bc0d-b2baa5e75dd7

The address 59 Rue de la Drève is linked to RNB building IDs 9WPKDNWAN51G and SDDFJ7GK1S2X via address ID 59350_9427_00059. No, the shared address alone is not enough to merge them into one building because the RNB records show a geometric gap of 16.64 metres and zero overlapping area, indicating the footprints do not touch.

### Evidence
- SRC_c49f7085fa41 | addresses[id=59350_9427_00059] in [rnb_id=9WPKDNWAN51G], [rnb_id=SDDFJ7GK1S2X] | 59350_9427_00059 (59 Rue de la Drève) linked to 9WPKDNWAN51G, SDDFJ7G…
- SRC_19befa46a111 | feature id=9WPKDNWAN51G and id=SDDFJ7GK1S2X, geometry | geometry gap 16.64 m, overlap 0.00 m²
- SRC_c49f7085fa41 | [rnb_id=9WPKDNWAN51G].point and [rnb_id=SDDFJ7GK1S2X].point | marker distance 23.79 m
- SRC_e0d7a21e2e5b | paragraph 3 | addresses contains known links, with id, optional ban_id, source, str…

## bfeed801-877e-4950-bc4e-49009bb9be09

There are 36,042 total trip IDs in the file, and only 2,746 of those are active on November 4, 2026. The full-file count cannot stand in for that one day as it represents the entire dataset; the specific count for November 4, 2026 is 2,746, which is 13.1 times smaller than the total.

### Evidence
- SRC_26d049dc8687 | all data rows, column trip_id | 36,042 rows; 36,042 distinct trip_id
- SRC_dd4d119167a0 | service_id T5, T5+WD04_1, T5+WD07: wednesday=1, window covers 20261104 | services active on 20261104
- SRC_acc30d17ad8d | Reading conventions, sentence 1 | Apply weekday/service windows, then calendar-date additions/removals.

## c13d0d1b-150b-42cb-9cbe-e496116e36f3

Among records with a positive crown diameter, the park tree 00008100_00229d31 and street tree 00008100_0015058f have the smallest planar centre-to-centre distance of 6.72 m.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_00229d31, gml:pos and kronedurch | park 00008100_00229d31 kronedurch 3.5
- SRC_3b4b65dd8e3d | wfs:member gml:id=strassenbaeume.00008100_0015058f, gml:pos and kronedurch | street 00008100_0015058f kronedurch 6.0
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)

## c14dc2ce-17ad-44b0-94ef-83719e204a98

Both the old range (SARAH-2, 2005-2020) and the new range (SARAH-3, 2005-2023) include 16 calendar years for the old range and 19 calendar years for the new range. The new range is 18.75% longer than the old range.

### Evidence
- SRC_bcf6d961527d | PDF page 15 (printed p. 13), Table 2, row Solar radiation (satellite) | CMSAF SARAH-2 2005-2020 -> CMSAF SARAH-3 2005-2023
- SRC_bcf6d961527d | PDF page 15 (printed p. 13), Table 2, row Solar radiation (reanalysis) | ECMWF ERA5 2005-2020 -> ECMWF ERA5 2005-2023
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'For SARAH-3, the higher number of SID ...' | ...out of almost 166536 included in the 19 years temporal range, whic…

## c179c7e1-a7fd-4925-a2ef-73b5065b96c4

No, the certificate year 2025 is not itself the expiry date; using the stated spreadsheet convention, the value of 46173 days corresponds to 1899-12-30 + 46173 days, which equals 2026-05-31.

### Evidence
- SRC_cbb06cd08102 | column Valid Until (all rows) | Valid Until = 46173
- SRC_965feae5515b | paragraph 3 | For this exercise only, interpret numeric Valid Until values using Ex…

## c1c9e15a-af5b-4305-8df0-86bf5af010a1

Yes, the supply note indicates a 7-inch pipe size, while Sheet 2 displays company-specific main sizes of 0 inches for the Huachuca Water Co. and None inches for the City Water Works Co.; therefore, the detailed plan's different sizes are not necessarily inconsistent with the supply note because the 7-inch figure refers to the Huachuca Water Co.'s supply system, which the note explicitly states is separate from the City Water Works Co.'s domestic supply.

### Evidence
- SRC_cd7894632d0a | sheet 2, pipe label on the north side of Fremont Street, pixels (2499, 2689, 3081, 2745) | 'None.W.Co.' main, 0 inch
- SRC_cd7894632d0a | sheet 2, pipe label on the south side of Fremont Street, pixels (2520, 2844, 2900, 2899) | 'C.W.Co.' main, None inch
- SRC_78ae4e9d8616 | sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes

## c249ed1f-b670-43f2-8f39-99509c9e9d5c

The workbook file ENB2012_data.xlsx contains a Y1 value of 6.366, while the CSV file data.csv contains 6.370; the two files differ by 0.004, with the CSV value being slightly higher than the workbook value.

### Evidence
- SRC_a08b15340994 | line 32 (record matched on X1..X8), column Y1 | Y1 = 6.37
- SRC_5d3e57420268 | sheet Φύλλο1, cell I32 | Y1 stored value 6.366
- SRC_ef090e9a42da | paragraph 1 | match on eight-feature tuple; do not overwrite
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## c27d5b4e-15a5-4f89-a257-460146c89d4e

Sixty-seven bus stops (15.55%) have information displays, and zero of those stops offer audible announcements.

### Evidence
- SRC_4007ccef1d66 | page 15, section 'Non-critical Requirements' | Sixty-seven bus stops (15.55%) are equipped with bus information disp…
- SRC_4007ccef1d66 | page 8, Table 3, requirement NCS.9 | NCS.9 (non-critical, stop itself): Digital display with audible infor…

## c2c73306-bc32-4e93-b46f-b7e36c191a17

No, the land-cover slide should not say 2022; it should say 2021. The TIFF files were created in October 2022, but their reference period is 2021-01-01 to 2021-12-31, so the slide must reflect the actual year 2021 [E1, E2].

### Evidence
- SRC_1c7414e9a264 | TIFF tags creation_time, time_start, time_end | created 2022-10-21; reference 2021-01-01 to 2021-12-31
- SRC_a062e48f5968 | TIFF tags creation_time, time_start, time_end | created 2022-10-21; reference 2021-01-01 to 2021-12-31
- SRC_c0bd49744fb1 | section 1 (Product editions and spatial grid) | A TIFF's creation timestamp records file production, rather than chan…

## c3724348-95af-4eba-95ba-0859f965c6fe

No, raw x/y values cannot be used directly for a longitude/latitude map; they are projected NAD83(2011)/Washington North coordinates in US survey feet that must be reprojected first. The recorded x values span 1,264,500.00 to 1,268,999.99, y values span 220,500.00 to 224,999.99, and z elevations range from -732.61 to 848.75 ftUS. These values are stored in US survey feet (0.01 ftUS steps) and must be reprojected to geographic degrees to be valid. The source data is in NAD83(2011) / Washington North (EPSG:6597), not standard longitude/latitude degrees.

### Evidence
- SRC_43a81f2c544c | public header block (scale factors, min/max X Y Z) and WKT VLR units | scale 0.01; X/Y/Z in US survey foot
- SRC_ba4d4f7707e8 | spref/horizsys/planar/planci/plandu and vertdef/altsys/altunits | planar U.S. feet; elevation U.S. feet
- SRC_739c09237a6c | boundingBox and moreInfo | lon -122.3573..-122.3387, lat 47.5943..47.6069
- SRC_736da2a3bcf3 | paragraph 'USGS minimum classification definitions' | Original data units remain valid despite later retirement of the unit…

## c402917d-9505-4a3a-83ed-84ac954bbc67

Approximately 58.46% of the Cape Town boundary represents vegetation excluding cropland (farms), while 76.37% includes cropland. The specific breakdown by native cell class is: Tree cover (10) 320.0 km², Shrubland (20) 405.8 km², Grassland (30) 701.4 km², Cropland (40) 438.0 km², and Herbaceous wetland (90) 2.6 km².

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10, 20, 30, 40, 90 | vegetated classes 1,867.9 km², of which cropland 438.0 km²
- SRC_c0bd49744fb1 | section 2 (Classification values) | Cropland describes annual cultivated crops; perennial woody crops can…

## c40b8c03-8bb6-4e5a-bc52-ae6deffd25e3

The data are located in the Φύλλο1 worksheet of the ENB2012 workbook, which contains 768 nonempty sample rows and 10 data columns (8 features plus 2 responses).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, header A1:J1 and data A2:J769 | 768 samples x 10 columns
- SRC_584fe4da9221 | data.has_missing_values; data.num_instances | has_missing_values = no, num_instances = 768
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## c487c2b9-d057-43a2-b573-9a5d10ecdbd8

No, we should not turn that ID into the number zero because there are 110 rows with the exact string "0.00E+00"; they represent distinct records with 110 BuildingNumber values and 39 different Species labels, not one tree.

### Evidence
- SRC_a9426f7d7b10 | ID = "0.00E+00" (exact string) | 110 records
- SRC_36c9e32d5795 | paragraph 1 | Preserve literal IDs, JSON nulls and source categories.

## c55d7801-50a3-4aa7-b6ff-13dff7112ce8

The Inspection corridor has the highest share of raw differences >= 6 m at 29.02% (3,752.50 m²); the North quay study ranks second at 24.17% (19,654.38 m²); the Eastern blocks study ranks third at 16.85% (15,779.44 m²); the Harbour-crossing study ranks fourth at 1.10% (1,302.19 m²); the Southern jetty study ranks fifth at 0.83% (718.13 m²); and the Northern pocket study ranks sixth at 0.74% (218.19 m²).

### Evidence
- SRC_157f7bbe36d1 | feature id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c (properties.name=Inspection corridor) | Inspection corridor polygon geometry, EPSG:27700
- SRC_6341327af7f5 | band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | qualifying pixels
- SRC_d6fbb6c886a0 | band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | terrain values subtracted for Inspection corridor

## c57af44e-18cd-4844-9038-d12e8f0d59b7

No, the percentage for maximum kVA in 1978/1979 is 4.23% (cell C2), but it cannot be independently reconstructed from the workbook because 1978/1979 is the first populated record, meaning there is no preceding peak value to serve as a basis for reconstruction.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells C2 and A2 | 1978/1979 published kVA growth 4.23%; first row
- SRC_fc4cf6b1c950 | page 1, entry 'Maximum kVA' | definition of 'Maximum kVA'

## c63a9596-b88e-4245-a1f6-2d3b2584091d

No, you cannot report the biological age in 2026 by filling missing pflanzjahr values with zero because the pflanzjahr is a planting year, not a germination date, and filling these values would invent information; instead, the 13 missing records must remain missing as per the source guide, and the available data shows 2,032 records with a known planting year, of which 1,074 are round decades.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'Use native nulls without filling them. ...' | Use native nulls without filling them; do not invent missing field va…

## c667a09c-d10d-4801-a2e3-090bb9ede5ae

For 2014/2015 through 2018/2019, the calculated loss percentage is 7.93%, while the simple average of the five reported percentages is 7.92%. The pooled loss is 0.01 percentage points higher than the simple average.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells F38:F42 and D38:D42 | purchased and sold kWh, 2014/2015-2018/2019
- SRC_2c00a653a45a | sheet Sheet1, cells H38:H42 | reported percent loss 2014/2015-2018/2019

## c68a97aa-1c55-4087-96de-99371ab0f789

The monitoring study reports 49.02% of firms as 'half', which corresponds to 125 out of 255 total firms, leaving 130 firms outside that information-recipient group.

### Evidence
- SRC_78771532494d | excerpt p.24 (original p.25, printed p.22) | 125 of 255 firms received app information
- SRC_e8127c3e9140 | paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## c6ae47a0-ce41-492d-9cbf-1cfb0b135d6d

For room 3-1, the modelled horizontal body footprint geometric area is 25.25 m², while the reported custom-area label (120_Pindala) indicates 25.20 m², resulting in a difference of 0.05 m².

### Evidence
- SRC_9d189c949620 | IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'
- SRC_9d189c949620 | IfcSpace #10599 Name='3-1' (GlobalId 2ca_7fVdg1tnEoP7lRg$Lz), Body representation (IfcFacetedBrep), world coordinates | footprint 25.25 m², Z 14.30-17.30 m

## c718ec3d-c8eb-4404-86c9-769685523323

For a 41.2 m² wall, the line 3 Window_to_Wall_Ratio of 30% yields a glazed area of 12.36 m², while the line 4 value of 50% yields 20.60 m², resulting in an increase of 8.24 m² (66.67% relative).

### Evidence
- SRC_e962e3fc4df4 | line 3, column Window_to_Wall_Ratio | Window_to_Wall_Ratio = 30 (%)
- SRC_e962e3fc4df4 | line 4, column Window_to_Wall_Ratio | Window_to_Wall_Ratio = 50 (%)
- SRC_89ab1f7a4441 | sheet ReadMe, cells A21 and D21 | Window_to_Wall_Ratio unit %

## c7c8644a-ae35-4816-99fd-6caeb29b1b22

No, the survey was not flown on 22 November 2019; the LAZ header date 2019-11-22 is a file creation date, while the actual flight occurred between 2019-06-07 and 2019-09-21.

### Evidence
- SRC_9610497c9efb | result.temporal_coverage-from / temporal_coverage-to | coverage ['2019-06-07'] to ['2019-09-21']
- SRC_f0fbee606ae6 | LAS header File Creation Day of Year / Year | file creation date 2019-11-22
- SRC_9610497c9efb | result.notes | The aerial survey was carried out by Bluesky International Ltd.

## c86fc038-81d4-468f-8a56-9febb3f4d6fc

No, the parking object should not be deleted. The metadata indicates a matched=false status with an unmatched_reason of no_containing_building, which means the system found no containing building for this OSM object but the record itself is not absent; verification on the ground or in current OSM data is required before deletion.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/14189463, properties_json (osm_* and other_tags) | tags amenity=bicycle_parking, bicycle_parking=stands, capacity=20, co…
- SRC_37c01579003b | paragraph 3 | Source identity, match metadata, reported heights, envelope coordinat…

## c885caff-f37f-4e74-9ae8-e54d6fe7294b

The decoded coordinates provide an enclosed volume of 582.1 m³ for the complete closed LoD 2.2 solid (roof, wall, and ground faces) of building NL.IMBAG.Pand.0503100000004563.

### Evidence
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid (25 faces), decoded vertices | closed-solid volume 582.1 m³

## c8c2bd93-289e-4b8e-a207-670343edb75c

No, the supplied 2025 collision total cannot be presented as all road incidents across the UK including Northern Ireland and damage-only crashes. The file contains 101,525 distinct collisions reported by 44 police forces, which excludes Northern Ireland and damage-only crashes, and it does not represent every road incident.

### Evidence
- SRC_e2c1af58e0f2 | all rows (collision_index; police_force) | 101,525 collisions, 101,525 distinct IDs, 44 forces
- SRC_4c615a5c9e17 | About this data | personal-injury collisions on public roads, GB, police-reported
- SRC_ec619d0d86cc | paragraph 3 | source population and limits

## c937a180-04c7-4688-99ae-5893afa8fe8e

No, there are no complete Latitude/Longitude pairs available (0 out of 7,683 rows), but there are 7,679 complete projected coordinates (Coord_X/Coord_Y pairs).

### Evidence
- SRC_18ad7d6486a3 | columns Latitude/Longitude, Coord_X/Coord_Y, Coord X/Coord Y | complete Latitude/Longitude pairs 0; complete Coord_X/Coord_Y pairs 7…
- SRC_38ac8a9325e9 | page 2, Dictionnaire des données, field Coord_X | Coord_X: Coordonnée x du point central de l’emplacement
- SRC_38ac8a9325e9 | page 3, Dictionnaire des données, field Longitude | Longitude: Position géographique longitude (WGS 84)
- SRC_38ac8a9325e9 | page 3, Dictionnaire des données, field Latitude | Latitude: Position géographique latitude (WGS 84)
- SRC_38ac8a9325e9 | page 2, fields Coord_X and Coord_Y, Projection | Projection : Québec Modified Transverse Mercator (NAD83) – Québec MTM…

## cb6085a2-4b85-4a7a-aef3-980c635972e8

The "Tree cover" area is 12,757,918 cells, which equals 949.8 km², representing 46.46% of the valid mapped area.

### Evidence
- SRC_a062e48f5968 | band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 10 | Tree cover (10): 12,757,918 cells, 949.79 km²
- SRC_5150452c4fae | features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²

## cba0c12d-9d72-4340-bbbb-0791999a7ef0

No, the empty min_transfer_time for the specific trip pair 02-ALM--73-T5-2212 does not declare a zero-second walking transfer for every connection at Flinders Street, as transfer_type 4 is an in-seat continuation and empty fields are not zero [E1, E2, E3].

### Evidence
- SRC_98d8b66003b6 | from_trip_id=02-ALM--73-T5-2212, to_trip_id=02-BEG--73-T5-3613 | transfer_type=4; min_transfer_time blank
- SRC_acc30d17ad8d | Reading conventions, sentence 7 | A trip-specific type 4 transfer permits an in-seat continuation.
- SRC_98d8b66003b6 | rows with from_stop_id or to_stop_id=11214 | 988 records; 988 blank min_transfer_time
- SRC_acc30d17ad8d | Reading conventions, sentence 8 | Empty numeric fields are not zero.

## cc0f0c5f-c5de-4013-9484-06776912fa48

The mean power value for 16 January 2012 is 391.34 kW; however, the mean energy per quarter-hour row is 97.83 kWh, which is the result of dividing the total energy (9,392.10 kWh) by 96 rows, not by 96 as the colleague calculated.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10…
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## cd09af7f-4610-459d-9c99-324121cba342

No, 1.4 m is the diameter at breast height, not the tree's height, as the documentation explicitly defines DHP as the diameter measured 1.4 m above the ground level.

### Evidence
- SRC_38ac8a9325e9 | page 2, Dictionnaire des données, field DHP | DHP: Mesure du Diamètre du tronc d’un arbre à la Hauteur de la Poitri…

## cd0ab38e-7bf4-4b2b-87c2-1e4c4392ed4f

No, the comparison does not isolate the causal effect of installing renewables. The FACTS indicate that while the mean EUI for Renewable_Energy_Usage=Yes (186.68 kWh/(m2*year)) is lower than for No (266.23 kWh/(m2*year)), the difference of 79.55 kWh/(m2*year) mixes effects because the two groups differ significantly in other inputs such as Building Orientation, Roof Insulation U-Value, and Air Change Rate. As stated in SOURCE NOTES, the study uses physics-based simulations without building identifiers or metered fields, meaning the results represent descriptive comparisons of simulated configurations rather than an isolated causal estimate.

### Evidence
- SRC_e962e3fc4df4 | columns Renewable_Energy_Usage, Energy_Use_Intensity, filter Weather_File = Historical, lines 2-812,637 | No: n=160,446, mean 266.23; Yes: n=248,224, mean 186.68
- SRC_63cc71defad6 | sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus…

## cd37a3a8-824a-4e72-8d72-7c329b68a6e6

Each of the 4 independent hose carts would receive 500.00 feet (152.400 metres) of hose.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes
- SRC_6bc0da1d4d44 | sentences 6, 9 | hose exercise is hypothetical; 1 ft = 0.3048 m
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid

## cd9a942f-200a-401b-b758-1199c1f0159f

No, the notes do not literally state that 96 readings per day applies to every date label in the file; only 1460 of the 1462 date labels have exactly 96 rows, with exceptions for 2011-01-01 (95 rows) and 2015-01-01 (1 row). The file starts at 2011-01-01 00:15:00, so the first date label lacks the 00:00:00 timestamp, and the final row 2015-01-01 00:00:00 closes the last quarter-hour of the previous day. Additionally, the publisher's convention requires dividing power values in kW by 4 to obtain energy in kWh.

### Evidence
- SRC_c895480d4a54 | column timestamp, rows grouped by date label | 1460 of 1462 date labels have 96 rows
- SRC_c895480d4a54 | column timestamp, lines 2 and 140257 | first 2011-01-01 00:15:00, last 2015-01-01 00:00:00
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## cdfaa432-cabe-4caa-b8ae-76bc16a9ef19

There are 13 total location records within 100 metres of Flagstaff platform 1, of which 5 are stop/platform-coded. After collapsing those stop/platform rows by parent_station, only 1 station key remains: vic:rail:FGS.

### Evidence
- SRC_9d999a4195e2 | stop_lat/stop_lon of all rows within 100 m of stop_id=10920 | 13 records within 100 m; 5 stop/platform; 1 station keys
- SRC_acc30d17ad8d | Study assumptions, sentence 5 | Use WGS84 geodesic point distances for radius/nearest queries.
- SRC_acc30d17ad8d | Reading conventions, sentence 4 | Location types 0/blank,1,2,3 mean stop/platform,station,entrance,gene…

## ce6bdea1-87d3-4dc1-a773-3396a8583816

For a screening-only map, 12,985 cells contain both teaching-grid values, and 974 of those cells (7.50% of the total) have a maximum eligible Z minus minimum class-2 Z difference of at least 30 US survey feet.

### Evidence
- SRC_ab27302fdbf5 | band 1, all 452 x 452 cells (NaN = no value) | maximum eligible Z per cell, ftUS
- SRC_eef2ede17e57 | band 1, all 452 x 452 cells (NaN = no value) | minimum eligible class-2 Z per cell, ftUS
- SRC_736da2a3bcf3 | paragraph 'Teaching grids' | Subtraction uses only jointly valid cells.

## cea935a4-3a8d-44ad-b69e-ab35ab12b091

No, the supplied catalogue variable definitions do not establish that Y1 and Y2 are annual kWh per square metre. The Metadata.json variable definitions assign units = null for Y1 and Y2, and the source descriptions identify them only as 'Heating Load' and 'Cooling Load' without specifying any physical energy or area unit. The catalogue does not establish kWh per square metre per year (or any other unit).

### Evidence
- SRC_584fe4da9221 | data.variables[*].units | units null for X1, X2, X3, X4, X5, X6, X7, X8, Y1, Y2
- SRC_ef090e9a42da | paragraph 2 | no compass legend or physical energy/area unit to be added

## cee8c4bd-44aa-43ca-8532-9a12d44e760b

The service remaining is UY (Mon, 20261113-20261231) with 1,992 trips, after removing T5_2 on 20261228.

### Evidence
- SRC_a499bf6a5ce6 | service_id=T5_2, date=20261228 | exception_type=2
- SRC_26d049dc8687 | service_id in ['UY'] | 1,992 trips active on 20261228

## cefa5fad-9554-4632-8649-9349c1359585

The markers for buildings 9WPKDNWAN51G and SDDFJ7GK1S2X are 23.79 meters apart, and their footprints overlap by 0.00 m² (0.00%).

### Evidence
- SRC_c49f7085fa41 | [rnb_id=9WPKDNWAN51G].point and [rnb_id=SDDFJ7GK1S2X].point | marker distance 23.79 m
- SRC_19befa46a111 | feature id=9WPKDNWAN51G and id=SDDFJ7GK1S2X, geometry | geometry gap 16.64 m, overlap 0.00 m²
- SRC_c49f7085fa41 | addresses[id=59350_9427_00059] in [rnb_id=9WPKDNWAN51G], [rnb_id=SDDFJ7GK1S2X] | 59350_9427_00059 (59 Rue de la Drève) linked to 9WPKDNWAN51G, SDDFJ7G…
- SRC_e0d7a21e2e5b | paragraph 3 | addresses contains known links, with id, optional ban_id, source, str…

## cf900a74-9cb5-4fb4-86ef-812b8c1f32fc

The native GeoJSON coordinates use the projected CRS EPSG:25833 (ETRS89 / UTM zone 33N), so you must transform them to WGS84 (EPSG:4326) for plotting. For tree 00008100_0014f10e, plot longitude 13.407758 and latitude 52.521232.

### Evidence
- SRC_532eef0afda1 | features[id=anlagenbaeume.00008100_0014f10e].geometry.coordinates | 00008100_0014f10e: [391969.38079996, 5820205.05289967]
- SRC_532eef0afda1 | top-level crs.properties.name | crs = urn:ogc:def:crs:EPSG::25833

## d04f0ac0-82ea-4bff-9434-c49fe2572435

No, the office building was not completed in 2016. The recorded completion date is May 23, 2002, whereas the dates appearing in the export are construction/processing dates (creation_date: 2016-05-23 and integration_date: 2016-10-28).

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: valmistunut, creation_date, integration_date, rakennuksen_tila | valmistunut=2002-05-23, creation_date=2016-05-23, integration_date=20…
- SRC_37c01579003b | paragraph 3 | Source identity, match metadata, reported heights, envelope coordinat…

## d05d2011-49c7-4da1-8e38-6276bd84fdfb

Samburu, Mandera, and West Pokot counties join the list, bringing the total from 8 to 11 counties.

### Evidence
- SRC_4a8d9f329087 | page 12, section 'Results' | 8 counties >2 h, vehicle only

## d1fcb9ea-5f9e-4d45-bd19-5fbc4314e86d

No, you cannot count every cell in the rectangle for the municipal total because the rectangle overstates the actual municipal total by 159.81% (adding 3,908.5 km² of non-city cells) [E1, E2]. Additionally, the source data must use native pixels selected by Rasterio/GDAL with `all_touched=False` to correctly define the area.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 34,324,760 cells inside boundary vs 89,202,834 in the rectangle
- SRC_1c7414e9a264 | TIFF tag DERIVATION | rectangular crop; municipal mask not applied to the stored crop
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## d223b33d-8094-4d71-b5e2-be018599dc4f

Yes, you can keep only route_type=400 to remove replacement buses, but 17 records would slip through because there are 17 replacement-bus routes with route_type 400.

### Evidence
- SRC_e461db035eba | rows with route_short_name=Replacement Bus (route_id suffix -R) | 17 replacement-bus routes, route_type 400
- SRC_e461db035eba | column route_type, all rows | route_type 400: 34 rows

## d27370df-bd30-4577-89ee-eb86fd0487f0

No, the stored age is not the actual date each tree was measured. While 1,200 records show that the recorded standalter matches 2026 minus the pflanzjahr, this agreement does not confirm the measurement date, as the schema contains no survey or measurement date field, and the only dates present are export timestamps.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, pflanzjahr and standalter | standalter vs 2026 - pflanzjahr
- SRC_3b4b65dd8e3d | all 395 wfs:member features, pflanzjahr and standalter | standalter vs 2026 - pflanzjahr
- SRC_bcdbe3f3adae | xsd:element name=standalter, xsd:documentation | standalter = Standalter (age at site), no date field

## d28c224c-5098-4b3d-9107-6f960522aa9e

No. The last hourly row shows a windspeed of 0.1343, and while the documents state this value is divided by 67 to obtain 8.9981 (rounded to 9.00), neither the Readme nor the metadata specifies that the original physical unit is metres per second, so that unit cannot be established.

### Evidence
- SRC_486d9b9703eb | section Dataset characteristics, field windspeed | windspeed: Normalized wind speed. The values are divided to 67 (max)
- SRC_2b60cf6d4341 | data.variables[name=windspeed].description | windspeed: Normalized wind speed. The values are divided to 67 (max)
- SRC_9653e8986c3b | instant=17379 (last row), windspeed | windspeed = 0.1343
- SRC_2b60cf6d4341 | data.variables[name=windspeed].units | units = null

## d2df0ea3-2a39-4e34-b892-ca54cdd0a6ff

No, we have not found twice as many trees in 3D. The service reports 300,258 3D features while only 150,129 inventory points exist, but each inventory tree is modeled as two 3D parts (trunk and crown), meaning the 3D feature count is double the tree count, not the other way around. Additionally, the supplied 3D view contains only 200 trunk features because it is a bounded subset, not the full service.

### Evidence
- SRC_48dbc4d94819 | wfs:FeatureCollection@numberOfFeatures | service hits count numberOfFeatures=300258 (bauminventar_3d)
- SRC_2af3e1e5670c | FeatureCollection features (count) | 150,129 inventory records
- SRC_3f651df50a11 | properties.baumteil (value counts) | Stamm 200
- SRC_9695810b87c3 | result.sszBemerkungen, sentence 'Diese Geometrie wird in den Stamm ...' | 3D processing splits a standard tree geometry into trunk (Stamm) and…
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'Do not extrapolate a supplied view ...' | Supplied CAD and 3D views are bounded subsets; do not extrapolate a v…

## d3f45957-5a8b-4fbe-a92d-c04cee8629ac

February 2024 has the biggest published climate correction in magnitude, with a signed figure of +7,792 GWh.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, mois_annee=2024-02-01, columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf | February 2024: correction +7,792 GWh (raw 27,993, corrected 35,785)
- SRC_caab194617f5 | page 3 | corrected = observed + correction

## d400e19a-95e2-4bb3-9b56-f1ab53b17d94

Based on the provided JRC PVGIS Status Report 2024, the 30 km seaward distance falls inside the stated 25 km coastal extension, while the 10 km seaward distance falls inside it.

### Evidence
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence '— Data availability is extended to cover ...' | 5.3 data availability extended 25 km outside the coastline
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'To stay relevant with the proposals to ...' | ...the proposals to deploy floating PV technology offshore in the fut…
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'The generated datasets for PVGIS 5.3 were ...' | ...asets for PVGIS 5.3 were validated against ground measurements and…

## d52e8a63-fdd4-458c-b672-162f4b3f2b4b

No, the number of rows does not retain the same value. The "Height > 0" condition retains 16139 rows, while the "Act_height > 0" condition retains 15876 rows, resulting in a difference of 263 rows.

### Evidence
- SRC_3670aa7c7878 | Height > 0; Act_height > 0 | Height>0 16139; Act_height>0 15876

## d63c8f87-d07d-4ab4-b7e5-b04cddfe938f

For the same northern extract, Built-up is 46.46% of the total mapped area (excluding water), calculated as 18.71% of the valid mapped area (2,044.2 km²) minus 46.46% of the valid mapped area (949.8 km²).

### Evidence
- SRC_a062e48f5968 | band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 10 | Tree cover (10): 12,757,918 cells, 949.79 km²
- SRC_a062e48f5968 | band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 50 | Built-up (50): 5,138,378 cells, 382.37 km²
- SRC_5150452c4fae | features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²
- SRC_a062e48f5968 | raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011

## d649ef35-58ef-4115-b2e7-40e86462cf5d

No, the 395 fid values occurring in both files do not identify the same trees because the GeoPackage layers use different fid ranges (1–838 for the park layer and 1–395 for the street layer), meaning each fid represents a unique row identifier rather than a tree key.

### Evidence
- SRC_9f709e2c940e | table anlagenbaeume, columns fid and gisid | fid 1..838 (838 rows)
- SRC_9ca54b6f58c8 | table strassenbaeume, columns fid and gisid | fid 1..395 (395 rows)
- SRC_19438b79f2d9 | paragraph 3 | Local viewer or export row numbers are not automatically cross-file r…

## d649ff0a-ec75-45ff-9289-47d00b2f7c4c

No, you cannot display the 2019 and 2024 gas figures with the same long decimal precision because the publication rounds consumption values to the nearest 100 kWh for 2019 (13,300 kWh) while retaining full precision for 2024 (11,191.38595410471 kWh), and the source notes explicitly state that rounding rules change over time, specifically noting that 2019 figures were rounded to the nearest 100 kWh while 2024 figures are provided with higher precision.

### Evidence
- SRC_7b50b79b250d | sheet Cover sheet, cell A25 | Consumption values are provided in kWh. Consumption values up to 2019…
- SRC_7b50b79b250d | sheet Table_5, cell Y22 | 2019 all-dwellings mean gas stored 13300
- SRC_7b50b79b250d | sheet Table_5, cell Y27 | 2024 all-dwellings mean gas stored 11191.38595410471
- SRC_7b50b79b250d | sheet Cover sheet, cell A26 | Sample sizes up to 2019 have been rounded to the nearest 10 and are p…

## d786546b-73ee-4896-a77c-05cfed583358

The OsmVegetation inventory does not represent a count of individual trees because 1246 way records and 18 relation records exist, whereas only 0 OsmVegetation node records are present (with 5161 OsmFurniture nodes containing the actual tree data).

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmVegetation, grouped by properties_json.osm_type | 1264 OsmVegetation records: way 1246, relation 18
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmVegetation, properties_json osm_natural/osm_landuse/osm_leisure | scrub 856, forest 196, park 103, wood 67
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmFurniture, properties_json.osm_natural=tree | 5161 natural=tree nodes
- SRC_fe6123dfaea6 | paragraph 6 | Challenge adaptation: the supplied SQLite file is a projection of the…

## d808f079-7d42-4e95-ba5e-810bbf1ee935

For the 2018/2019 period, 714.83 GWh of purchased energy was not sold, representing a loss of 6.48% of total energy purchased.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells F42, D42 and H42 | 2018/2019: purchased, sold, published loss 6.48%
- SRC_fc4cf6b1c950 | page 1, entry 'Percent loss (%)' | definition of 'Percent loss (%)'

## d8839dcf-cf61-4820-9ad6-b87c0b1d816e

No, the value is not a six-figure load; it represents an average power of 158.01 kW measured at 2011-01-01 00:15:00, with energy calculated as 39.50 kWh.

### Evidence
- SRC_c895480d4a54 | column MT_162, timestamp 2011-01-01 00:15:00 (line 2) | MT_162 = 158,006362672322 (decimal comma) = 158.006363 kW
- SRC_320634154ffe | data.variable_info | semicolon-separated; values are kW floats
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## d8a4bdae-c519-464c-a460-d65218c68567

The approach pavement (1.60 m) passes the critical requirement for wide pavement (CA.4, at least 1.50 m), the step-free crossing distance (90 m) passes the critical requirement for access distance less than 100 m (CA.5, less than 100 m), but the shelter entrance width (0.85 m) fails the critical requirement for minimum step access (CS.3, at least 0.90 m).

### Evidence
- SRC_4007ccef1d66 | page 10, section 'Critical requirements' | CA.4: at least 1.50 m
- SRC_4007ccef1d66 | page 8, Table 3, requirement CA.5 | CA.5: less than 100 m
- SRC_4007ccef1d66 | page 8, Table 3, requirement CS.3 | CS.3: at least 0.90 m
- SRC_4007ccef1d66 | page 8, Table 3, requirement CA.4 | CA.4 (critical, access to stop): Wide enough pavement

## d91eaaf6-a65d-4245-a5eb-92e0f1b0bdde

At least one of the two trees covers 570.88 square meters of ground.

### Evidence
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0029b9f2, kronedurch and gml:pos | 00008100_0029b9f2: kronedurch 22.0 m, point
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0029b9f6, kronedurch and gml:pos | 00008100_0029b9f6: kronedurch 22.0 m, point
- SRC_19438b79f2d9 | paragraph 3 | Question-defined circles and survey rules are explicit hypothetical c…

## d9a580f4-d7dd-480e-b48c-c941165ef1cf

No, the borough codes for LaSalle (13) and Saint-Laurent (27) are not present in the consolidated CSV; the current.csv file contains 13 codes (1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 24, 25) and 0 rows for ARROND = 13 or ARROND_NOM = 'LaSalle', while coverage.csv lists them as included in the unified file.

### Evidence
- SRC_0de361fa3c73 | column ARROND, distinct values | 13 codes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 24, 25
- SRC_38ac8a9325e9 | page 1, Unité géographique list | Saint-Laurent (27)
- SRC_0de361fa3c73 | column ARROND = 27 / ARROND_NOM = Saint-Laurent | 0 rows with ARROND 27
- SRC_0de361fa3c73 | column ARROND = 13 / ARROND_NOM = LaSalle | 0 rows with ARROND 13
- SRC_802b7f615d88 | row Numéro=27 (Saint-Laurent) | oui; oui; Système de la Ville GDV; oui; MAJ bi-mensuelle

## da72f4f8-abdc-4e6a-9c30-c346b7f60e41

The North quay study has 19,654.38 m² (19,654.375 m² exact) and 24.17% of the 81,307.13 m² selected raster support with a raw height difference of at least 6 m.

### Evidence
- SRC_157f7bbe36d1 | feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700
- SRC_6341327af7f5 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | North quay study: 314,470 of 1,300,914 selected pixels >= 6 m
- SRC_d6fbb6c886a0 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study

## da7eabdb-9533-4cca-8234-a28f4f4997bf

No, you cannot label these grids as official USGS terrain and surface products, nor can their difference be used as an individual-tree height inventory. The files explicitly identify themselves as "Organiser teaching aggregate, not an official USGS DEM/DSM" with an interpolation of "none," and they only store the lowest eligible elevation class (which may be a building or water) and the highest, rather than individual tree heights. Furthermore, the data is aggregated by 10-foot cells, and no individual trees were segmented, meaning the difference between the highest and lowest classes in any cell does not represent a tree's height.

### Evidence
- SRC_736da2a3bcf3 | paragraph 'Teaching grids' | These organiser-made grids are not official USGS DEM/DSM products, tr…
- SRC_ab27302fdbf5 | GeoTIFF metadata tags (derivative, interpolation) | derivative: Organiser teaching aggregate, not an official USGS DEM/DS…
- SRC_ba4d4f7707e8 | idinfo/descript/abstract | Derived products include: Intensity Imagery, Hydro-flattened Bare Ear…

## dab8e25e-5ac1-4d8a-9c83-cce908ed0339

The nearest other register entry to WD-10651 is WD-10650, located 4.93 meters away.

### Evidence
- SRC_6d18ee871a91 | properties.baumnummer=WD-10650 (feature baumkataster_baumstandorte.29112) | nearest other record, 4.93 m away
- SRC_6d18ee871a91 | properties.baumnummer=WD-10651 (feature baumkataster_baumstandorte.28267) | anchor lon/lat 8.516043, 47.346903
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'For hypothetical planar distance/area questions, transform ...' | Transform lon/lat to EPSG:2056 with x/y order and use Euclidean metres

## dbfb57b5-9b07-4db2-a74f-782ef565445e

Room 3-1's body has a minimum Z coordinate of 14.30 metres and a maximum Z coordinate of 17.30 metres, with a vertical span of 3.00 metres.

### Evidence
- SRC_9d189c949620 | IfcSpace #10599 Name='3-1' (GlobalId 2ca_7fVdg1tnEoP7lRg$Lz), Body representation (IfcFacetedBrep), world coordinates | footprint 25.25 m², Z 14.30-17.30 m
- SRC_9d189c949620 | IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'

## dc0d0f68-8574-4db3-8abc-3d00abe65431

No, you cannot treat either entry as a promise that both sides of the street are shown there. The asterisk indicates that only one side of the street is depicted on the sheet, and neither entry alone guarantees the other side is included. Additionally, the provided packet only contains sheets 1 and 2, meaning sheet 3 is not supplied.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, INDEX, entry 'Fourth' | Fourth: sheet 2 and *3
- SRC_78ae4e9d8616 | sheet 1, INDEX, footnote below the columns | * only one side of Street shown
- SRC_6bc0da1d4d44 | sentence 5 | OCR is an imperfect aid

## dd3d19ec-456f-441c-b097-b428b9d82180

There are 1,029 DCC records with no Height value, which represents 6.45% of the total 15,962 records.

### Evidence
- SRC_a9426f7d7b10 | Height is null | 1029 of 15962 records have no Height value

## dddf2c7b-42f8-4e51-86ea-b083553083a8

We can use 14,933 records with a supplied height band, but the lower-edge mean is 8.98 m; the top band "Over 25m" (209 records) is open-ended, so neither a finite upper bound nor an exact observed mean can be computed.

### Evidence
- SRC_a9426f7d7b10 | Height (non-null bands) | 14933 records with a band; lower-edge mean 8.98 m
- SRC_36c9e32d5795 | paragraph 3 | This is a conservative band-bound calculation, not midpoint imputatio…

## de08df4b-65a6-42ac-a35f-55b7b7cae391

Among the 57 green-space users, 37 people went at least once a week, representing 64.91% of the total group.

### Evidence
- SRC_f2859e17ab7b | page 8, Table 3, block 'Frequency of green space use' | Frequency of green space use (n = 57): Daily 8, 1x/Week 14, 2-3x/Week…

## de16b9dc-cf59-4338-9a34-6a763a01d802

The single whole-number count consistent with both percentages is 297, derived from 297 out of 431 total stops assessed for critical requirements (yielding 68.91%) and 297 out of 405 fully reviewed stops (yielding 73.33%).

### Evidence
- SRC_4007ccef1d66 | page 9, section 'Results' | Of these, 26 lacked any form of identification, such as shelters, sig…
- SRC_4007ccef1d66 | page 9, section 'Critical requirements' | 68.91% of the bus stops meet all critical requirements for access to…
- SRC_4007ccef1d66 | page 10, section 'Critical requirements' | Regarding the critical stop requirements (CS), at the time of the stu…
- SRC_4007ccef1d66 | page 16, section 'Discussion' | Non-critical requirements are not fully met at any bus stop.

## deb66739-7394-48be-8abe-3f1b1c262f55

No, the maximum kVA was not exactly unchanged; the 1997/1998 value of 1,585,060 kVA represents a decrease of 62 kVA from the 1996/1997 value of 1,585,122 kVA.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells B20, B21 and C21 | max kVA 1996/1997 1,585,122, 1997/1998 1,585,060; growth cell 0.0
- SRC_fc4cf6b1c950 | page 1, entry 'Maximum kVA' | definition of 'Maximum kVA'

## ded0a7ba-148b-419e-92e7-e599850b1da1

No, you should not describe the building as both; the CityGML attribute (source 1) lists 6 storeys, while the OSM enrichment value (source 2) lists 7 storeys. The OSM value is derived from a shared relationship and does not necessarily apply to this specific building record.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: kerroksia, osm_building_levels | kerroksia=6.0, osm_building_levels=7
- SRC_022c9f4ad7d0 | table edges, relationship_type=ENRICHED_BY, end_node_id of osm:relation/4126 | osm:relation/4126 is linked from 3 Building records

## df8a0d48-bb57-404e-9085-c1d51c255fac

There are 838 distinct registered trees in the park layer and 395 distinct registered trees in the street layer, totaling 1,233 distinct trees; counting all three downloads would result in 3,699 records due to shared gisid identifiers.

### Evidence
- SRC_05a9394d05c7 | @numberReturned and wfs:member gisid | 838 anlagenbaeume features
- SRC_3b4b65dd8e3d | @numberReturned and wfs:member gisid | 395 strassenbaeume features
- SRC_19438b79f2d9 | paragraph 2 | They are multiple representations, not additional sampled trees.

## e09a874e-c818-4cb0-943d-6c846c52a218

The Historical weather file contains 408,670 rows, while the 2030 file contains 403,966 rows, representing a total of 812,636 rows. No meter readings exist for either dataset because the files are simulation inputs, not actual measurements; the 2030 label refers to a future-climate scenario, not a specific year of recorded data.

### Evidence
- SRC_e962e3fc4df4 | column Weather_File (B), lines 2-812,637 | Historical: 408,670 rows; 2030: 403,966 rows
- SRC_89ab1f7a4441 | sheet ReadMe, cells B3 and E3 | Weather_File: Contains climate data used for simulating the building'…

## e0f35594-ee5d-485d-af88-bfa9d10ac27a

The 36-second return time understates the correct modelled return by 126 seconds.

### Evidence
- SRC_4777e72e4288 | pathway_id 11229_vic:rail:BON_EN3_walkway_0 | 11229 -> vic:rail:BON_EN3 legs total 36 s
- SRC_4777e72e4288 | pathway_id vic:rail:BON_BR1_vic:rail:BON_EN3_walkway_1, vic:rail:BON_BR1_vic:rail:BON_LI2_walkway_1, vic:rail:BON_LI2_11229_elevator_1 | vic:rail:BON_EN3 -> 11229 legs total 162 s
- SRC_acc30d17ad8d | Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native…
- SRC_acc30d17ad8d | Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## e107d082-c482-4299-b54b-fccd7273f6ba

There are 41 populated period records (rows 2-42) with first period label 1978/1979 and last period label 2018/2019. The sheet's recorded used range is A1:P53, so rows 43-53 and any columns after K lie inside the range but hold no values. The electricity sheet 'Sheet1' has 41 populated period records (rows 2-42 under the header in row 1, columns A-K); first period label 1978/1979, last period label 2018/2019.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells A2 and A42 | period labels 1978/1979 (row 2) to 2018/2019 (row 42)

## e14504f8-a74a-416f-92a4-11452a9b7ae4

For the hypothetical pixel, the paper's method calculates an NDVI of 0.400 using the formula (band 5 - band 4) / (band 5 + band 4) with inputs of 0.42 and 0.18. No, you would not use the same band numbers for the Landsat 7 image because the paper specifies that for Landsat 7, the NIR range is band 4 and the red range is band 3, whereas for Landsat 8, the NIR range is band 5 and the red range is band 4.

### Evidence
- SRC_f2859e17ab7b | page 5, section 'Generation of Normalized Difference Vegetation Index (NDVI) maps' | L7 NIR=b4 red=b3; L8 NIR=b5 red=b4

## e19d4f2f-f0bc-40c2-a14d-536a6180af31

The 2011 column has 4 populated months (March, April, May, June) with a sum of 1,760,368, while the 2010 column has 12 populated months with a sum of 5,785,469. Because the 2011 column is a partial year, its sum cannot be reported as a full-year reduction against 2010; only the same months can be compared.

### Evidence
- SRC_1ca120860499 | column 2011, rows January-December (lines 2-13) | 2011: 4 populated months, sum 1,760,368
- SRC_1ca120860499 | column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469
- SRC_1ca120860499 | row Totals (line 14), column 2010 | 2010 Totals = 5,785,469
- SRC_1ca120860499 | row Totals (line 14), column 2011 | 2011 Totals = blank
- SRC_1ca120860499 | column 2011, rows January-April (lines 2-5) | January-April 2011 subtotal = 1,760,368

## e1ade73c-f653-4521-9d30-ae5749ab6a93

No, the change in the heating-plus-electricity annualised proxy from 12,406,111.82 kWh in 2022 to 11,628,099.34 kWh in 2025 (-6.27%) cannot demonstrate a retrofit saving because the certificate snapshots only show changes in reported intensities and do not confirm that any works were carried out or that a retrofit was implemented. The sources state that a fall in these values represents a change in certificate-reported values rather than a measured or demonstrated retrofit effect, and the provided data contains no record of intervention dates, metering, or weather/occupancy normalisation.

### Evidence
- SRC_7001d790487c | Building=Civic Offices (line 2), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Civic Offices 2022: E1, 40,862 m², heat 92.67, elec 210.94
- SRC_cbb06cd08102 | Building=Civic Offices (line 2), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Civic Offices 2025: E1, 40,862 m², heat 83.13, elec 201.44
- SRC_965feae5515b | paragraph 2 | A hypothetical 10% cut is 0.10 times the annualised electricity proxy…

## e321b7aa-0731-4147-a121-e851c3f1ed78

No, the supplied DCC rows do not have a per-record observation date that would confirm their condition in November 2026, and the portal's file-update date of 2024-04-30 cannot stand in for that.

### Evidence
- SRC_9478c20ac637 | result.issued, result.metadata_modified, result['Date Range'], resources[0].last_modified | issued 2024-04-30; Date Range 2024
- SRC_a9426f7d7b10 | record keys (all records) | no date field: _id, ID, Age, Condition, Proximity, BuildingNumber, St…
- SRC_446335db0716 | paragraph 3 | Metadata resource/update dates are not per-tree observation dates.
- SRC_36c9e32d5795 | paragraph 1 | They are complete selected historic inventory resources, not an asser…

## e356b57c-4639-449c-a732-ed80bd5cb6c8

The 2021 classification defines non-crop vegetation as 320.0 km² of tree cover, 405.8 km² of shrubland, 2.6 km² of herbaceous wetland, and 0.0 km² of mangroves and moss/lichen, totaling 728.4 km² which represents 29.78% of the valid mapped area.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10, 20, 90, 95, 100 | group of 5 classes: 10,218,413 cells, 728.4 km²
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## e386822f-1c08-4bb0-b126-f212ba20aa83

The point-record density of 24.05 records per m² over the 1,000,000 m² tile does not prove the publisher's nominal 16 ppm specification is wrong. While the density is higher, the 16 ppm figure represents the nominal capture specification for the entire survey, which inherently includes multiple returns per pulse, noise records, and overlapping flight strips, making a higher density in a single tile expected and not a test of the specification.

### Evidence
- SRC_9610497c9efb | result.notes | The point cloud data was captured at 16 points per square metre (ppm)…
- SRC_f0fbee606ae6 | LAS header number of point records and number of points by return | 24,049,593 records; 23,025,208 first returns

## e3e2463b-4ce6-4e60-9577-922d07329f5a

The total measurable footprint area excluding holes is 17,085.10 m², which equals 1.70851 hectares.

### Evidence
- SRC_19befa46a111 | geometry of all Polygon/MultiPolygon features | 98 polygon footprints, total 17,085.10 m²
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m²

## e4482190-43fb-48bb-9a7b-7d239e295bc4

One teaching-grid cell covers 9.29 m². Treating it as 10 m x 10 m would result in an area of 100.00 m², which is 90.71 m² (or 976.39%) larger than the actual area.

### Evidence
- SRC_ab27302fdbf5 | GeoTIFF transform (pixel size) and CRS unit | cell 10 x 10 in US survey foot
- SRC_736da2a3bcf3 | paragraph 'Teaching grids' | In each10-US-survey-foot cell, minimum grid stores the lowest eligibl…

## e49b1535-c05f-4a3f-8406-2cf9f02ebebb

No, the built-up area cannot be used as the available roof area for a solar programme because it measures land-cover including roads and buildings, not roof geometry or orientation. The mapped built-up figure is 7,391,654 cells covering 526.32 km², which is constructed ground surface rather than usable roof area. This figure should be used only as a starting context number, as the files hold no building footprints, roof geometry, or orientation data.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 50 | Built-up (50): 7,391,654 cells, 526.32 km²
- SRC_c0bd49744fb1 | section 2 (Classification values) | Built-up includes buildings, roads and other constructed surfaces; ur…

## e55936f2-2a19-4bb9-8b3b-98dd0e9406dd

The January through April 2010 subtotal was 1,888,208, while the January through April 2011 subtotal was 1,760,368, representing a decrease of 127,840 (6.77%) relative to 2010.

### Evidence
- SRC_1ca120860499 | column 2011, rows January-December (lines 2-13) | 2011: 4 populated months, sum 1,760,368
- SRC_1ca120860499 | column 2010, rows January-April (lines 2-5) | January-April 2010 subtotal = 1,888,208
- SRC_1ca120860499 | column 2011, rows January-April (lines 2-5) | January-April 2011 subtotal = 1,760,368
- SRC_1ca120860499 | row Totals (line 14), column 2011 | 2011 Totals = blank
- SRC_1ca120860499 | column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469

## e55bfe8f-0e84-4b72-8b15-97cd53d43fd1

No, the 'Unbekannte Qualität' label does not justify treating all registered locations as accurately surveyed points because 4,162 out of 81,142 records (5.13%) have an unknown quality, meaning their positional accuracy is not known, unlike the 29,510 'Eingemessen' locations which have a known accuracy of less than 30 cm.

### Evidence
- SRC_6d18ee871a91 | properties.genauigkeit='Unbekannte Qualität' | 4,162 records 'Unbekannte Qualität'
- SRC_6d18ee871a91 | properties.genauigkeit (value counts) | Bildschirmeingabe 46654, Eingemessen 29510, Unbekannte Qualität 4162
- SRC_a906ac21f742 | result.sszBemerkungen, sentence 'Die Standortgenauigkeit des Stammmittelpunktes beträgt <1cm ...' | Positional accuracy of the trunk centre for tachymetric points
- SRC_a906ac21f742 | result.sszBemerkungen, sentence 'Seit 2001 erfolgt die Vermessung der ...' | Since 2001 tree positions are surveyed tachymetrically
- SRC_a906ac21f742 | result.sszBemerkungen, sentence 'Private Bäume und Bäume in Grünanlagen ...' | Private trees and trees in green spaces are mostly captured less prec…

## e626d735-baf0-448a-bad5-392285853893

No; the reported figure is 13,275.22 kWh per customer account (13.28 MWh), but this cannot be presented as average household electricity use because the dataset includes all eThekwini Municipality customers (including non-residential accounts), and there is no record of a residential energy split.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells D42 and K42 | 2018/2019: sold 10,316,741,850.16 kWh, 777,143 customers
- SRC_fc4cf6b1c950 | page 1, entry 'Number of customers' | definition of 'Number of customers'
- SRC_e7bcea2ef31f | notes (dataset description) | distributes power to all types of users

## e634b339-4a59-4f8f-ba04-4cad27abf78b

The aligned maps do not show any Cape Town cells moving from Tree cover to Built-up because the 2020 V1.0.0 edition (202,172 cells) and the 2021 V2.0.0 edition (202,172 cells) are identical in their valid cell counts and spatial grid, meaning no actual land-cover conversion occurred.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2021 V2.0.0 edition, valid cells inside the boundary
- SRC_07b71d116ce1 | derivations[key=cape_town_2020].window | col_off 3686, row_off 5655, 8379x10646
- SRC_07b71d116ce1 | derivations[key=cape_town_2021].window | col_off 3686, row_off 5655, 8379x10646
- SRC_c0bd49744fb1 | section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, s…

## e65bfa59-eb8c-4f35-9f86-dabdbe1c5e08

No, the percentage of CG81TDJ17AXG that lies on parcel 59350000MP0409 is 97.72%, but this does not tell us what percentage of the parcel is built on.

### Evidence
- SRC_73c107c36dd2 | [rnb_id=CG81TDJ17AXG].plots | 4 plots; largest 59350000MP0409 ratio 0.9772
- SRC_73c107c36dd2 | [rnb_id=CG81TDJ17AXG].plots[id=59350000MP0409].bdg_cover_ratio | bdg_cover_ratio = 0.9771725492677168

## e6b6f2b8-ab2e-44e1-b565-65613353a331

No, there are 0 day-of-week mismatches across the 101,525 collision records for Great Britain in 2025.

### Evidence
- SRC_e2c1af58e0f2 | date and day_of_week (all rows) | 0 mismatches of 101,525
- SRC_e2c1af58e0f2 | all rows (collision_index) | 101,525 collision records, 2025
- SRC_f52a2b9b119f | sheet 2024_code_list, rows 73-79 (day_of_week) | 1 = Sunday ... 7 = Saturday
- SRC_f52a2b9b119f | sheet 2024_code_list, row 72 (collision date) | date format (DD/MM/YYYY)

## e6b7d302-4e3e-4d09-b719-61467e4d4a99

Yes, you should start with the current register because it is the active source with a dateLastUpdated of 30.08.2026, whereas the derived inventory data has an older datenstand range of 2021-07-06 to 2022-12-15 and its primary goal is not to replace the register.

### Evidence
- SRC_2af3e1e5670c | properties.datenstand (min and max) | datenstand 2021-07-06 08:50 to 2022-12-15 15:57
- SRC_a906ac21f742 | result.dateLastUpdated / updateInterval / timeRange | register updated 30.08.2026, woechentlich
- SRC_6d18ee871a91 | properties.pflanzjahr >= 2022 | 9,065 register records planted 2022 or later
- SRC_9695810b87c3 | result.notes, sentence 'Das Ziel ist nicht die Ablösung ...' | Inventory goal: not to replace the register but a further-developed d…

## e6c6b765-b2f8-4f8c-98e7-81d848e73596

There are 4 records where the native planting-year field is null but a stored age exists, totaling 33 records with no planting year, 0 with a null planting year but a stored age, and 29 with no stored age. No, the presence of a stored age does not make the native planting-year field known because the stored age does not fill the null planting-year field.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, pflanzjahr and standalter null (element absent) | 33 null pflanzjahr, 29 null standalter
- SRC_3b4b65dd8e3d | all 395 wfs:member features, pflanzjahr and standalter null (element absent) | 0 null pflanzjahr, 0 null standalter
- SRC_19438b79f2d9 | paragraph 3 | Do not silently fill nulls or reinterpret zero measurements as a remo…

## e6e3b713-90db-4343-87a0-9943d2766acc

No, you cannot report the summed area of the 200 features as the city's total canopy cover because the crown drawing's service-wide bounding box does not override its scope, meaning the 200 features represent only a bounded subset of the city rather than the entire city-wide extent. Additionally, the summed area of 18,277.81 m² only covers the 199 valid polygons and does not account for the 1 invalid feature (WD-13735), nor does it include the 81,142 records from the complete register, which are required to calculate the true city-wide total.

### Evidence
- SRC_abecc73b3d4f | all features, planar area in EPSG:2056 | summed area of 200 polygons 18,277.81 m²
- SRC_abecc73b3d4f | top-level bbox and features | bbox [8.461597, 47.320528, 8.614527, 47.436786]; 200 features
- SRC_d4e2d2d292c6 | paragraph 2, sentence 'A service-wide bbox in such a ...' | A service-wide bbox in a bounded response does not override its scope
- SRC_a906ac21f742 | result.sszBemerkungen, sentence 'Die Kronendurchmesser im Baumkataster sind unvollständig, ...' | Register crown diameters are incomplete, irregularly updated and only…
- SRC_a906ac21f742 | result.sszBemerkungen, sentence 'Bei Bäumen bei denen kein Kronendurchmesser ...' | Trees without a crown diameter are drawn with a default diameter

## e7c1c500-77ec-47b5-8a13-79633b11c80a

No, the highest value of 848.75 feet does not represent the height of a building above ground; it is an orthometric elevation of 258.70 meters above the vertical datum (NAVD88), and the record is withheld and unclassified.

### Evidence
- SRC_43a81f2c544c | public header block max Z; point record with max Z (classification, withheld) | max Z 848.75 ftUS, class 1, withheld True

## e8127164-224f-4f19-a3c5-f7d217e87d86

No, the sum of the five home-green-space type rows (315 + 13 + 61 + 7 + 9 = 405) does not reconcile with the total across the five rows because the row sum is 405 while the table header states n = 406, leaving an unaccounted gap of 1.

### Evidence
- SRC_f2859e17ab7b | page 11, Table 5, block 'Type of green spaces in house' | Type of green spaces in house (n = 406): Trees and flowers 315, Lawns…
- SRC_11cd87f073eb | paragraph 3 | report gaps and inconsistencies

## e825044e-8888-4044-a92b-b85bb38df4b5

No; the file contains 7 storey entities, but only 5 have IfcSpace children through aggregation (specifically 1.korrus, 2.korrus, 3.korrus, 4.korrus, and 5.korrus), while Katus (#339235) has 0 aggregated IfcSpace children but 2 IfcRoof elements, meaning an empty space list for Katus does not prove there is no roof.

### Evidence
- SRC_9d189c949620 | IfcBuildingStorey #339235 'Katus', IfcRelContainedInSpatialStructure | 208 contained elements, 0 IfcSpace
- SRC_9d189c949620 | IfcBuildingStorey entities, Elevation attribute and IfcRelAggregates | 7 storeys; raw elevations in mm

## e84cd432-4729-4742-8034-cc081527d6ff

Yes, the local tree number standortnr is not enough to uniquely identify a record because there are 9 different objects with the exact same value "7", and the technical key documented as the required field is gisid.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, standortnr = '7' | 9 anlagenbaeume records with standortnr '7'
- SRC_bcdbe3f3adae | xsd:element name=gisid, xsd:documentation | gisid = Technischer Schlüssel, minOccurs=1, nillable=false

## e8578025-244a-4532-ab70-0562fbc76905

The Metropolitan Police area had 1,343 distinct collisions involving 17 or more passenger seats in 2025, which represented 1,361 bus/coach vehicle records.

### Evidence
- SRC_e2c1af58e0f2 | police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_a1c476447c98 | vehicle_type=11, joined to collision police_force | 1,361 bus/coach vehicle records in 1,343 collisions
- SRC_f52a2b9b119f | sheet 2024_code_list, row 1432 (vehicle vehicle_type) | vehicle_type 11 = Bus or coach (17 or more pass seats)
- SRC_f52a2b9b119f | sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_65a39d9d2386 | casualty_class, joined on collision_index (+ vehicle_reference for linked) | pedestrians: 308 in bus collisions, 286 linked to bus vehicles

## e85a4ad9-f6c9-4748-abb1-23c3f0378726

No, zero trees is not a defensible number for a borough comparison because the source data explicitly states that the Anjou borough has no available data records; the covered boroughs are 13, 27, and 24, while Anjou is excluded from the consolidated file with a status of "données non disponibles" [E1, E2, E3].

### Evidence
- SRC_0de361fa3c73 | column ARROND, distinct values | 13 codes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 24, 25
- SRC_802b7f615d88 | row Numéro=10 (Anjou) | non; non; SIGMA; non; données non disponibles
- SRC_0de361fa3c73 | column ARROND = 10 / ARROND_NOM = Anjou | 0 rows with ARROND 10

## e92d0290-d7b3-4887-a971-15eba8df3de0

There are 2,045 register records for Uni Irchel, Winterthurerstr. 190, and 13 of them have no planting year (pflanzjahr null).

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr

## e9b4268e-dc91-4653-b959-256d2f634154

No, the two versions are not different because the calculation method already accounts for water in both scenarios. The source indicates that the 13.19% figure excludes Permanent water (20.4 km²), resulting in a denominator of 2,425.3 km², whereas the 13.08% figure includes this water in the total mapped area of 2,445.7 km². The difference between the two percentages is only 0.11 percentage points.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## e9cec25c-ae08-4198-a601-c4dfd9d7c4ac

Yes, the raw GRDF consumption for all twelve months of 2024 is 224,951 GWh, and the climate-corrected total is 232,846 GWh, resulting in a difference of +7,895 GWh.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, annee=2024 (mois 1-12), columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf | 2024: raw 224,951, corrected 232,846, correction +7,894 GWh
- SRC_dc100a94ccc0 | line 4 | Keep the publisher's column names, reference periods and provisional/…

## e9d24cbb-2e8c-409e-b4c7-4d9a94d35a25

You should use Scenario 7, which represents a journey that begins with walking, followed by a motorcycle ride, and concludes with a vehicle trip. This scenario is the most pragmatic choice because it combines the three common modes of walking, motorcycle, and vehicular transport. It is based on the assumption that a person will first walk across areas without road networks or motorcycle paths before taking a motorcycle to a higher-class road. The paper notes that this scenario is preferred because the majority of Kenyans are likely to use it.

### Evidence
- SRC_4a8d9f329087 | page 10, section 'Travel scenarios' | scenario 7 = most pragmatic

## eaa5b884-3b36-418f-bbdc-aee93646a5df

No, the circles represent a symbol radius of 10 cm (0.10 m) per the register catalogue and cannot be used as a measured trunk radius; the spread from coordinate rounding makes the equivalent radius 0.103 to 0.137 m, and the model/drawing results are not verified present-day physical measurements.

### Evidence
- SRC_277c7db645d0 | all features, polygon area in EPSG:2056 | equivalent radius 0.103 to 0.137 m
- SRC_a906ac21f742 | result.sszBemerkungen, sentence 'Darstellung des Baumstandortes als Kreis (10cm ...' | Position-symbol layer: the tree location drawn as a circle of fixed r…
- SRC_d4e2d2d292c6 | paragraph 2, sentence 'Model/drawing results are not verified present-day ...' | Model/drawing results are not verified present-day physical measureme…

## eb209d73-d2fa-4fa5-931e-88af42ce631f

No. The Dataset node's bounding box (x 25497748.5 to 25497754.549, y 6676278.095 to 6676286.565) cannot fit every Building record because only 1 of 2980 Building envelopes lies fully inside it, meaning the Dataset bbox does not frame the records.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, label Dataset, properties_json bbox_min_x..bbox_max_z | Dataset bbox x 25497748.5-25497754.549, y 6676278.095-6676286.565
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label Building, properties_json bbox_min_x/y/z, bbox_max_x/y/z | records span x 25497159.751-25500291.207, y 6672444.921-6676865.235

## eb520e72-c648-428a-9d46-975f26d62b66

No, the classification does not support calling these records trees because class 1 is defined as "Processed, but Unclassified" in the metadata, which is a residual category that includes non-vegetation objects (such as buildings or vehicles), whereas the source files contain 1,123,896 records that are returns, not individual trees.

### Evidence
- SRC_43a81f2c544c | point records, classification = 1, Z field | class 1: 1,123,896 records
- SRC_ba4d4f7707e8 | lidar/lasinfo/lasclass (clascode 1) | class 1 = Processed, but Unclassified
- SRC_736da2a3bcf3 | paragraph 'USGS minimum classification definitions' | USGS minimum classification definitions:1 processed but unclassified;…

## ebc720ee-6186-4357-b812-a8ce8669b930

In 2023, Île-de-France had a residential gas consumption of 10.68 MWh per delivery point compared to Bretagne's 7.73 MWh per point, representing a 38.19% higher usage in Île-de-France.

### Evidence
- SRC_d760112284e3 | dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2023, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2023 Résidentiel: 24,748,592.780 MWh, 2,318,107 points
- SRC_d760112284e3 | dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2023, libelle_region_administrative=BRETAGNE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | BRETAGNE 2023 Résidentiel: 3,911,369.022 MWh, 506,287 points
- SRC_f96336b9f842 | fields nombre_points_de_livraison, consommation_annuelle_en_mwh; metas.default.description | Consommation annuelle de gaz par région et code NAF (depuis 2018)

## ec451de6-5a7c-4394-a169-89cb228e3be0

No, the two crops do not need resampling before a cell-by-cell comparison because their spatial grids are identical in CRS, cell size, and window offsets (8379 x 10646 cells, origin lon 18.307167, lat -33.471250), meaning they are already cell-aligned. However, since the classification algorithms differ between the 2020 (V1.0.0) and 2021 (V2.0.0) editions, any observed label differences reflect methodological changes rather than real land-cover change, so the datasets should be interpreted with caution regarding map-label discrepancies.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2021 V2.0.0 edition, valid cells inside the boundary
- SRC_07b71d116ce1 | derivations[key=cape_town_2020].window | col_off 3686, row_off 5655, 8379x10646
- SRC_07b71d116ce1 | derivations[key=cape_town_2021].window | col_off 3686, row_off 5655, 8379x10646
- SRC_c0bd49744fb1 | section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, s…

## eccb78f2-a4c8-4dba-b1bb-2f7c9c84fe83

The PDF does not settle which pair is correct because the reports show inconsistent figures for 2024 Internet Access totals: Pair 1 lists 819 million hits and 7.4 million unique visitors (PDF p. 11), while Pair 2 lists 963 million hits and 6 million unique visitors (PDF p. 23). These figures differ by 144 million hits and -1.4 million unique visitors, with no provided reconciliation or erratum to resolve the discrepancy. The Abstract on page 5 states that PVGIS had more than 7.4 million users and over 800 million hits in 2024, which aligns with Pair 1.

### Evidence
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'In 2024, PVGIS has had 819 million ...' | 819 million hits and 7.4 million unique visitors in 2024
- SRC_bcf6d961527d | PDF page 23 (printed p. 21), section 6 Summary and Conclusions, sentence 'It again registered strong internet traffic, with ...' | 963 million hits and 6 million unique visitors
- SRC_bcf6d961527d | PDF page 5 (printed p. 3), section Abstract, sentence 'In 2024 the use of PVGIS continued ...' | ...een in the previous years, with more than 7.4 million users and ov…
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'The number of hits went down from ...' | The number of hits went down from 1 billion and up from 6 million in…

## ecf3cf0d-7121-41b7-a3eb-dde09d78a388

No, you cannot use the exact timetables for tomorrow (Wednesday, 4 November 2026) because the weekday flags in the archives only apply to the specific range of 3 to 3 November 2026, and tomorrow falls outside that valid period.

### Evidence
- SRC_fba9b1d4b960 | paragraph 'Seremban' | historical scheduled snapshots, not real-time predictions
- SRC_625739440a7f | calendar.txt, service_id=Bas.my | days 1111111, start_date 20261103, end_date 20261103
- SRC_e4d02c4824ef | calendar.txt, service_id=Bas.my | days 1111111, start_date 20261103, end_date 20261103

## eda74293-9623-40e7-96b5-631566291e4e

The colleague should check Sunday 8 November 2026, but the trip is not active on that day because the trip's service window is Saturday 7 November 2026, and the arrival time of 27:49:00 falls on Saturday 7 November 2026.

### Evidence
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3084, stop_sequence=27, arrival_time | stop 11214 arrives 27:49:00
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3084, stop_sequence=1, departure_time | first stop 11120 departs 26:38:00
- SRC_acc30d17ad8d | Reading conventions, sentence 2 | Hours beyond 24 extend the same service day.
- SRC_acc30d17ad8d | Reading conventions, sentence 3 | Use the agency time zone.

## ee1d88fb-cfcd-4e76-b9c5-5d5468a4b000

The actual minimum value is 0.3 and the maximum is 4.5. There are 30,960 rows below the documented minimum of 0.45 and 162,061 rows above the documented maximum of 4. Outside the range, there are 193,021 rows in total.

### Evidence
- SRC_e962e3fc4df4 | column HVAC_Efficiency (K), lines 2-812,637 | min 0.3, max 4.5; 30,960 < 0.45, 162,061 > 4
- SRC_89ab1f7a4441 | sheet ReadMe, cells A12 and D12 | HVAC_Efficiency range given as '0.45 to 4' in the Unit column

## ee3dff0a-88d2-4b97-9d5f-da624fd0154a

Within the North quay study, 3,050,313 actual point records are selected, and 37.77% of them (1,152,209 records) have classification code 2.

### Evidence
- SRC_157f7bbe36d1 | feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700
- SRC_f0fbee606ae6 | point records X/Y on or inside North quay study, classification field | 3,050,313 records in North quay study

## ee60e635-6d1b-42d6-a56d-d47a507b2bae

September 15, 2012 had the highest recorded daily demand with 8,714 total rentals, which included 3,160 casual rentals and 5,554 registered rentals.

### Evidence
- SRC_7824dbf4af25 | dteday=2012-09-15, columns casual, registered, cnt | cnt 8714, casual 3160, registered 5554
- SRC_9653e8986c3b | dteday=2012-09-15, hr column | 24 hourly rows

## eedab589-9360-484b-ad87-5480cc248aaf

No, it cannot be confidently advertised as an unrestricted public park. The record explicitly states the operator is Korkeasaaren eläintarha and is missing tags for access and fee, while the operator name indicates it is not a municipal survey [E1, E2, E3].

### Evidence
- SRC_37c01579003b | paragraph 3 | Missing properties are not zero or negative observations.
- SRC_37c01579003b | paragraph 1 | It is not a new municipal survey.
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/64489, properties_json (osm_* and other_tags) | tags operator=Korkeasaaren eläintarha, leisure=park, type=multipolygon

## ef3377fa-d65a-4382-adaf-c18ee8247cf2

No, we cannot describe tree pits and manhole covers as having the same reported condition because the data compares a percentage of stops (94.32% for manhole covers) with a percentage of tree surrounds (38.2% for tree trenches), and the tree figure is explicitly stated to be "not the same condition" as the manhole figure. The manhole covers are flush with the pavement at 94.32% of stops, whereas 38.2% of tree surrounds are either not covered or not flush with the pavement. Therefore, the two conditions are not equivalent.

### Evidence
- SRC_4007ccef1d66 | page 12, section 'Non-critical Requirements' | 94.32% of the stops have manhole covers, grilles, and gratings that a…
- SRC_4007ccef1d66 | page 8, Table 3, requirement NCA.2 | NCA.2 (non-critical, access to stop): Tree trenches covered or flush…

## efd50e33-9875-4550-a8a3-32819f631a73

The sources cannot provide the actual bounding-rectangle areas in hectares for relations 64489 and 76186. The provided facts only list the rectangular envelope dimensions in metres (42.70 ha and 7.29 ha respectively), which the sources explicitly state are not the actual polygon green-space areas, and note that no HAS_FOOTPRINT geometry branch was exported for these relations.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/64489, properties_json bbox_min_x/y, bbox_max_x/y | envelope 821.80 x 519.53 m
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/76186, properties_json bbox_min_x/y, bbox_max_x/y | envelope 248.21 x 293.83 m
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/64489, properties_json (osm_* and other_tags) | tags operator=Korkeasaaren eläintarha, leisure=park, type=multipolygon
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/76186, properties_json (osm_* and other_tags) | tags natural=wood, access=yes, hoitoluokitus_viheralue=C1, type=multi…

## efe36c44-78a2-492d-8182-da2d8b11fcf5

Without mode restrictions, the minimum time is 90 seconds (1 minute 30 seconds) and using our model without stairs, the minimum time is 330 seconds (5 minutes 30 seconds).

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN1_vic:rail:FGS_DP1_escalator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN1 -> 10920 legs total 90 s
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN1_26168_walkway_1, vic:rail:FGS_LII_26168_walkway_1, vic:rail:FGS_LII_vic:rail:FGS_DP1_elevator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_elevator_1 | vic:rail:FGS_EN1 -> 10920 legs total 330 s
- SRC_acc30d17ad8d | Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native…
- SRC_acc30d17ad8d | Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## f0432119-5362-4241-96e2-9e4f81caf9ba

No, you cannot use the same route time because the minimum outbound time from platform 2 to Station St is 36 seconds, while the minimum inbound time from Station St to platform 2 is 162 seconds, a difference of 126 seconds.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:BON_BR1_vic:rail:BON_EN3_walkway_1, vic:rail:BON_BR1_vic:rail:BON_LI2_walkway_1, vic:rail:BON_LI2_11229_elevator_1 | vic:rail:BON_EN3 -> 11229 legs total 162 s
- SRC_4777e72e4288 | pathway_id 11229_vic:rail:BON_EN3_walkway_0 | 11229 -> vic:rail:BON_EN3 legs total 36 s

## f10ceec8-2d9d-4c8d-84d6-2a6d7d9da65b

Yes, the report states that PVGIS 5.2.1 is available, but no, it explicitly states that users can continue to use PVGIS 5.2. No, it states that access to PVGIS 5.1 was removed in 2024, and users can continue to use PVGIS 5.2.

### Evidence
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence 'Currently, both PVGIS 5.2.1 and 5.3 (default) ...' | Currently, both PVGIS 5.2.1 and 5.3 (default) are available online, a…
- SRC_bcf6d961527d | PDF page 9 (printed p. 7), section 2.2 Software, sentence 'Following the introduction of version 5.3 in ...' | ...of version 5.3 in 2024, access to PVGIS 5.1 was removed both from…
- SRC_bcf6d961527d | PDF page 9 (printed p. 7), section 2.2 Software, sentence 'However users can continue to use PVGIS ...' | However users can continue to use PVGIS 5.2.

## f187afa6-914f-4bb7-9ec8-c59858e18ba0

No, the supplied data cannot identify which clients are municipal offices or map them to wards because the CSV fields only contain timestamps and anonymous client identifiers (MT_003, MT_057, etc.), and the publisher metadata explicitly states that there are no variables, demographics, or ward fields available in the file.

### Evidence
- SRC_c895480d4a54 | header row (line 1) | only timestamp and anonymous MT_ client columns
- SRC_320634154ffe | data.variables, data.demographics, data.abstract | variables [], demographics []; abstract: 370 points/clients
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## f1a37565-28bb-4012-b3e1-fdfdb369117f

The Eastern blocks study has the higher admissible p95 value (11.56 m) compared to North quay (10.31 m), while the North quay study has the larger raw >=6 m area (19,654.38 m²) compared to Eastern blocks (15,779.44 m²).

### Evidence
- SRC_157f7bbe36d1 | feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700
- SRC_6341327af7f5 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | DSM-DTM values for p95
- SRC_157f7bbe36d1 | feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study polygon geometry, EPSG:27700
- SRC_6341327af7f5 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | DSM-DTM values for p95
- SRC_d6fbb6c886a0 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study

## f27784c0-7359-4cbc-8975-f580db5b978e

No, you cannot present a circle derived from a recorded crown diameter as the measured shaded ground area at noon because the supplied geometries represent single tree points, not crown polygons, and noon shade depends on sun angle, date, and tree height rather than a calculated footprint. The supplied geometries are single tree points (XSD geom type gml:PointPropertyType), and kronedurch is one recorded number, 'Krone Durchmesser in m' (crown diameter in m). The sources cannot answer whether this model is trusted or useful for policy because the question-defined rules are explicit hypothetical calculations, not actual canopy polygons.

### Evidence
- SRC_bcdbe3f3adae | xsd:element name=geom | geom type gml:PointPropertyType (point)
- SRC_bcdbe3f3adae | xsd:element name=kronedurch, xsd:documentation | kronedurch = Krone Durchmesser in m
- SRC_19438b79f2d9 | paragraph 3 | Question-defined circles and survey rules are explicit hypothetical c…

## f317182a-b479-45d6-b7e0-88ac0f5e8600

No, you cannot safely say someone measured an eight-metre crown there; the export indicates that 13,815 records have a crown diameter of 8 m because this is the default value used for trees without a measured diameter, and the register metadata confirms that crown diameters are incomplete, estimated, and not always flagged as defaults.

### Evidence
- SRC_6d18ee871a91 | properties.kronendurchmesser=8 | 13,815 records with crown diameter 8 m
- SRC_a906ac21f742 | result.sszBemerkungen, sentence 'Bei Bäumen bei denen kein Kronendurchmesser ...' | Trees without a crown diameter are drawn with a default diameter
- SRC_a906ac21f742 | result.sszBemerkungen, sentence 'Die Kronendurchmesser im Baumkataster sind unvollständig, ...' | Crown diameters in the register are incomplete, irregularly updated a…

## f3229933-8a3b-4f24-9d3c-5c1bbcac4cdc

No, you should not add Total_Heating_Energy, Heating_Energy, and Water_Systems_Energy together because the data indicates that Total_Heating_Energy already includes the components of Heating_Energy and Water_Systems_Energy, and adding them would result in double-counting (13,009.28 + 13,009.29 = 26,018.57, which is approximately 2.00 times the reported Total_Heating_Energy).

### Evidence
- SRC_e962e3fc4df4 | line 2, columns Heating_Energy, Water_Systems_Energy, Total_Heating_Energy | Heating_Energy=9548.84, Water_Systems_Energy=3460.44, Total_Heating_E…
- SRC_89ab1f7a4441 | sheet ReadMe, cells A24 and E24 | Water_Systems_Energy: Energy consumption related to water systems, in…
- SRC_89ab1f7a4441 | sheet ReadMe, cells A27 and E27 | Total_Heating_Energy: The total annual energy usage for heating incud…

## f35043c9-58dd-4105-88cf-58c7bd546ed5

At hour 17 on working days, the mean should be calculated using every working date (500 dates), treating an absent hour as zero, resulting in an average of 524.24. This is 6.19% higher than the mean derived from recorded rows (499 rows), which yields 525.29.

### Evidence
- SRC_9653e8986c3b | workingday=1 and hr=17, cnt column | 499 rows, sum cnt 262,120
- SRC_7824dbf4af25 | workingday=1 | 500 dates

## f41b77bf-0b32-4e6b-af44-046948e232d3

The Pareto-optimal configurations are row 28 (Y1=6.01, Y2=10.94) and row 26 (Y1=6.07, Y2=10.9), as these are the only two rows that minimize both Y1 and Y2 across all 768 workbook rows.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26, 28, columns I:J | 2 Pareto-optimal rows (Y1, Y2)
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## f592d5ac-d144-4de5-be9b-f897f9b74948

The scheduled end-to-end trip is 4140 seconds long. The arrival falls on the following calendar date, Sunday 8 November 2026, because the trip ends at 24:51:00 on the service day (Saturday 7 November 2026), which corresponds to the next calendar day in local time.

### Evidence
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3076, stop_sequence=27, arrival_time | stop 11213 arrives 24:51:00
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3076, stop_sequence=1, departure_time | first stop 11120 departs 23:42:00
- SRC_acc30d17ad8d | Reading conventions, sentence 2 | Hours beyond 24 extend the same service day.
- SRC_acc30d17ad8d | Reading conventions, sentence 3 | Use the agency time zone.

## f5bf4d23-d35d-41e5-ad96-a32ba035d284

There are 743 records for DLR rows with Height code 4, which have an Act_height range of 15 to 19.5. This raw data does not support reading Height code 4 as a four-metre measurement because the values range from 15 to 19.5, and the provided sources do not document this class code as a four-metre measurement.

### Evidence
- SRC_3670aa7c7878 | Height = 4, Act_height | 743 records; Act_height 15 to 19.5
- SRC_36c9e32d5795 | paragraph 4 | Report the recorded numerical statistic without inventing unit conver…

## f5de2d14-45f9-4aab-92f6-aa963cbe2c0f

No, the MT_347 trace does not end with zeros, nor can that be called the confirmed closure date because the last positive timestamp is 2014-12-18 12:45:00, followed by 1293 trailing zero rows that represent a gap in data rather than an operational disconnection, as per the metadata which states values are in kW of each 15-minute interval and that a run of zeros is not a confirmed operational status.

### Evidence
- SRC_c895480d4a54 | column MT_347, timestamp 2014-12-18 12:45:00 (line 138964) | MT_347 last positive value
- SRC_c895480d4a54 | column MT_347, timestamp 2012-01-01 00:15:00 (line 35042) | MT_347 first positive value
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…
- SRC_320634154ffe | data.additional_info.summary, line 3, sentence 2 to sentence 3 | Some clients were created after 2011. In these cases consumption were…

## f622b025-c963-4750-bd59-080f3e41a6bd

No, the label "2015" does not indicate consumption for the year 2015; it marks a single row representing the end of the 15-minute interval on January 1, 2015. The actual first timestamp is 2011-01-01 00:15:00 and the last timestamp is 2015-01-01 00:00:00, meaning the data spans from early 2011 through the final quarter-hour of 2015. The year label is misleading because the series begins in 2011 and the row labeled 2015 represents only one 15-minute period, not a full year of consumption.

### Evidence
- SRC_c895480d4a54 | column timestamp, lines 2 and 140257 | first 2011-01-01 00:15:00, last 2015-01-01 00:00:00
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## f6242c9d-7cd8-4d83-b10a-0774d0976844

Between 2023 and 2025, the Central Library's current rating changed from C2 to D2. The electricity intensity increased from 158.34 kWh/m²/yr to 259.07 kWh/m²/yr, a total increase of 100.73 kWh/m²/yr (+63.62%). No, the rating alone cannot tell us the amount of energy used; the energy amount is calculated by multiplying the floor area (2,013 m²) by the listed electricity intensity (ranging from 158.34 to 259.07 kWh/m²/yr), which yields annual figures between 318,738.42 and 521,507.91 kWh/yr.

### Evidence
- SRC_132890ec7ad3 | Building=Central Library (line 12), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Central Library 2023: C2, 2,013 m², heat 117.67, elec 158.34
- SRC_cbb06cd08102 | Building=Central Library (line 12), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Central Library 2025: D2, 2,013 m², heat 177.34, elec 259.07

## f66e1f41-d46a-44e1-861e-b8002e9ebc36

The raw maximum difference is 415.25 m. There are 2,148 pixels failing the admissibility rule (0 <= d <= 30 m), leaving 1,496,375 admissible pixels. The p95 remaining after filtering is 11.56 m.

### Evidence
- SRC_6341327af7f5 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | raw max 415.25 m; 2,148 pixels outside 0-30 m
- SRC_157f7bbe36d1 | feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study polygon geometry, EPSG:27700
- SRC_d6fbb6c886a0 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | terrain values subtracted for Eastern blocks study
- SRC_4d4d5999b8ba | paragraph 4 ('Raw height differences retain...') | admissible statistics retain 0 <= DSM-DTM <= 30 m inclusive, with no…

## f6c07c4f-204b-498f-864b-52a584c1dd63

The largest recorded maximum kVA occurred in 2008/2009, reaching 1,897,005 kVA (1,897.01 MVA).

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells B32 and A32 | maximum kVA 2008/2009 = 1,897,005 kVA
- SRC_fc4cf6b1c950 | page 1, entry 'Maximum kVA' | definition of 'Maximum kVA'

## f6c2f79b-cab0-4b48-b1f4-885331caf0c6

The 4 returned parcels sum to 99.83% coverage, leaving 6.93 m² of the 4,002.49 m² footprint outside them.

### Evidence
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry | CG81TDJ17AXG footprint 4,002.49 m² in EPSG:2154
- SRC_73c107c36dd2 | [rnb_id=CG81TDJ17AXG].plots | 4 plots; largest 59350000MP0409 ratio 0.9772

## f7150f4c-4be0-4fdd-9a80-3ed1371bf09e

No, the supplied files alone do not let us calculate actual electricity-billing revenue for 2018/2019 because the provided workbook lacks a recorded revenue field, and the required electricity tariffs (price per kWh and fixed/demand charges by customer category) are missing or not included in the supplied files.

### Evidence
- SRC_e7bcea2ef31f | resources[5].description (EThekwini Electricity Tariff Booklet 2018_2019.pdf) | catalogue resource 'EThekwini Electricity Tariff Booklet 2018_2019.pd…
- SRC_e7bcea2ef31f | resources[2].description (EThekwini electricity use and revenue (1996 - 2019)) | catalogue resource 'EThekwini electricity use and revenue (1996 - 201…
- SRC_2c00a653a45a | sheet Sheet1, cells A1:K1 | header row: no revenue, tariff or price column

## f73f91fd-304f-443f-a1bb-34e790d015d5

Grouping by the five geometric features (X1 to X5) results in 12 distinct templates, each containing 64 configurations.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns A:E | 12 distinct X1..X5 templates
- SRC_ef090e9a42da | paragraph 2 | variable definitions; no compass legend or unit; simulation alternati…

## f7fd9ad1-01d5-40ab-8432-285d4a67a741

The City of Cape Town 2021 map labels 4,492,815 cells as Tree cover, but this count is not the number of trees because one tree can span several cells, and this total represents 13.08% of the valid mapped area.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²
- SRC_c0bd49744fb1 | section 2 (Classification values) | Codes identify classes; they are not probabilities or individual-obje…
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## f8dc0d2c-c554-4528-9993-e1fc36189b24

No, the export does not supply the room area as a typed NetFloorArea quantity; the model contains 0 of 285 IfcSpace entities with an IfcElementQuantity for NetFloorArea, while the workbook requirement specifies the value 20 as a custom text property AR_Ruum.120_Pindala.

### Evidence
- SRC_2b362a842800 | sheet AR_Ruum, row 12 (B12:F12) | 120_Pindala: Base Quantities / NetFloorArea / IfcAreaMeasure, example…
- SRC_9d189c949620 | IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 120_Pindala | 119 120_Pindala = '63,8' (IfcLabel)
- SRC_9d189c949620 | header FILE_DESCRIPTION, 'Option [IFC Base Quantities]' | IFC Base Quantities: Off

## f9e5f375-f345-43f4-b72e-9c70d9980903

The postage bill is €249.60 for one letter per distinct address ID. Deduplicating saves €2.40 by posting only one letter instead of 105, compared with €252.00 if one were posted per address row.

### Evidence
- SRC_c49f7085fa41 | all objects, addresses[].id | 105 address rows, 104 distinct address ids

## fa8d0b7d-6bb4-484c-8274-e10e3678c3a8

No, you cannot use Date_Releve as the planting date when Date_Plantation is blank. According to the metadata, Date_Releve represents the date of the latest measurement, not the planting date, which would incorrectly date the measurement rather than the tree's planting and make it appear younger than it is. Additionally, Date_Plantation remains blank for 134,303 out of 336,295 rows in the dataset, so it should not be filled with Date_Releve.

### Evidence
- SRC_0de361fa3c73 | columns Date_Releve and Date_Plantation | Date_Plantation blank 134,303; Date_Releve blank 140
- SRC_38ac8a9325e9 | page 3, Dictionnaire des données, field Date_relevé | Date_relevé: La date de la dernière prise du DHP.
- SRC_38ac8a9325e9 | page 3, Dictionnaire des données, field Date_plantation | Date_plantation: Date de la plantation de l’arbre, lorsque disponible.

## fab66d3f-c69a-4a7c-968c-88f2d79ef392

No, we cannot conclude that visitors have unrestricted public access because the security zone for room 3-1 is marked as "Undefined," which is a default value indicating an unset state rather than a specific permission level, and the workbook contains no security concept or access policy that defines what "Undefined" means in this context.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'
- SRC_2b362a842800 | sheet AR_Ruum, row 13 (F13, L13) | 125_Turvatsoon example 'Punane', set by security concept

## fbb9044e-eacf-45b8-b467-931f7df885af

The first scheduled departure from Nilai Sentral to KLIA2 is at 04:45, and the last is at 23:25, both on Tuesday 3 November 2026.

### Evidence
- SRC_625739440a7f | stop_times.txt, trip_id=R1705003_T57, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 23:25 NILAI SENTRAL, arr 23:45 KLIA2
- SRC_625739440a7f | stop_times.txt, trip_id=R1705003_T1, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 04:45 NILAI SENTRAL, arr 05:05 KLIA2

## fc2b729f-aba4-4fc7-8a38-ade17fa97fd3

No, the minimum elevation of -732.61 ftUS (-223.30 m) is not evidence of an underground structure because it is a withheld record from the "Low Noise" class (class 7), which indicates a spurious return far below the ground surface rather than a valid geological feature.

### Evidence
- SRC_43a81f2c544c | public header block min Z; point record with min Z (classification, withheld) | min Z -732.61 ftUS, class 7, withheld True
- SRC_736da2a3bcf3 | paragraph 'USGS minimum classification definitions' | USGS minimum classification definitions:1 processed but unclassified;…
- SRC_ba4d4f7707e8 | lidar/lasinfo/laswheld and lasclass 7 | class 7 = Low Noise; withheld bit used

## fc83f7cb-562a-4927-a1aa-dc6aafc52016

The nonblank postal codes are 59000 (55 rows), 59160 (8 rows), 59260 (6 rows), and 59800 (35 rows), while the commune INSEE code recorded for these addresses is 59350 (105 rows).

### Evidence
- SRC_c49f7085fa41 | all objects, addresses[].city_zipcode | nonblank postal codes 59000, 59160, 59260, 59800
- SRC_c49f7085fa41 | all objects, addresses[].city_insee_code | city_insee_code 59350

## fd1d8d3c-851e-4ed2-8450-144f1d0ccf25

No, the working web-API is not yet a launched public service because the PVGIS 6 project was only approved in July 2024 and is currently being implemented with the goal of release in mid-2025, while a working API on a development server was already available.

### Evidence
- SRC_bcf6d961527d | PDF page 20 (printed p. 18), section 5 Modernising the PVGIS Code and Launching PVGIS 6, sentence 'This is now being implemented, with the ...' | ...now being implemented, with the goal to release the new version (P…
- SRC_bcf6d961527d | PDF page 20 (printed p. 18), section 5 Modernising the PVGIS Code and Launching PVGIS 6, sentence 'In July 2024 the ICTB approved the ...' | In July 2024 the ICTB approved the project to completely modernise th…
- SRC_bcf6d961527d | PDF page 23 (printed p. 21), section 6 Summary and Conclusions, sentence 'The main functionalities for calculating energy production ...' | ...ing energy production are now available via a web-API running on a…
- SRC_bcf6d961527d | PDF page 21 (printed p. 19), section 5.7 Next Steps and Outlook, sentence 'One of the important remaining issues is ...' | One of the important remaining issues is to finalise the structure of…

## fdad4079-fa70-40d3-96af-74e2a70a3483

No, the repository's statement that there are no missing values does not mean every zero is an observed zero load. According to the FACTS, some zeros are placeholders because clients were not yet created or due to a March time change, and the publisher metadata explicitly states that values are in kW of each 15-minute interval rather than kWh.

### Evidence
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…
- SRC_320634154ffe | data.additional_info.summary, line 1, sentence 1 | Data set has no missing values.
- SRC_320634154ffe | data.additional_info.summary, line 3, sentence 2 to sentence 3 | Some clients were created after 2011. In these cases consumption were…
- SRC_320634154ffe | data.additional_info.summary, line 4, sentence 3 | Every year in March time change day (which has only 23 hours) the val…

## fddfb6e4-dae0-4c2e-baa6-3396c8ea424d

No, the balance does not match the net change because the total tree-labelled cells increased from 3,505,179 in 2020 to 4,492,815 in 2021, a difference of 987,636 cells, which corresponds exactly to the net change in the label flows of 1,536,061 newly labelled cells minus 548,425 stopped cells. However, the interpretation notes that these differences are due to different classification algorithms rather than proof of real land-cover change.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2021 V2.0.0 edition, valid cells inside the boundary
- SRC_c0bd49744fb1 | section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, s…
- SRC_58d3e1c9a361 | paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all…

## fe1de9b3-8097-41f9-9c42-d796263f620e

The building should be considered constructed in 1928, as the January 2024 date is a registration timestamp and the valid period is December 2023, not the original construction year.

### Evidence
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), attributes oorspronkelijkbouwjaar, begingeldigheid, documentdatum, tijdstipregistratie, voorkomenidentificatie, status | oorspronkelijkbouwjaar = 1928, begingeldigheid = 2023-12-29, document…

## fe8da8d5-69d4-4083-8393-fba82b976649

Among records with a known planting year, 2.24% were planted from 2020 through 2025 inclusive (18 of 805 records in the park layer) and 9.87% were planted from 2020 through 2025 inclusive (39 of 395 records in the street layer).

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, pflanzjahr | 18 of 805 known pflanzjahr in 2020-2025
- SRC_3b4b65dd8e3d | all 395 wfs:member features, pflanzjahr | 39 of 395 known pflanzjahr in 2020-2025

## fed2222d-b0c1-48e5-848a-475ab4457404

No, an unknown planting year does not necessarily mean the trees are newly planted; it indicates the year is not recorded, as confirmed by 87,139 inventory entries (58.04% of 150,129 records) having null pflanzjahr values, with 14,239 of these missing entries belonging to the BK_ namespace and 72,900 in the TLM3D_ namespace [E1, E2].

### Evidence
- SRC_2af3e1e5670c | properties.pflanzjahr is null | 87,139 of 150,129 records lack pflanzjahr
- SRC_2af3e1e5670c | properties.pflanzjahr null, grouped by baumnummer prefix (BK_ / TLM3D_) | missing planting years split by ID namespace
- SRC_9695810b87c3 | result.notes, sentence 'Das Modell beinhaltet aus Laser- und ...' | TLM3D points are derived automatically from laser and aerial imagery,…
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'Use native nulls without filling them. ...' | Use native nulls without filling them

## fed8e8e3-8121-471d-8eb7-3cdfbf2c979f

Civic Offices has three distinct IDs across the snapshots: ID 935 in 2022 and 2025 (SEAI 800862146 and SEAI 801080581), and ID 852 in 2023 (SEAI 800917668). The join fails because the ID is not a stable building key, as it changes in every snapshot and does not correspond to a single physical building, violating the requirement that Building names be exact unique strings within each snapshot.

### Evidence
- SRC_7001d790487c | Building=Civic Offices (line 2), column ID and SEAI Number | Civic Offices 2022: ID 935, SEAI 800862146
- SRC_132890ec7ad3 | Building=Civic Offices (line 2), column ID and SEAI Number | Civic Offices 2023: ID 852, SEAI 800917668
- SRC_cbb06cd08102 | Building=Civic Offices (line 2), column ID and SEAI Number | Civic Offices 2025: ID 935, SEAI 801080581
- SRC_965feae5515b | paragraph 1 | Building names are exact unique strings within each supplied certific…

## ff20fcab-3ff6-460c-a58d-88f853131a59

The mean gas use for homes up to 100 m² in the 2024 sample is 9,130.2 kWh, representing 11,525,188 dwellings.

### Evidence
- SRC_7b50b79b250d | sheet Table_1, cells B27, M27, C27, N27 | 2024 gas counts and means for 50 or less, 51 - 100
- SRC_7b50b79b250d | sheet Notes, cell B4 | Note 1: Properties with a floor area over 200 square metres were spli…

## ff512123-f4eb-4a1b-bd56-6c3a4d001742

The file declares the IFC2X3 schema, a project length unit of millimetres, and an area unit of square metres. No, area values should not be converted from square millimetres because the file declares the IFC2X3 schema, a project length unit of millimetres, and an area unit of square metres; therefore, only length values require conversion (factor 0.001), while area values must remain in square metres.

### Evidence
- SRC_9d189c949620 | header FILE_SCHEMA | schema IFC2X3
- SRC_9d189c949620 | IfcSIUnit #13 and #14 (IfcUnitAssignment) | length unit millimetre; area unit square metre

## ff5faa73-fa03-42b8-bab8-a3e7ed94cdc8

The simulation on line 6944 of the Urban Building Energy Stock v3 dataset, with an Energy_Use_Intensity of 11.15 kWh/(m2*year), is the one to inspect first as it has the lowest value.

### Evidence
- SRC_e962e3fc4df4 | line 6944, column Energy_Use_Intensity | Energy_Use_Intensity = 11.154206487744563

## ffb2961c-a827-4658-9eda-729a96df4e2e

The geometric area of the excluded hole is 2,366.19 m², and filling it overstates the >=6 m raster result by 2.69 m² (exact 2.6875 m²).

### Evidence
- SRC_6341327af7f5 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | raw DSM-DTM values incl. hole pixels
- SRC_157f7bbe36d1 | feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study interior ring (hole), area 2,366.19 m²
- SRC_d6fbb6c886a0 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | terrain values subtracted for Eastern blocks study

## ffb8fe3f-a83d-4243-bc17-19e06adb1ca9

No, the feed does not confirm that a train will arrive on time or that lifts are running, as the provided static GTFS schedule only contains planned arrival/departure times without real-time data or operational status for lifts [E1, E2]. The feed explicitly states that model routes are not physical-accessibility or real-time guarantees.

### Evidence
- SRC_d06cdc5bef2e | columns arrival_time, departure_time | scheduled times only
- SRC_4777e72e4288 | columns pathway_id, from_stop_id, to_stop_id, pathway_mode, is_bidirectional, traversal_time | no operating-status field for lifts
- SRC_acc30d17ad8d | Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## ffcb628e-fb8e-4c6b-bde3-06702144b19f

The IfcSpace inventory is divided across 285 standard Pset_SpaceCommon.Category values: Residential and Recreation (260), Communication & Access (13), Office (5), Other Usage (4), and Technical Equipment (3). These 285 spaces are distinct from apartments, as one apartment comprises multiple spaces; however, there are only 80 distinct flat labels (AR_Ruum.722_Eluruumi_number) across the model, with 40 spaces sharing the placeholder value '-'.

### Evidence
- SRC_9d189c949620 | Pset_SpaceCommon.Category on every IfcSpace | 285 spaces by category
- SRC_9d189c949620 | AR_Ruum.722_Eluruumi_number on every IfcSpace | 80 distinct flat labels, 40 '-'
- SRC_2b362a842800 | sheet AR_Ruum, row 16 (L16) | Korteri (eluruumi) number (mitteeluruumi vms korral "-") [vastavalt M…
