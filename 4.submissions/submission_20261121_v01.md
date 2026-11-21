# Submission

## 0044bdd2-0acc-4876-a094-6257c2879406

No, the reported $2-a-day reduction and 46% figure cannot be used to back out daily repair costs before and after the monitoring intervention because the 46% reduction refers to owners' repair costs, not fatal crashes, and the report does not provide the specific numbers needed to calculate the implied daily repair costs.

### Evidence
- SRC_78771532494d | excerpt p.24 (original p.25, printed p.22) | repair costs fell US$2 per day (46 percent)
- SRC_e8127c3e9140 | paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 0070918e-a309-4412-a57c-5ca340733f06

No, you cannot use the N30A to N50 connection because the 6-minute gap between the N30A arrival at Terminal One (08:54) and the N50 departure (09:00) is below the required 8-minute minimum transfer time.

### Evidence
- SRC_e4d02c4824ef | stop_times.txt, trip_id=R1705027_T3, stop_sequence 1 (TPD_PD) to 55 (T1_T1R) | N30A dep 08:00 TERMINAL PORT DICKSON, arr 08:54 TERMINAL ONE
- SRC_625739440a7f | stop_times.txt, trip_id=R1705007_T7, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 09:00 TERMINAL ONE, arr 09:45 NILAI SENTRAL

## 00805c1a-1788-4690-a5e5-6bcb182447d9

Tilia is the most common Latin genus with a count of 438 and a share of 35.52% across all returned records.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, gattung | park-layer gattung counts
- SRC_3b4b65dd8e3d | all 395 wfs:member features, gattung | street-layer gattung counts

## 0109ed59-5bcf-4936-a18b-0d8147675910

No, because there are 3 rows with a DHP value of zero, which means not every row has a positive diameter measurement.

### Evidence
- SRC_18ad7d6486a3 | column DHP, all 7,683 data rows | DHP: 0 blank, 3 zero, 0 negative

## 01258147-9046-4919-9896-3b7811db652a

The estimated charge for corridor 119 is €766.09, and an €800 budget is sufficient, as the margin is €33.91.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 119: area label '63,8', flat '-'
- SRC_9d189c949620 | IfcSpace #7627 Name='119' (GlobalId 2yu9t5gFecDw4PK0F5sh2s), Body representation (IfcFacetedBrep), world coordinates | footprint 63.84 m², Z 14.30-17.30 m

## 013024a7-2f68-4456-9895-83705b069bb4

GRIFFITH AVENUE has the most records with 1005 total, while searching only GRIFFITH AVENUE yields 1003 because two records use the variant spelling "Griffith Avenue" which are not merged during normalization.

### Evidence
- SRC_a9426f7d7b10 | Street, case-insensitive trimmed match = GRIFFITH AVENUE | 1005 records ("GRIFFITH AVENUE" 1003; "Griffith Avenue" 2)
- SRC_36c9e32d5795 | paragraph 1 | Ignore English letter case when a question asks for street normalisat…

## 01711f46-41be-44b0-86a3-da28d430f6a6

The raw-height-difference area at or above 6 m inside the Eastern blocks study is 15,779.44 m², which is 13,413.25 m² larger than the excluded hole's area of 2,366.19 m².

### Evidence
- SRC_157f7bbe36d1 | feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study interior ring (hole), area 2,366.19 m²
- SRC_6341327af7f5 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | raw DSM-DTM values incl. hole pixels

## 0193ab0c-74a8-402c-9ade-314c7b6d27ea

Am Zwirngraben has the highest Tilia share among eligible streets at 43.75% (7 Tilia out of 16 records).

### Evidence
- SRC_3b4b65dd8e3d | all 395 wfs:member features, strname and gattung | street counts and Tilia counts by strname

## 01f0de00-a6da-4738-9a38-2fbb02f35f88

No, bicycles are prohibited for this replacement trip, and the vehicle's wheelchair flag indicates it can accommodate at least one rider in a wheelchair.

### Evidence
- SRC_26d049dc8687 | trip_id=02-WER-R-73-T5_WD07-BW0001, bikes_allowed and wheelchair_accessible | bikes_allowed=2; wheelchair_accessible=1
- SRC_acc30d17ad8d | Reading conventions, sentence 5 | Trip bike flag 2 prohibits bikes; wheelchair vehicle flag 1 indicates…

## 0281d61c-f50b-486a-af46-d9c7602461dd

Customer accounts increased by 22.94% (from 632,112 to 777,143), while energy sold decreased by 7.58% (from 11,163,191,491.69 kWh to 10,316,741,850.16 kWh).

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells K31 and K42 | number of customers (customer accounts) 2007/2008 632,112, 2018/2019…
- SRC_2c00a653a45a | sheet Sheet1, cells D31 and D42 | energy sold 2007/2008 11,163,191,491.69, 2018/2019 10,316,741,850.16

## 0296d851-01f1-4ee4-8355-c54a9239419a

No, those rows are not invalid trees and should not be removed. The empty uuid_tlm3d values belong to BK_ records from the city tree register, indicating a lack of a swisstopo source object rather than an error, so they must remain in the inventory.

### Evidence
- SRC_2af3e1e5670c | properties.uuid_tlm3d is null, grouped by baumnummer prefix | 77,229 null uuid_tlm3d, all with BK_ IDs
- SRC_9695810b87c3 | result.notes, sentence 'Stadtweites Bauminventar basierend auf dem Baumkataster ...' | The inventory combines the GSZ tree register (Baumkataster) with swis…

## 02b49f14-9564-4b95-9116-e1f35b18c45b

No, the supplied raster window covers only 79.98% of the eThekwini boundary, leaving 20.02% outside the window.

### Evidence
- SRC_5150452c4fae | features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²
- SRC_a062e48f5968 | raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011

## 033363ff-9b6a-4855-86e9-d9ba08844a22

Joining the flattened address list (3 items) with the ext_ids list (2 items) on the RNB ID produces 6 output rows, which represent 1 building.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=X1MQXNXA5C4P].addresses and [rnb_id=X1MQXNXA5C4P].ext_ids | 3 addresses, 2 ext_ids

## 045f80fd-c218-45b4-930a-62732069e130

No, the result cannot be labeled "tree-canopy cover" because the raw difference grid identifies any raised surface (including buildings, vessels, and vegetation) rather than just trees, and the study area is a hypothetical geometry without land-cover classification.

### Evidence
- SRC_6341327af7f5 | band 1, rows 2823-3817, cols 1684-3728 (pixels centred in Southern jetty study) | Southern jetty study: 11,490 of 1,386,248 selected pixels >= 6 m
- SRC_d6fbb6c886a0 | band 1, rows 2823-3817, cols 1684-3728 (pixels centred in Southern jetty study) | terrain values subtracted for Southern jetty study

## 046cefe8-3337-43de-a98e-2de3e9e7bdbb

Under the historical consumption test, 149 kWh is eligible while 150 kWh is not, because the rule requires consumption to be strictly less than 150 kWh per month.

### Evidence
- SRC_e7bcea2ef31f | resources[4].description (Annual Free Basic Electricity Claims (2008/2009 - 2017/2018)) | catalogue resource 'Annual Free Basic Electricity Claims (2008/2009 -…

## 04bdf36c-3bd6-4168-8f92-bfc7846e0d9f

There are 1122 records marked Poor, representing 7.03% of all 15,962 DCC rows and 7.47% of the 15,015 rows with a recorded condition.

### Evidence
- SRC_a9426f7d7b10 | Condition = "Poor (Low Vitality/Extensive Defects)" | 1122 records

## 05464cf6-dd3d-4f07-a50c-963b641b3f25

No, the owner of S9A8TZSDNXME cannot be identified from the provided package because the source files do not contain an owner field, and parcel links are geometric intersections rather than ownership assignments.

### Evidence
- SRC_73c107c36dd2 | [rnb_id=S9A8TZSDNXME].plots | 14 plots; largest 59350298AD0274 ratio 0.9209
- SRC_e0d7a21e2e5b | paragraph 3 | bdg_cover_ratio is the share of the building covered by that parcel,…

## 05ac854c-6230-4fba-a949-52a328d4e3d6

No, the difference of 68,987 records cannot be described as trees planted since the older dataset because the inventory file is a derived, older snapshot that includes both existing tree records and new landscape model points, whereas the register is the current source with continuous maintenance.

### Evidence
- SRC_6d18ee871a91 | FeatureCollection features (count) | 81,142 register records
- SRC_2af3e1e5670c | FeatureCollection features (count) | 150,129 inventory records

## 0658934a-d449-4c6f-a13a-42811b3ec7ea

Across the buildings, 107.63 m² of roof area passes the orientation-and-tilt screen, leaving a hypothetical peak panel capacity of 11.84 kWp.

### Evidence
- SRC_535ab8cab643 | LoD 2.2 RoofSurface faces features[0] 0503100000004562 face 17, features[1] 0503100000004563 face 24 | passing faces: 4562 44.74 m², 4563 26.15 m²
- SRC_a3f4365c0e45 | LoD 2.2 RoofSurface faces features[2] 0503100000004567 face 15 | passing faces: 4567 36.74 m²

## 06ac27b3-c6e6-4a34-a4bb-8bb0fca5fb19

Yes, the CSV contains a full 2008 column with 12 populated months, totaling 5,292,351.

### Evidence
- SRC_1ca120860499 | column 2008, rows January-December (lines 2-13) | 2008: 12 populated months, sum 5,292,351
- SRC_1ca120860499 | row Totals (line 14), column 2008 | 2008 Totals = 5,292,351

## 076e61fe-9035-4074-8fb9-0859237cf23f

Wajir has lower total transport-asset ownership (10.7%) and lower pragmatic one-hour access share (24.21%).

### Evidence
- SRC_4a8d9f329087 | page 8, Table 1, row Wajir | Wajir household asset ownership total 10.7%
- SRC_4a8d9f329087 | page 14, Table 3, Scenario 7 column, rows Garissa, Wajir | Garissa 35.35 [30.32–37.52]; Wajir 24.21 [21.47–27.23]

## 080a2f5a-7089-4a17-830c-0b077d7654cb

No, it is not possible to turn that panel screen into an annual electricity-generation figure from this packet alone. The packet provides only geometry and roof orientation data, lacking any solar irradiance, specific yield, shading, temperature, inverter, or system-loss data required to calculate annual energy. The hypothetical screen includes recorded b3_hellingshoek 15°–50° and b3_azimut 90°–180°, both inclusive, resulting in a total panel area of 59.20 m². This hypothetical peak capacity is 11.84 kWp, but without irradiance and yield data, an annual kWh figure cannot be derived.

### Evidence
- SRC_535ab8cab643 | LoD 2.2 RoofSurface faces features[0] 0503100000004562 face 17, features[1] 0503100000004563 face 24 | passing faces: 4562 44.74 m², 4563 26.15 m²
- SRC_a3f4365c0e45 | LoD 2.2 RoofSurface faces features[2] 0503100000004567 face 15 | passing faces: 4567 36.74 m²

## 08632a10-8d56-4220-90d1-dafbf2c1c615

Yes, the recomputed total of 5,785,469 agrees with the Totals row. The 2010 column contains 12 populated months, and the sum of these months matches the Totals row value. The highest month in 2010 is July with 532,181.

### Evidence
- SRC_1ca120860499 | column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469
- SRC_1ca120860499 | row Totals (line 14), column 2010 | 2010 Totals = 5,785,469

## 08a9074e-4b17-4919-a1a7-c10ee49fc3dd

No, we cannot obtain the exact median for the combined group by weighting the two published medians because the underlying distribution of consumption for the 5,255,021 total dwellings is not published. The exact combined median must lie between 5,703.8 kWh and 13,771.1 kWh, but the precise value cannot be calculated because the underlying distribution of consumption for the 5,255,021 total dwellings is not published. The exact combined MEAN is the count-weighted mean of the means = 11,978.6 kWh.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells B27, O27, AB27, I27, V27, AI27 | 2024 gas counts, means, medians: Detached, Purpose built flat
- SRC_68eec9486ea6 | line 5 | Means, medians, sample counts and population totals are different qua…

## 0946babd-9f63-4e6c-94d4-d0fc7e8f6a36

No, the highest monthly entry did not stay in the same month; the peak shifted from October in 2009 (594,067) to July in 2010 (532,181).

### Evidence
- SRC_1ca120860499 | column 2009, rows January-December (lines 2-13) | 2009: 12 populated months, sum 6,302,847
- SRC_1ca120860499 | column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469

## 094b1a00-0341-464e-8bc8-0d46eca99ab5

No, this cannot be called a matched comparison because the X7 = 0 group contains only one configuration (n = 1) while the X7 = 0.1 group contains five configurations (n = 5), and the X8 (Glazing Area Distribution) setting differs between the two groups, meaning the difference in means mixes the effect of X7 with a change in X8.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 50, 98, 146, 194, 242, columns A:J | X1 = 0.98, X6 = 2, X7=0.1: 5 rows
- SRC_5d3e57420268 | sheet Φύλλο1, row 2, columns A:J | X1 = 0.98, X6 = 2, X7=0: 1 rows

## 09b82bdd-6c34-444b-8f24-46f380627272

The rectangle area is 1,881,285.72 m² and the mean record density is 3.39 records per m². This density includes all point records, including noise and water returns, and must not be presented as a uniform pulse density.

### Evidence
- SRC_43a81f2c544c | public header block, number of point records | 6,373,072 point records
- SRC_43a81f2c544c | public header block, min X/max X/min Y/max Y | X 1264500.00 to 1268999.99, Y 220500.00 to 224999.99 ftUS

## 0a6abad0-8a30-4929-9db5-8954c8208223

You should join on the combination of RAD_TYPE, RAD_EMP_NO, and INV_TYPE, as the Latin species name alone is insufficient because 91,090 EMP_NO values appear under different INV_TYPE codes, and the Latin name only matches 327,453 of the 327,453 matched pairs.

### Evidence
- SRC_0de361fa3c73 | column Essence_latin, value counts | 807 distinct names; top 'Acer saccharinum' 29,562 rows
- SRC_6df6aac073d6 | header row | columns RAD_TYPE, RAD_EMP_NO, RAD_DHP, RAD_DATE_PRISE, ESSENCE_LATIN

## 0af88b7d-e542-4268-8b1a-faf2bfbbbf36

The mean raw Act_height is 8.72, while the mean after removing strictly positive values is 8.83, with 30 values removed. These 30 values are not bad measurements; they represent valid records such as stumps or vacant positions, as confirmed by the source notes.

### Evidence
- SRC_3670aa7c7878 | Location = "Foxrock-Carrickmines", Act_height | 2483 records; raw mean Act_height 8.72
- SRC_3670aa7c7878 | Location = "Foxrock-Carrickmines", Act_height > 0 | 2453 records; mean 8.83

## 0b24a2ac-60dd-4a17-bbf0-da7128b24bb3

No, the supplied 3D file contains 200 features, all labeled as 'Stamm', but this does not indicate that the full service lacks crown models because the full service has 300,258 features (2.00 times the inventory records), and the supplied view is a bounded subset that cannot be extrapolated to the full service.

### Evidence
- SRC_48dbc4d94819 | wfs:FeatureCollection@numberOfFeatures | service hits count numberOfFeatures=300258 (bauminventar_3d)
- SRC_3f651df50a11 | properties.baumteil (value counts) | Stamm 200

## 0bdc7a8d-544d-4251-9b80-a37f83565790

For CG81TDJ17AXG, there are 5 address links from BAN and 3 from bdnb, with 3 links having no ban_id.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].addresses[].source and .ban_id | 8 address links, sources {'BAN': 5, 'bdnb': 3}
- SRC_e0d7a21e2e5b | paragraph 3 | addresses contains known links, with id, optional ban_id, source, str…

## 0c038a49-9bfa-463e-8902-77cb2e8dadc9

The mean raw height difference is 2.9065 m and the mean after the admissibility filter is 2.9143 m; their unrounded difference is -0.0078 m.

### Evidence
- SRC_157f7bbe36d1 | feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700
- SRC_6341327af7f5 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | raw DSM-DTM values

## 0c1794db-da2d-4452-b3a2-4e832094ddad

No, Total_Building_Area is not a suitable unique key because it has 4 distinct values that repeat across 812,636 data rows, meaning a join on this column would match many rows to each value. The column contains 4 distinct values: 85.91 (216,988 rows), 107.69 (201,892 rows), 130.81 (197,088 rows), and 91.66 (196,668 rows). These values correspond to specific building types (Bungalow, Terraced, Semi Detached, and Detached) rather than unique building identifiers. Therefore, the column is not a unique key and should not be used for joining records.

### Evidence
- SRC_e962e3fc4df4 | column Total_Building_Area (column U), lines 2-812,637 | 4 distinct values across 812,636 rows
- SRC_89ab1f7a4441 | sheet ReadMe, cells A22 and E22 | Total_Building_Area: The total area of the building, which is used fo…

## 0c8afc53-a160-4849-b41f-cc627e853894

Yes, the mapped part contains 5,469 Mangroves-class cells covering an area of 0.41 km².

### Evidence
- SRC_a062e48f5968 | band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 95 | Mangroves (95): 5,469 cells, 0.41 km²
- SRC_5150452c4fae | features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²

## 0d64fd67-bf44-49c9-848c-d40a7b176930

No, a clean ERA5LandPlus check does not justify stating that neither SARAH series contains gaps because the report explicitly found NaN gaps in both SARAH-2 (6.18% missing) and SARAH-3 (0.78% missing), and the report explicitly states that the radiation series cannot be called complete due to these gaps.

### Evidence
- SRC_bcf6d961527d | PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'For SARAH-3, the higher number of SID ...' | SARAH-3 worst-case SID NaN ~1300 of ~166536 hourly stamps

## 0df244bf-c3f1-41e6-ab44-56cfe5df630c

No, Tilia is not equally common in the park and street layers. Within the park layer (838 records), Tilia accounts for 31.50%, while within the street layer (395 records), it accounts for 44.05%. The difference between these percentages is 12.55 percentage points.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, gattung | park-layer gattung counts
- SRC_3b4b65dd8e3d | all 395 wfs:member features, gattung | street-layer gattung counts

## 0e000229-2b6a-467a-9c84-5f79b7c5a2ce

No, the hourly export did not drop leap day altogether; it has 23 hourly rows, and the hour label 4 is absent.

### Evidence
- SRC_9653e8986c3b | dteday=2012-02-29, instant 10056-10078, hr column | 23 rows; absent hr 4

## 0e42ae13-4308-4c6f-bac4-7bd52ffb0001

No, the absolute difference between the indices is 3 levels, but it cannot be called a three-metre drop because the level index system does not measure height or elevation; the source notes explicitly state that level indices order levels and do not measure height.

### Evidence
- SRC_9d999a4195e2 | stop_id=10920, level_id | level_id=Level -3

## 0e5910dd-11ac-4688-b476-8f80d528a572

The workbook does not provide a unit for Total_Building_Area that can be used as a floor-area measure; the field is labeled 'Total Building Area' but its unit is 'kWh/year' (energy per year), which contradicts the field name and its description, making it impossible to treat as a floor area without explicit confirmation from the publisher.

### Evidence
- SRC_e962e3fc4df4 | column Total_Building_Area (U), all data rows | 4 distinct values: 85.91, 91.66, 107.69, 130.81

## 0f0bc4fc-0b6f-4977-b12d-6566baaf2438

86 gender responses are unaccounted for, and the denominator consistent with the printed 50.4% male is 1828.

### Evidence
- SRC_f2859e17ab7b | page 6, section 'Results' | text describing 50.4%

## 0f22c57c-6c9e-4237-b4d1-e72411f4bdc7

The map's fill color brown indicates the building is made of adobe, and the roof symbol (an 'x' with a small circle) indicates a single-story roof.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, brown=ADOBE

## 10005598-b3b5-46e5-816e-94f0b4aab084

At the 200 high-risk Nairobi locations, 550 road deaths and 1,060 injuries would fall, based on the report's 55% share of deaths and 53% share of injuries.

### Evidence
- SRC_78771532494d | excerpt p.13 (original p.14, printed p.11) | 200 high-risk locations = 55% of deaths, 53% of injuries

## 10441392-e0d0-4f31-8387-759905d7eb5f

Among the 2,045 register entries for strasse 'Uni Irchel, Winterthurerstr. 190', the most common native genus is Quercus, which appears in 323 entries.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr

## 104a966e-3b7d-4f38-bd2b-4850a6df4ca6

Yes, using the model-world axis-aligned bounding rectangle as floor area would overstate the modelled horizontal footprint by 224.58 m², which represents a 351.79% overstatement relative to the actual footprint of 63.84 m².

### Evidence
- SRC_9d189c949620 | IfcSpace #7627 Name='119' (GlobalId 2yu9t5gFecDw4PK0F5sh2s), Body representation (IfcFacetedBrep), world coordinates | footprint 63.84 m², Z 14.30-17.30 m

## 108e75f2-6d91-40ab-9d74-e8f62b4e9b12

Yes, the addresses 281 Rue du Faubourg des Postes (ID 59350_3312_00281) and 281 BIS Rue du Faubourg des Postes (ID 59350_3312_00281_bis) are linked to the same RNB building 46JPDFD7KW3E.

### Evidence
- SRC_c49f7085fa41 | addresses[id=59350_3312_00281] in [rnb_id=46JPDFD7KW3E] | 59350_3312_00281 (281 Rue du Faubourg des Postes) linked to 46JPDFD7K…

## 117d1775-5e21-4216-be9f-93051de19297

No, the storey counts cannot be determined because the OCR failed to read the storey numbers for the Stage building, and the Theatre label was not located by OCR on sheet 2.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols

## 11a6a660-a758-4433-acb6-f394237db28b

3 users reported improved physical health and 54 users reported it had not.

### Evidence
- SRC_f2859e17ab7b | page 10, Table 4, block 'Improvement in physical health from use of green spaces' | Improvement in physical health from use of green spaces (n = 57): Yes…

## 11d58094-1c11-4694-b74e-08de597ed8b4

No, the passenger-station CSV is not a complete one-to-one copy of the XML's StopPlaces. There are 2,792 shared station GUIDs, 0 GUIDs unique to the CSV, and 8 GUIDs unique to the XML. The XML contains 2,800 StopPlaces in total, while the CSV contains 2,792 rows.

### Evidence
- SRC_300616157ffd | column Id_Gare, rows 2-2793 | 2792 station rows, 2792 distinct Id_Gare

## 121f2e2d-e6b2-4545-acda-2237faf3691c

No, the 2,389 concatenated stop IDs represent 2,265 unique stop IDs, not physical bus stops, because 124 stop IDs appear in both archives and are identical records rather than distinct physical locations. The 2,265 unique IDs correspond to 1,336 distinct coordinate pairs and 884 distinct names, indicating that many IDs are directional or bay variants sharing one name and point. Since parent_station is empty for every row, the feed defines no grouping into physical stops.

### Evidence
- SRC_625739440a7f | stops.txt, stop_id column | 966 stop rows

## 1253846b-a687-4337-8d9d-bd84c1e9100f

The optimal pair is North quay study and Inspection corridor, with a total cost of 17,538.88 units and a distinct qualifying area of 20,871.13 m².

### Evidence
- SRC_f717c60ec3d8 | feature_id=95c4250e-0f5e-451e-ae3b-43e00d23d466, hypothetical_audit_cost_units | North quay study cost 11,504.55

## 125fe809-2cb5-4372-9894-0e6558d72e10

The hypothetical 160.5 m² room requires 1.12 kW of installed lighting power and generates 2,999.75 kWh of annual energy.

### Evidence
- SRC_e962e3fc4df4 | line 2, column Lighting_Density | Lighting_Density = 7 W/m²

## 12899bc7-a928-41e5-8743-cd0985234912

The pair CG81TDJ17AXG and 46JPDFD7KW3E gives the greatest combined area of 4,989.67 m².

### Evidence
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m²

## 129b49fc-d320-4d8a-b08c-860d597cd936

The focus building's LoD 2.2 mesh volume is 13.8% smaller than its LoD 1.2 mesh volume.

### Evidence
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid (25 faces), decoded vertices | closed-solid volume 582.1 m³

## 129e782e-be8c-4a6a-91e7-232f69932a7a

The earliest scheduled arrival at Nilai Sentral is 09:45, achieved by bus N30B (trip R1705041_T2) departing Port Dickson Terminal at 07:30 and arriving at Nilai Sentral Terminal at 09:45. This itinerary satisfies the 8-minute minimum transfer requirement at the interchange group. No other buses meet the criteria under the provided briefing assumptions.

### Evidence
- SRC_e4d02c4824ef | stop_times.txt, trip_id=R1705041_T2, stop_sequence 1 (TPD_PD) to 58 (T1_T1R) | N30B dep 07:30 TERMINAL PORT DICKSON, arr 08:27 TERMINAL ONE

## 12a9ebdb-ea69-446c-897e-41aefba64d56

The total cost is €3,475.08, calculated as €1,575.29 for labels before 07:00 and €1,954.20 for labels from 07:00 to 23:45.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 quarter-hour rows used for the tariff

## 12ab2471-7560-47ae-a8f6-0dd4976c9e2a

No, it is not possible to rank bus routes from these files because the dataset lacks bus route identifiers and passenger-journey exposure fields, making it impossible to calculate risk per passenger journey.

### Evidence
- SRC_a1c476447c98 | header row (all columns) | no route or passenger-journey column

## 1340f4ba-e1a9-4847-97b4-ed0e52e4db50

The hypothetical new net total would be 125,851 trees, which is 851 above the 125,000 benchmark and therefore passes it.

### Evidence
- SRC_6eef62cb8980 | annee=2025, solde_net_cumule | 2025 cumulative net = 114201

## 1372f704-3cc1-463f-bedf-146d8fe00b8a

No, it is not possible to determine what share of residents can walk to a public park in ten minutes from the provided files because the source data lacks population counts and includes no park layer or walking path network.

### Evidence
- SRC_5150452c4fae | feature properties | fields: shapeGroup, shapeID, shapeISO, shapeName, shapeType

## 14703786-e833-4cc1-a684-241e4fe116a2

The area is 320.0 km², not 449 km², because the nominal method overstates the value by 129.3 km².

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²

## 15328645-571a-404d-8048-fc1eff92d17a

No, the active XML flag alone is not enough to recommend the lift as working; the equipment-status.csv explicitly shows the state as KO (non fonctionnel). In NeTEx_20261102.xml, every equipment status attribute counts as an inventoried item, not a live working state. The state is computed from technical parameters reported by the equipment and maintenance updates, is updated every hour, and is not contractual for availability.

### Evidence
- SRC_ab3be2a176cc | LiftEquipment id=003f7009-a023-452e-9eb2-5d8067b93abb (line 190345) | ASC.PMR 1013 ASA5: status=active

## 1677ccc8-6951-44b7-8b13-0139d3ceea54

We have been given a period from January 1, 2011, to December 31, 2012, which includes 731 daily records. The yr code maps to calendar years as follows: yr=0 represents 2011 (365 daily records) and yr=1 represents 2012 (366 daily records). The total number of daily records is 731.

### Evidence
- SRC_7824dbf4af25 | yr and dteday columns | yr=0: 2011-01-01 to 2011-12-31, 365 daily records; yr=1: 2012-01-01 t…

## 16ec7355-7068-46bb-9800-d824a862313a

Across the six published entries from 2020 to 2025, the total gross plantings were 116,823, total removals were 2,622, and the net addition was 114,201. The net addition is calculated by subtracting the total removals from the total gross plantings. The 2025 entry was updated in June 2025.

### Evidence
- SRC_6eef62cb8980 | annee=2020 to 2025, columns plantes_annuel, abattus_annuel | 6 entries: planted sum 116823, removed sum -2622

## 170daeee-4afd-4aab-970d-8caac61246d7

The mapped Tree cover area in the 2021 edition is 70.4 km² larger than in the 2020 edition, representing an increase of 28.21% of the 2020 figure.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary

## 1724856f-448d-4a42-a653-a023f544c3cb

The percentage EUI change from line 4 to line 3 is -93.28%. No, this change cannot be attributed to the different HVAC parameters because 16 of 22 input variables differ between the two rows, making it impossible to isolate the effect of any single parameter.

### Evidence
- SRC_e962e3fc4df4 | lines 4 and 3, input columns | 16 of 22 ReadMe inputs differ

## 178eba84-14c0-4ac7-9f1b-6e38e6fb578d

The highest simultaneous reported total for MT_125, MT_162, and MT_200 on 16 January 2012 was 1,605.64 kW, which is less than the sum of the three separate maxima (1,682.72 kW).

### Evidence
- SRC_c895480d4a54 | columns MT_125, MT_162, MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | combined MT_125+MT_162+MT_200 on 2012-01-16: peak 1,605.64 kW at 18:45

## 17a24aeb-88ff-4a13-9570-eb4316b7021e

No, the combination does not make sense because the bill's 125 MWh monthly consumption is inconsistent with the P011 profile definition, which specifies a maximum annual consumption of 4 MWh. The first thing to check is whether the customer's profile assignment is correct, as the monthly figure of 125 MWh far exceeds the annual threshold of 4 MWh required for the P011 category. Additionally, the corrected raw ratio for February 2024 is 1.136, and the correction factor is 1.128%, which are profile-wide aggregates rather than a customer's specific ratio.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, mois_annee=2024-02-01, columns ratio_consommation_corrigee_consommation_brute_profil_p011_grdf, ratio_correction_climatique_car_p011_grdf | February 2024 P011: corrected/raw 1.136, correction/CAR 1.128%

## 17c8a8c6-6ca6-4f70-8002-b406a74cba4f

No, counting IfcSpace entities does not tell us the number of apartments. The source indicates there are 285 IfcSpace entities, but only 80 distinct nonblank flat-label values exist, meaning 40 spaces carry the native "-" placeholder.

### Evidence
- SRC_9d189c949620 | AR_Ruum.722_Eluruumi_number on every IfcSpace | 80 distinct flat labels, 40 '-'

## 17ec9b34-128e-422e-a46b-d7b2ec6dad1e

Two buildings, AFNXDGS3A76N and RPJ52H7SWNR2, still need an outline before their footprints can be measured because their shape is only a Point.

### Evidence
- SRC_19befa46a111 | feature id=RPJ52H7SWNR2, geometry | RPJ52H7SWNR2 shape is a Point

## 185c14fc-4d8b-452b-a630-dce2fe7729a7

For the 2024 gas sample in England and Wales, the typical use is described by the median of 10,012.3 kWh, while the mean is 11,191.4 kWh, which is 11.78% higher than the median.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells Y27, AL27, L27 | 2024 All dwellings gas: mean 11,191.4, median 10,012.3 kWh

## 18983a50-4abf-437f-8869-6f52830e7391

No, the supplied DCC export does not contain X/Y or latitude/longitude columns; 1241 records have Street recorded as null.

### Evidence
- SRC_a9426f7d7b10 | Street is null | 1241 records

## 18a9e136-04af-40c8-87e1-5508ab351834

No, we cannot get an exact count because the 100–199m band straddles the 150m threshold, resulting in a minimum of 17 users and a maximum of 27 users.

### Evidence
- SRC_f2859e17ab7b | page 8, Table 3, block 'Proximity of house to preferred green space' | Proximity of house to preferred green space (n = 57): <50m 13, 50 – 9…

## 19015b3f-d8b7-462e-b7c8-c78a8ce91cdb

No, the casualty is not the driver; the casualty is a passenger (age 0) and the associated vehicle's driver is 60 years old.

### Evidence
- SRC_a1c476447c98 | collision_index=2025010606376, vehicle_reference=1 | vehicle_type 11, age_of_driver 60

## 190c08e7-49a7-4188-b2ea-c1056051e2eb

There are 285 spaces marked heated and 0 explicitly unheated, but this is not evidence of metered heating use because the flag indicates a design classification rather than a metered reading.

### Evidence
- SRC_9d189c949620 | AR_Ruum.720_Köetav_pind on every IfcSpace | True 285, False 0

## 191501a2-bcbd-466c-809e-a67a8c352af8

There are 727,810 records labelled 21, but you cannot confidently rename this class "trees" because the packet provides no definition for code 21, and it is not a standard class in the ASPRS LAS 1.2 specification.

### Evidence
- SRC_f0fbee606ae6 | point records, classification field (all records) | 24,049,593 records; codes [1, 2, 7, 9, 21]

## 1922f8cc-1712-4f2d-b74d-3e1d5ca54b8b

You should take either the N50 (trip R1705007_T6) or the N52 (trip R1705016_T3) departing at 08:30 from Terminal One, as both arrive at Nilai Sentral at 09:15 on Tuesday, 3 November 2026.

### Evidence
- SRC_625739440a7f | stop_times.txt, trip_id=R1705007_T6, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 08:30 TERMINAL ONE, arr 09:15 NILAI SENTRAL

## 19aaa756-f839-4c0a-b5e9-74e3f468d757

No, the OsmRoad record count of 20,666 does not represent the number of separate roads because the single street "Hämeentie" is stored as 159 separate way records.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmRoad, grouped by properties_json.osm_type | 20666 OsmRoad records: way 15298, node 5277, relation 91

## 19c14448-43f4-4a17-9571-c544b1cdb88b

No, you cannot mix the inventory values (x/y in millions) and the GeoJSON coordinates (degrees) directly in a 75 m distance calculation. The inventory values represent Swiss LV95 metres, while the GeoJSON coordinates are longitude and latitude degrees, which must be transformed to EPSG:2056 metres before any distance computation. The inventory values are approximately 2.68 million and 1.25 million, whereas the transformed coordinates are approximately 2683.78 and 1252.02 metres. This transformation ensures the distance calculation uses consistent units.

### Evidence
- SRC_d4e2d2d292c6 | paragraph 1, sentence 'For hypothetical planar distance/area questions, transform ...' | Transform native lon/lat from EPSG:4326 to EPSG:2056 with x/y order a…

## 1ae0ebbd-e58a-4b76-8d0b-ca3981eea2c0

The area covered by both circles is 189.39 m².

### Evidence
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)

## 1af4836b-738a-4c81-86c7-59930c609c8d

The 2,868 rows in stops.txt are not a count of boarding platforms because they include 778 generic pathway nodes, 226 stations, 746 entrances/exits, and 1118 generic nodes, which are distinct from actual boarding platforms. Of the 778 stop/platform-coded rows, 526 represent numbered train platforms, while 224 are rail replacement bus stops and 28 are other non-platform locations. Additionally, 3 rows with blank location_type are named like station nodes rather than platforms.

### Evidence
- SRC_9d999a4195e2 | column location_type, all rows | blank: 778, 1: 226, 2: 746, 3: 1118

## 1b5c617d-c179-4340-b0b6-fc2d616c3c39

The teaching CSV contains 8 client series, while the original dataset describes 370 clients.

### Evidence
- SRC_c895480d4a54 | header row (line 1) | header: timestamp + 8 client columns

## 1b8082c9-8205-47c8-b0b7-ddc9151a6852

No, the field `is_active` indicates whether the RNB identifier is active, not whether the building is currently occupied; the status field describes the physical state (e.g., "constructed"), and the records contain no data on occupancy or metered energy consumption.

### Evidence
- SRC_c49f7085fa41 | all objects, fields is_active and status | is_active {True: 100}; status {'constructed': 100}

## 1c02e517-afb6-4790-8cd9-56792cd47f0e

No, the later closing time on the holiday does not mean the station is open longer; in fact, the holiday interval is shorter by 60 minutes.

### Evidence
- SRC_fe5a1ab1b0b3 | Gare=Massiac - Blesle, UIC 0087734871, Jour=Samedi (line 3666), columns Horaire en jour normal and Horaire en jour férié | Samedi: normal 06:35-18:50, holiday 10:40-21:55

## 1c7bc3e3-d5a5-49dd-9a44-cca55bdcf537

The supplied building with the largest measurable footprint is CG81TDJ17AXG, with a size of 4,002.49 m². There are 98 polygon buildings with measurable footprints, totaling 17,085.10 m². The mean footprint for these buildings is 174.34 m².

### Evidence
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m²

## 1d1103b2-a67f-4a14-b22f-993a3dad5ea9

There are 12 records within 75 meters of WD-10651, including the anchor, with the farthest record at 70.99 meters and the nearest record outside the circle at 117.77 meters.

### Evidence
- SRC_6d18ee871a91 | all features within 75 m of WD-10651 (EPSG:2056) | 12 records within 75 m incl. anchor

## 1d545a2a-0164-4267-b383-c765415ae5b2

Yes, the feed indicates the rider can remain on board via a trip-specific type 4 transfer at Flinders Street Station, with a scheduled separation of 240 seconds (4 minutes) between the incoming arrival at 15:40:00 and the onward departure at 15:44:00.

### Evidence
- SRC_d06cdc5bef2e | trip_id=02-ALM--73-T5-2212, stop_id=11214, stop_sequence=14, arrival_time | incoming arrival 15:40:00

## 1d6a4082-81b1-4681-a180-6c133921a3b3

The detached-house group used 8,704.6 kWh more gas per capita than purpose-built flats in 2024, resulting in a ratio of 2.32.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells O27, V27 | 2024 mean gas: Detached 15,295.8, Purpose built flat 6,591.3 kWh

## 1d73f7b8-7e34-441a-9f9e-3045a48836d1

No, the final record is labelled '2018/2019', a split-year period, and the source files do not state the start and end months of a period, so a January-to-December interval is not known.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cell A42 | period label '2018/2019' (stored as text)

## 1dc0217e-65ca-463e-8274-3f8a4417e15e

Seven equipment IDs were added, one disappeared, resulting in a net change of +6. The specific IDs added include lifts at Strasbourg, Herrlisheim, Rémilly, Saint-Agne, and other stations, while the single ID that disappeared is an escalator in Marseille Saint-Charles. There are 2,536 IDs present in both editions, and 8 IDs changed names or locations between the two files.

### Evidence
- SRC_6afa987dea8c | placeEquipments (Lift/Escalator/TravelatorEquipment @id) | 2,537 equipment ids

## 1dcc2703-7442-4618-9ae2-35d2a178236c

The CSV and workbook join on all eight features with 768 matching tuples; however, there is 1 Y1 cell differing by more than 1e−10 (row 32, value 6.366 vs 6.37) and 0 Y2 cells differing by more than 1e−10, meaning the CSV is not an exact replacement for the workbook.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns A:J | 768 workbook data rows

## 1e0748e7-b9ae-43cb-ae1d-a587a67e666d

No, it is not possible to filter these map cells to keep only classifications with at least 90% confidence because the supplied rasters are single-band categorical Map files containing only class codes and do not include a per-cell confidence or probability layer, nor is there an InputQuality file supplied to provide such data.

### Evidence
- SRC_64eab3416b2b | TIFF band count and tag product_type | 1 band, LandCover Map

## 1e95c9f4-c419-4e37-8ad5-2169b2d6b674

No, the customer was not operating with no electricity demand for 2011 and 2012 because MT_370 has no positive values in those years; the first positive value occurred on 2013-01-01 00:15:00 at 8,086.49 kW. The customer's first positive value is 8,086.49 kW, which is 2,021.62 kWh (8,086.49 kW / 4). There are 153 zero rows between the first and last positive values, with the longest interior zero run lasting 1.2 days.

### Evidence
- SRC_c895480d4a54 | column MT_370, timestamp 2013-01-01 00:15:00 (line 70178) | MT_370 first positive value

## 1ed6a738-af9b-45ed-a5cb-c6e21b222150

Yes, 4 active trips on 4 November 2026 prohibit bicycles. We should not use the whole trip table's count of 134 bike-prohibited records because it covers the entire calendar period from October 30 to December 31, 2026, not just that single day, which would overstate the daily count by 130.

### Evidence
- SRC_26d049dc8687 | service_id in ['T5', 'T5+WD04_1', 'T5+WD07'], bikes_allowed=2 | 4 of 2,746 trips active on 20261104 prohibit bikes

## 1f1d2109-a75a-4ebf-99fa-e502391cf8bd

No, the newer map does not show a different label share across all classes; it shows a 22.73% difference in total cell labels, but this is due to different classification algorithms rather than real land-cover change.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary

## 1f2196ba-fa27-4423-a8ed-6f2d3859bd7b

No, the headline cannot be kept accurate because the 71% figure specifically refers to road traffic crash deaths in Nairobi between 2012 and 2018, not to all road deaths in Kenya for any period.

### Evidence
- SRC_78771532494d | excerpt p.13 (original p.14, printed p.11) | 71% of RTC deaths are pedestrians

## 1f444700-349c-444f-8cc1-b5b3579dab55

The single published figure to use is 114,201 trees, as this represents the net gain since 2020 calculated from the annual net column, whereas adding every cumulative entry double counts the total.

### Evidence
- SRC_6eef62cb8980 | annee=2025, solde_net_cumule | 2025 cumulative net = 114201

## 1f485499-dc32-4bff-af25-19fbe1592e36

No, the two supplied GeoJSON files cannot be used to locate buildings on a map because neither file contains any usable geometries; certificates-2022.geojson has 22 features with 0 usable geometries, while certificates-2025.geojson has 42 features with 0 usable geometries.

### Evidence
- SRC_001ef98f058f | features[*].geometry (FeatureCollection 'display_energy_certificate_2022.') | 22 features, 0 with geometry, 22 geometry null

## 1f683eb8-febb-44a9-a268-f5b235e82075

The actual all-row mean is 215.53 kWh/(m2*year), while equal weighting of the two group means yields 215.51 kWh/(m2*year).

### Evidence
- SRC_e962e3fc4df4 | columns Weather_File, Energy_Use_Intensity, lines 2-812,637 | 2030: n=403,966, mean 213.11; Historical: n=408,670, mean 217.91

## 1f776d8e-f5a9-4305-9eac-40821f7c4ce3

No, Age=0 does not establish that the tree was newly planted this year because the dataset is a 2019 inventory, and Age=0 is an undocumented code that does not necessarily mean the tree was planted in the current year.

### Evidence
- SRC_3670aa7c7878 | Tree_code = 607 (_id 1) | Act_height 15, Height 4, Age 0

## 201d819f-40ab-4733-a725-23279afe68d2

No, an end-to-end working step-free route to each quay cannot be promised because two of the five lifts (ASC.PMR 1014 ASA6 and ASC.PMR 1013 ASA5) are marked as non-functional (KO) in the equipment status, and the XML file does not publish path links between lifts and quays.

### Evidence
- SRC_5195dc68e716 | Id_equipement=ce27072a-9f61-49d4-b705-6d8201b3579a (line 2211), Etat de fonctionnement | ASC.PMR 1014 ASA6: KO

## 20547dbd-ac17-4440-babf-6b5023697715

No, you should not tell your colleague that there is no Outremont file in this package because the coverage table indicates the data is unavailable, not that the file itself does not exist. The separate file `outremont.csv` contains 7,683 data rows, and the catalogue confirms the resource was created on 2025-09-26.

### Evidence
- SRC_1da2ffe130b7 | result.resources[5] | 'Arbres publics - Outremont', last_modified 2026-07-20

## 20560b39-7aed-4bee-a217-b49e57ffb3a7

The difference is +57.04, and the severity-adjusted serious total should be described as a modelled estimate, not a count of recorded serious casualties.

### Evidence
- SRC_65a39d9d2386 | police_force=43 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Thames Valley: recorded serious 677, adjusted 734.04, fatal 58, IBRS…

## 20abdd42-06bf-4526-a214-a71727cffccd

Recorded annual rentals grew from 1,243,103 in 2011 to 2,049,576 in 2012, representing a 64.88% increase.

### Evidence
- SRC_7824dbf4af25 | cnt summed by yr | 2011: 1,243,103; 2012: 2,049,576

## 23183b3d-bb34-42df-a4d5-d09b9675f65f

No, the built-up cells cannot provide the length of the road network because the data classifies buildings, roads, and other constructed surfaces into a single class, and the files contain no road centrelines or road class, so road-network length (km) cannot be derived from cell counts.

### Evidence
- SRC_c0bd49744fb1 | section 2 (Classification values) | Built-up includes buildings, roads and other constructed surfaces; ur…

## 235dcbfa-6b38-4c5e-9301-63433546329f

The return journey via bridge BR1 and lift LI2 disproves the walking-only claim because the source assigns a traversal time of 162 seconds to this specific route, whereas the minimum time for the outbound leg is only 36 seconds.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:BON_BR1_vic:rail:BON_EN3_walkway_1, vic:rail:BON_BR1_vic:rail:BON_LI2_walkway_1, vic:rail:BON_LI2_11229_elevator_1 | vic:rail:BON_EN3 -> 11229 legs total 162 s

## 238b8e38-405e-4c37-85ba-0d6ad910cc3f

No, you cannot count every distinct Essence_Latin label in Montréal-Nord as a biological species because the data contains 155 distinct labels, many of which are non-taxon placeholders like 'SANS REMPLACEMENT' (600 rows), 'A CHOISIR' (195 rows), and 'VACANT' (78 rows) that represent site status rather than biological species.

### Evidence
- SRC_ed743ed98277 | column Essence_Latin = SANS REMPLACEMENT / A CHOISIR / VACANT | SANS REMPLACEMENT 600 rows; A CHOISIR 195 rows; VACANT 78 rows

## 23b0c7c2-3fd8-46a8-970e-af685f9921e2

No, severity adjustment does not increase the Hampshire serious-casualty total; it decreases it by a signed change of -43.11. The recorded total is 949, the adjusted total is 905.89, and the signed change is -43.11.

### Evidence
- SRC_65a39d9d2386 | police_force=44 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Hampshire: recorded serious 949, adjusted 905.89, fatal 37, IBRS 1632…

## 23c0498d-d5fd-438d-a182-75910d3f0cc9

PVGIS 5.3 was released on September 22, 2024, and the latest data year included is 2023.

### Evidence
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence 'PVGIS 5.3 was released on 22 September ...' | PVGIS 5.3 was released on 22 September 2024 [2].

## 241eb132-9788-4a3c-b0a4-0e608bed67b1

The European share of PVGIS traffic decreased by 15.00 percentage points (from 69% to 54%) and represents a relative change of -21.74%.

### Evidence
- SRC_bcf6d961527d | PDF page 12 (printed p. 10), section 3.1 Internet Access, sentence 'A large amount still originate from IPs ...' | Europe share now 54%, last year 69%

## 24e7193a-c829-4015-bb02-c38a492ab016

The X8 setting that gives the smallest Y2 is 3, resulting in a response of 16.08.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 554, 650, columns A:J | Y2 min 16.08, max 16.94 in subset

## 25902f49-b821-486a-979e-45bb375fe481

No, the dictionary does not support treating Coord_X and Coord_Y as longitude and latitude; they are defined as projected coordinates in the NAD83 MTM zone 8, while longitude and latitude are separate WGS 84 fields.

### Evidence
- SRC_38ac8a9325e9 | page 2, fields Coord_X and Coord_Y, Projection | Projection : Québec Modified Transverse Mercator (NAD83) – Québec MTM…

## 25f916dc-8087-4e0f-b415-f3402b9d4598

No, weather category 4 does not mean there were no rentals; the three recorded hourly examples for this category had rental counts of 36, 164, and 23, with a mean of 74.33.

### Evidence
- SRC_9653e8986c3b | weathersit=4, instant 586, 8855, 9124 | 3 rows, mean cnt 74.33

## 260fc976-4d30-495c-8875-3cf11eb8f533

No, the blank class-2 cells do not mean the ground elevation is zero; they indicate that no eligible bare-earth (class 2) record exists in those cells, leaving the elevation unknown. There are 189,376 cells with a maximum-return grid value but no class-2 grid value, which equals 175.94 hectares. The blank class-2 cell means its ground elevation is unknown, not zero.

### Evidence
- SRC_ab27302fdbf5 | band 1, all 452 x 452 cells (NaN = no value) | 202,361 cells with a value

## 26d00e48-fad6-4314-8386-2196ae87aafa

Yes, the calculated value of 281.89 matches the reported Energy_Use_Intensity of 281.89 to two decimals.

### Evidence
- SRC_e962e3fc4df4 | line 2, column Energy_Use_Intensity | Energy_Use_Intensity = 281.8934745101681

## 283d15fb-fb85-4643-8cdf-1453355d1e27

The snapshot contains 219,419 street trees and 116,876 off-street trees, for a total of 336,295 records.

### Evidence
- SRC_0de361fa3c73 | column INV_TYPE, value counts over 336,295 data rows | R 219,419, H 116,876

## 285f7282-a4d8-498b-bc20-9cea80403f10

The reported average FBE claims figure increased by 6,837 (7.08%) from 16/17 to 17/18.

### Evidence
- SRC_023c01f251ef | sheet Sheet1, cells B10 and B11 | 16/17 = 96,541, 17/18 = 103,378

## 289a8f13-c14b-488c-a596-9304a5e0253e

Foxrock-Carrickmines has 2483 records compared to Ballinteer-Marley's 823, and Ballinteer-Marley has the higher raw mean Act_height of 9.24 versus Foxrock-Carrickmines' 8.72.

### Evidence
- SRC_3670aa7c7878 | Location = "Foxrock-Carrickmines", Act_height | 2483 records; raw mean Act_height 8.72

## 289b4695-f1ec-41fd-85a7-6d55aa8fa619

There are 10 supplied buildings with a BDNB external reference but no BD Topo external reference, with RNB IDs: 9P9Q7A1KN78Z, SBSZGGYHDNFJ, AFNXDGS3A76N, CZ5GSPZNRB2T, WNP8P15PAA4H, V4EHWNB6TMTE, 6EPSJNF96AH7, 5VZKNY7G7FFG, GF5NDPT3BSQ3, and RPJ52H7SWNR2.

### Evidence
- SRC_c49f7085fa41 | all objects, ext_ids[].source | 10 buildings with bdnb but no bdtopo ext_id

## 29422909-83f4-4887-9623-716219cde8dc

The July 2026 row shows a raw consumption of 5,386 GWh and a corrected consumption of 5,442 GWh, resulting in a difference of +56 GWh. This computed difference of +56 GWh does not match the published correction of +55 GWh, creating a mismatch of +1 GWh. The files provide no explanation for this discrepancy.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, mois_annee=2026-07-01, columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf, version | July 2026: raw 5386, corrected 5442, correction 55 GWh

## 29606bcf-e0b7-438f-85e9-64ab9c184633

Roughly 5.17% of transport tweets were crash reports, which represents 1.50 reports per distinct crash.

### Evidence
- SRC_78771532494d | excerpt p.8 (original p.9, printed p.6) to excerpt p.9 (original p.10, printed p.7) | 870,000 tweets; 45,000 crash reports; 30,000 unique crashes

## 29bf25fc-b81d-4fbc-83c2-fb6a89cc2823

No, the provided space flags and areas alone cannot determine annual heating consumption in kWh or an energy-efficiency rating because the source workbook contains only design-model flags (such as the heated-area flag) and area labels, with no metered or billed energy data, no heating system performance metrics, and no climate data.

### Evidence
- SRC_9d189c949620 | AR_Ruum.720_Köetav_pind on every IfcSpace | True 285, False 0

## 29d0ff6c-c085-4545-a9e0-754b60b6c803

There are 54,562 paired valid pixels with a negative DSM-minus-DTM value, representing 0.34% of the total 16,000,000 valid pairs.

### Evidence
- SRC_6341327af7f5 | band 1, full 4000x4000 grid, minus terrain.tif band 1 | 54,562 of 16,000,000 pairs < 0 m

## 29d5566f-c795-4b6c-a2d5-2097b25ccbea

Yes, the daily rental totals and the hourly file reconcile completely with zero differences. There are 0 dates where the daily count totals disagree with the sum of the hourly counts. The total number of rentals is 3,292,679 for both the daily and hourly files.

### Evidence
- SRC_7824dbf4af25 | cnt column, all rows | sum cnt = 3,292,679

## 2a717a40-0b32-4bc8-a17c-58d405f5bc64

The report is missing the data for crashes occurring during the hours immediately preceding the curfew, as these pre-curfew crashes can fully offset the reductions seen during curfew hours, meaning the overall daily crash count is not lower.

### Evidence
- SRC_78771532494d | excerpt p.27 (original p.28, printed p.25) | curfew-hour reductions can be fully offset by more crashes just befor…

## 2a8b8787-8241-471b-8632-719c37740344

No, the sheet's 27.52 value is not the height above ground; it is the stored roof level. The recorded height above ground is 24.13 meters. The difference between the roof level and ground level is 24.13 meters. The building's recorded height is 24.13 meters.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: measured_height, measured_height_uom, highestroof, lowestroof, groundlevel, brec_buildingheightnn, bbox_min_z, bbox_max_z | measured_height=24.13, highestroof=27.52, groundlevel=3.39

## 2b40448a-dccc-422d-bf6b-6f8a04e1318a

The figure of 308 refers to all pedestrians involved in a collision involving a bus or coach, which is 22 more than the 286 pedestrians linked specifically to the bus vehicle record itself.

### Evidence
- SRC_65a39d9d2386 | casualty_class, joined on collision_index (+ vehicle_reference for linked) | pedestrians: 308 in bus collisions, 286 linked to bus vehicles

## 2bbd6309-d3ca-4458-b22d-11e2702ad6b4

After trimming spaces, 6060 of 16235 DLR records have nonblank Location text, covering 37.33% of the full export.

### Evidence
- SRC_3670aa7c7878 | Location, trimmed nonblank | 6060 of 16235 records

## 2c2bb10d-2a8e-490a-b2f0-585e9705eb39

No, the mean of all 96 reported values (164.34 kW) does not measure the same thing as the mean after dropping every zero (179.28 kW); dropping zeros raises the mean by 14.94 kW (9.09%) because the original mean included zero values that pulled it down.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-03-25 00:00:00 to 2012-03-25 23:45:00 (lines 43105-43200) | MT_162 2012-03-25: 96 rows, sum 15,776.25 kW-values, energy 3,944.06…

## 2ce7e6d7-3a30-4861-9815-656821dacf41

For S9A8TZSDNXME, 14 parcel links were returned, and parcel 59350298AD0274 covers the largest share at 92.09%.

### Evidence
- SRC_73c107c36dd2 | [rnb_id=S9A8TZSDNXME].plots | 14 plots; largest 59350298AD0274 ratio 0.9209

## 2d0f79df-75d4-4f3c-9b11-d956696b675e

No, the files cannot identify a specific bike station nearest to a resident with a bicycle available at 08:00 because the hour.csv and day.csv files lack station identifiers, location coordinates, or availability status per station. To answer this question, we would still need a list of all bike stations with their coordinates, a live or historical feed of bicycle availability at each station, the resident's exact location, and a walking route or distance to the nearest station.

### Evidence
- SRC_9653e8986c3b | header row | columns: instant, dteday, season, yr, mnth, hr, holiday, weekday, wor…

## 2d348a43-192f-4cd9-9e84-1c18222f6157

The North quay polygon area is 81,306.89 m² and the selected-pixel area is 81,307.13 m², resulting in a difference of 0.24 m². This difference is not necessarily a projection mistake but is expected due to the discretization of the raster support area, which counts whole 0.25 m pixels whose centres fall within the polygon.

### Evidence
- SRC_157f7bbe36d1 | feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700

## 2d756935-26c9-4eca-9350-06fd05f9c543

There are 8 returned tree points within 20 metres of the centre tree (including the tree itself), and 7 points excluding the centre tree. The farthest included point is 00008100_0029ded8 at 19.30 metres.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0014f10e, gml:pos | centre 00008100_0014f10e E 391969.38 N 5820205.05

## 2e6b0310-f051-44c2-bfc8-6950df0cff75

There are 94 distinct native art_bot labels and 36 distinct gattung labels across both layers. The art_bot label count cannot be presented as a count of biological species because 25 of these labels are cultivar or trade-name labels, 10 are genus-only 'spec.' labels, and some are hybrids.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, art_bot and gattung | park art_bot and gattung labels

## 2f0c8d1a-207d-4fe8-9e5d-9f2ac22471e2

The workbook contains 10 records labeled with periods from 08/09 to 17/18, and its value column header indicates it contains an average number of FBE claims per year, not a total count or household count.

### Evidence
- SRC_023c01f251ef | sheet Sheet1, cell A2:B11 | 10 records, 08/09 to 17/18

## 2f7e8409-c799-4e6c-9b61-1cf5204527aa

For the horizontal coordinate system, write NAD83(2011) / Washington North (ftUS) (EPSG:6597); for the vertical reference, write NAVD88 height (ftUS) (EPSG:6360).

### Evidence
- SRC_43a81f2c544c | WKT VLR (LASF_Projection 2112), COMPD_CS | NAD83(2011) / Washington North (ftUS) + NAVD88 height (ftUS)

## 2fa84d08-411b-43e4-b4ef-73184ab2d52e

The qualifying period labels are 2014/2015, 2015/2016, 2016/2017, and 2017/2018.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells H2:H42 and K2:K42 | screened columns, all 41 periods

## 2fba2039-aa20-487b-96c1-971e34125389

No, the difference is not evidence of a unit error; it is evidence of the site placement offset. The source states that the IfcSite placement is offset to Z = 14300 mm (14.30 m), meaning a storey with a declared elevation of 0 has a world Z coordinate of 14.30 m. The body of room 3-1 starts at Z = 14.30 m, which is consistent with the site offset and not an error. The separate FootPrint polyline placed in world coordinates gives 25.25 m², matching the Body footprint to 1.1e-10 m².

### Evidence
- SRC_9d189c949620 | IfcSpace #10599 Name='3-1' (GlobalId 2ca_7fVdg1tnEoP7lRg$Lz), Body representation (IfcFacetedBrep), world coordinates | footprint 25.25 m², Z 14.30-17.30 m

## 300bf545-6758-49eb-a8b1-d8d97a2552ca

The annual useful water-heating energy is 1192.07 kWh and the annual input energy is 1490.09 kWh.

### Evidence
- SRC_e962e3fc4df4 | line 2, column Domestic_Hot_Water_Usage | Domestic_Hot_Water_Usage = 0.5

## 30262197-7679-4899-8ed2-2d3dc3ec6fd0

The February 2024 timestamp indicates when the external reference link was created in the RNB system, not when the building was constructed. It specifically dates the creation of the record in the RNB system on 2024-02-06T14:22:50.243728+00:00 for the building record and 2024-02-08T09:57:45.847973+00:00 for the topographic link.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].ext_ids[id=bdnb-bc-24H3-19UD-18RU] | bdnb bdnb-bc-24H3-19UD-18RU, 2023_01

## 302f2280-31c8-4193-8679-c544e862c4e1

There are 61 rows with the Species "Suitable Planting Location," and 2 of those rows have the Condition "Fair (Reduced Vitality/Some Defects)," but these do not make them confirmed existing trees because the Species label itself indicates a planting location rather than a living tree.

### Evidence
- SRC_a9426f7d7b10 | Species = "Suitable Planting Location" | 61 records

## 305d78ae-c44e-4100-9629-82f6e03fa1e8

No, we are not justified in silently changing the stored maximum Act_height of 89 to 8.9 because the source documents explicitly state that recorded numerical statistics should not have unit conversions or undocumented class-code meanings altered, and the value can be flagged as a suspected outlier rather than silently corrected.

### Evidence
- SRC_3670aa7c7878 | Act_height = 89 (max) | Tree_code 194608, 205204

## 30a08018-04e6-4e57-9d9f-077ae330da2c

No, the calculation cannot recover exact annual kWh because the maximum kVA represents apparent power, not real power, and the load factor is defined relative to monthly billing peaks rather than a single annual maximum, making the product a kVAh figure that requires a power factor to convert to kWh.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells B42, J42, D42 and F42 | 2018/2019: kVA, load factor, sold, purchased

## 30da4003-e8d1-4a2e-80b1-f8321ca8d61e

Three other supplied markers fall inside or on the 400-metre limit: 1ZCBVGT8J9B2 at 244.70 m, 9P9Q7A1KN78Z at 321.98 m, and F4MYKX9KMHRT at 360.38 m. The nearest marker outside the limit is 42NA8YXEWBSH at 585.25 m.

### Evidence
- SRC_c49f7085fa41 | point of all objects; origin [rnb_id=CG81TDJ17AXG].point | 3 markers within 400 m of CG81TDJ17AXG

## 30fe1345-21de-4df6-aa0b-1e739ec1e7db

No, not every date has all 24 hour labels; there are 165 absent date-hour pairs on 76 affected dates, and 0 blank cells.

### Evidence
- SRC_9653e8986c3b | dteday and hr columns grouped by date | 165 absent date-hour pairs on 76 dates

## 3127a6d0-73b5-4748-a1fe-54fabd44bba2

The matched 2024 sample represents approximately 212.0 TWh of gas consumption.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells L27, Y27 | 2024 All dwellings: 18,942,019 dwellings, mean 11,191.4 kWh gas

## 332b362d-7b4c-4fdc-aa49-3c4874d1e331

The actual mismatching headers are Heating_Usage in the workbook (row 23) and Heating_Energy in the CSV (column Z). The workbook describes Heating_Usage as 'Total energy used for heating the building over a year' (kWh/year), while the CSV column in its role is Heating_Energy. Additionally, the order differs: position 22 in the workbook is Heating_Usage, whereas position 22 in the CSV is Total_Heating_Energy. Position 26 in the workbook is Total_Heating_Energy, while position 26 in the CSV is Heating_Energy. Match columns by name, not by position.

### Evidence
- SRC_89ab1f7a4441 | sheet ReadMe, column A (A2:A32) | 31 names; Heating_Usage (A23)

## 3347be93-12d5-44fa-9a3c-e5ed45d80f83

No, the 6,321 keys cannot be labeled as planted and felled trees because the sources indicate that inventory-only keys are simply absent from today's register string list due to removal, renumbering, or recoding, and the sources record no felling event.

### Evidence
- SRC_2af3e1e5670c | properties.baumnummer starting 'BK_' (prefix removed) | 77,229 distinct BK_ keys

## 34e9567c-d99a-4cda-9b6e-e248ff1ac401

The supplied period with the largest reported average FBE claims figure is 15/16, which has a value of 125,304.

### Evidence
- SRC_023c01f251ef | sheet Sheet1, cell B9 | 15/16 = 125,304.00

## 350ff8f9-fcf5-442f-aed9-6e1bc555ec80

No, the supplier's promise is not a fair reading because the report states the MABE is less than 1% "in almost all cases" for modern crystalline silicon modules, not as a per-roof guarantee, and the updated coefficients had not yet been rolled into the online model; the report is also under review and the study focuses on thin film technologies which require more data for reliable modeling.

### Evidence
- SRC_bcf6d961527d | PDF page 18 (printed p. 16), section 4.2 PV performance modelling, sentence 'The results show that the PVGIS power ...' | ...ean Absolute Bias Error (MABE) of less than 1% in almost all cases…

## 3534cde7-793b-4c07-acdb-959b4c42ee0f

Adding an upper HVAC bound of 4 would exclude 11,081 currently shortlisted rows, leaving 9,261 rows. This is not a harmless formatting change; it removes 11,081 rows and the current lowest-EUI row (line 6944).

### Evidence
- SRC_e962e3fc4df4 | shortlist rows, column HVAC_Efficiency | 11,081 shortlisted rows > 4

## 35422437-71cd-43c8-a266-e8395c04828e

No, the hourly coverage for 30 October 2012 is not fully recorded because the hour.csv file contains 11 rows with absent hour labels (0-12), meaning the first recorded hour label is 13 and the last is 23, while the daily count of 1,096 rentals does not account for the missing hours.

### Evidence
- SRC_9653e8986c3b | dteday=2012-10-30, instant 15885-15895, hr column | 11 rows; absent hr 0-12

## 35914c48-64ca-42e0-bf62-33ba1f71c6eb

No, objectid 1 is not a valid match because the register baumnummer is nn-1851 while the crown drawing baumnummer is SE-5521; instead, the key to inspect is baumnummer, as 200 of 200 crown-drawing baumnummer values occur in the register.

### Evidence
- SRC_6d18ee871a91 | properties.objectid=1 | objectid 1 is baumnummer nn-1851

## 35bf771d-aa1c-4454-8370-ca4f34dd067e

No, operator A alone is not the complete set of routes in the supplied Seremban package. Operator B contributes 11 additional route IDs (N10A, N10B, N11, N30A, N30B, N31, N32, N34, N53, N70, N71), resulting in a combined total of 22 distinct route IDs.

### Evidence
- SRC_e4d02c4824ef | routes.txt, route_id column | 11 routes: N10A, N10B, N11, N30A, N30B, N31, N32, N34, N53, N70, N71

## 36603af3-1907-40d1-8824-3a2326f19b1a

The national mean travel time in the pragmatic scenario is 183.0 minutes shorter than in walking only, representing a 67.68% reduction.

### Evidence
- SRC_4a8d9f329087 | page 12, section 'Results' | national mean travel time S7 = 87.4 min

## 371cf691-d5eb-4a90-b8fa-07efe34c4f3a

Among the 1,169 casualties linked to Metropolitan Police bus/coach vehicle records, 829 were passengers, which represents 70.92% of that group.

### Evidence
- SRC_65a39d9d2386 | casualty_class, joined on collision_index (+ vehicle_reference for linked) | pedestrians: 308 in bus collisions, 286 linked to bus vehicles

## 377d1f5b-8dfb-4628-b237-c2182daa6d8e

Yes, GRDF changed the reference climate around 2024, with the change taking effect on January 1, 2024. The new reference is based on the period 1991-2020, replacing the previous 1986-2015 period. This change must be mentioned in a before-and-after comparison because corrected consumption figures prior to January 2024 were calculated against the old reference climate, while figures from January 2024 onward are calculated against the new one, meaning part of the observed change could be due to the reference shift rather than actual consumption changes.

### Evidence
- SRC_caab194617f5 | page 3, Définitions, 'Remarque' paragraph | reference climate changed 01/2024: 1986-2015 -> 1991-2020

## 380d7c9a-6313-4924-9a31-3accae777a09

The marker longitude is 3.106101287774778 and the latitude is 50.628715222462205; for the building outline, you should use the shape field, which is a MultiPolygon.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=S9A8TZSDNXME].point.coordinates | point [3.106101287774778, 50.628715222462205] (lon, lat WGS84)

## 380ee610-ae9b-49f3-85ad-a47ccfc21860

No, the report does not prove that 7.4 million different people used the service in 2024 because the footnote defines "unique visitors" as all views from the same IP address per day, which includes spiders and bots, not distinct human users.

### Evidence
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'In 2024, PVGIS has had 819 million ...' | 7.4 million unique visitors in 2024

## 38845aa6-21e5-40ac-848b-7713c8fe646f

The publisher metadata attaches the "Datenlizenz Deutschland - Zero - Version 2.0" licence, accessible via https://www.govdata.de/dl-de/zero-2-0.

### Evidence
- SRC_154de5e9512c | gmd:resourceConstraints/gmd:MD_LegalConstraints/gmd:otherConstraints (useConstraints) | Datenlizenz Deutschland - Zero - Version 2.0

## 39bbd4e0-719c-4cfe-abf0-b5cc4d6d3136

No, the briefing cannot say that almost 69% of Burgos bus stops were fully accessible because the study found that none of the 431 bus stops met all seven critical requirements, even though 68.91% met only the critical access requirement.

### Evidence
- SRC_4007ccef1d66 | page 9, section 'Critical requirements' | 68.91% of the bus stops meet all critical requirements for access to…

## 39ebdbbd-e33d-408e-ae18-aa72548e47e5

The figures differ by 0.3 percentage points, and the 45.7% figure is not necessarily a contradiction because it is likely the rounded version of the 46% figure.

### Evidence
- SRC_78771532494d | excerpt p.9 (original p.10, printed p.7) | eight counties = 46 percent of fatalities

## 3bca02ef-98cd-49e4-bc6a-96234942dc84

The collision changed from a 1998 accident in Penwith (local_authority_district: 594) to an event in the Isles of Scilly (local_authority_district: 599) with a new location_easting_osgr of 90800. The effective date of this change was 28/09/2022. This is a 1998 collision whose published record was corrected on 28/09/2022 and must not be treated as a new 2022 collision.

### Evidence
- SRC_19af4c6b9290 | accident_index=199850A310813 (3 rows: variable, previously_published_value, replacement_value, effective_date_of_change) | 3 changes, effective 28/09/2022

## 3bd94b72-0c92-4770-b2c9-0854e6c1a928

The total hypothetical support budget is 280.30 credits.

### Evidence
- SRC_7824dbf4af25 | dteday 2012-10-29, 2012-10-30, columns casual, registered, cnt | 2012-10-29: cas 2, reg 20; 2012-10-30: cas 87, reg 1009

## 3c58d4ae-a490-459d-8e0e-928d990ef5f1

No, the North quay and Eastern blocks pair does not fit the audit budget; it is over by 997.01 units. The best alternative is the North quay and Inspection corridor pair, which costs 17,538.88 units and covers 20,871.13 m². This combination is 5,461.12 units under the 23,000 unit budget.

### Evidence
- SRC_f717c60ec3d8 | feature_id=95c4250e-0f5e-451e-ae3b-43e00d23d466, hypothetical_audit_cost_units | North quay study cost 11,504.55

## 3ce08d55-47de-48fe-824f-1262dc817b52

No, the figure cannot be published as 100.91 tonnes of annual emissions because the source file labels the column only as "kgCO2 indicator" without specifying the unit (kilograms or tonnes) or the denominator (per square meter or total area). While the data shows a total floor area of 40,862 m², the sources explicitly state that multiplying the value by floor area assumes an undocumented "kgCO2 per m² per year" basis, and analysis guidelines warn against inferring missing units or geometries from file titles alone. The correct value is 100.91 kg of annual emissions, not tonnes.

### Evidence
- SRC_cbb06cd08102 | Building=Civic Offices (line 2), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Civic Offices 2025: E1, 40,862 m², heat 83.13, elec 201.44

## 3d73a427-58f6-42ec-acb0-19b0b1f455fe

No, the national figures are not complementary groups. The within-1-hour group (41.6 million) and the beyond-2-hour group (3.2 million) do not cover the entire population because the 1–2 hour band is excluded, leaving 5.9% of the population unaccounted for. The paper's own outside-1-hour figure indicates that over 6 million people living beyond the 1-hour travel time are served only by 7% of educational institutions, 15% of health care facilities, and 1% of financial institutions.

### Evidence
- SRC_4a8d9f329087 | page 12, section 'Results' | 41.6 M (87.4%) within 1 h, pragmatic

## 3e02362a-1e94-48ae-84a4-c308c3f7a6c2

The external ID is BATIMENT0000000289807053 from the BD Topo source version bdtopo_2023_09.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].ext_ids[id=BATIMENT0000000289807053] | bdtopo BATIMENT0000000289807053, bdtopo_2023_09

## 3f57d36f-903d-4830-905e-d2e8a38bfb7d

Occupancy_Level is a number of people, not people per square metre. The workbook defines this as a headcount of 6 distinct values (1, 2, 3, 4, 5, 6) and explicitly states the unit is 'Person'. You should not multiply this headcount by area; instead, divide by area only if a density is needed. The source notes confirm that counts are exact and rounding applies only to final results.

### Evidence
- SRC_e962e3fc4df4 | column Occupancy_Level (O), all data rows | 6 distinct values: 1, 2, 3, 4, 5, 6

## 3f802599-d758-4899-8a21-c2b185a11a3c

No, do not label it inaccessible; the parent station (vic:rail:BBN) has a wheelchair_boarding value of 1, and the child record (vic:rail:BBN_LI1) inherits this value because its location_type is blank.

### Evidence
- SRC_9d999a4195e2 | stop_id=vic:rail:BBN, wheelchair_boarding | parent station wheelchair_boarding=1

## 3f951fa1-cc97-46b1-8f3f-21b4eaeaec31

The owner label recorded for these returned trees is 'Land Berlin', with a total count of 1233 records across both the park and street layers.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, eigentuemer | eigentuemer: Land Berlin 838

## 3f9efa94-f7dc-4535-a916-a471b9e420dd

No, you cannot sum the 768 Y1 values to label the result as the city's annual heating consumption because the 768 rows represent 12 simulated building shapes rather than distinct real buildings, and the Y1 values lack a defined unit or annual period, making the sum physically meaningless.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns A:J | 768 Y1 values

## 3fb0bfdb-6b77-47a2-a447-648f0f81a17e

We have 2980 Building records, of which 2919 have distinct original CityGML IDs (61 carry source_gml_id).

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label Building, properties_json source_gml_id else id | 2919 distinct normalised CityGML IDs

## 41f0526b-765c-4914-8059-b8c09d1561f6

Spandauer Straße has the most street-tree records with 55, but this is not a whole-street Berlin inventory total because the query window excludes trees of the same street outside the specified coordinates.

### Evidence
- SRC_3b4b65dd8e3d | all 395 wfs:member features, strname | Spandauer Straße: 55 records

## 41fbafa1-cff8-4e85-bb09-d7b747d76e45

The eight labelled counties are Kakamega, Kericho, Nakuru, Kisumu, Kiambu, Machakos, Nairobi, and Makueni. The colour scale measures fatal crashes per kilometre of road per year, with red indicating the highest risk (more than 5 crashes per km annually). The red end of the legend signifies the most dangerous road segments.

### Evidence
- SRC_78771532494d | excerpt p.12 (original p.13, printed p.10), Figure 2 map labels (OCR) | 8 labels: Kakamega, Kericho, Nakuru, Kisumu, Kiambu, Machakos, Nairob…

## 4278567c-fe61-4757-a2f1-b3c29654fb35

There are 100 building records, and no RNB IDs repeat. One building (AFNXDGS3A76N) is a point shape that cannot be measured, and another (RPJ52H7SWNR2) is also a point shape that cannot be measured.

### Evidence
- SRC_19befa46a111 | feature id=RPJ52H7SWNR2, geometry | RPJ52H7SWNR2 shape is a Point

## 4283d79d-c385-4c7d-8837-e5e72a14db36

No, the timestamps are not an hour apart; the actual separation is 0.046 seconds.

### Evidence
- SRC_05a9394d05c7 | wfs:FeatureCollection @timeStamp | 2026-11-04T13:02:07.609+01:00

## 42b16149-2be3-4d9f-99aa-bd3d340c10b4

Read the value '11,00' as text and replace the comma with a dot to get 11.00, as the file uses a French decimal separator and the value falls within the valid range of 0 to 146.

### Evidence
- SRC_18ad7d6486a3 | column DHP, first data row (row 2 of the file) | DHP = '11,00'

## 42ba3d19-558b-47b3-a615-4b305f8b8a34

The streets should be described as unpaved (earth) and the sidewalks as wooden boards.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes

## 43979b89-70e6-433d-bca3-201f6a7144c9

MT_162 reached its highest reported load of 622.48 kW on 2012-01-16 09:30:00, with a power of 622.48 kW and a file time label of 2012-01-16 09:30:00.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10…

## 43f6db7e-701c-4a06-9b90-34becebb1cdd

There are 18 German genus labels that are null, while 0 Latin genus fields are null.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, gattung_deutsch and gattung null | 8 German nulls, 0 Latin

## 4400acff-f3e4-4a81-a863-b2043ede2c2d

No, the comparison does not prove which city is greener because the 2021 Cape Town data uses a different classification algorithm than the 2020 data, and the eThekwini map covers only about 80% of the municipality's total area. The 2021 Cape Town data shows 320.0 km² of tree cover, while the 2021 eThekwini map shows 949.8 km² of tree cover. However, the 2021 eThekwini map only covers 79.98% of the municipality's total area, so its tree cover figure represents only about 80% of the city's actual tree cover. Therefore, the 2021 eThekwini tree cover area is not comparable to the 2021 Cape Town tree cover area.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary

## 4440035f-dba6-4aa4-a40a-64da859133b5

No, the simple average of the park and street Tilia percentages is not the correct overall share. The correct pooled percentage is 35.52%, calculated by weighting the park layer (31.50% of 838 records) and the street layer (44.05% of 395 records) by their respective record counts.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, gattung | park-layer gattung counts

## 444c12be-3af3-4af7-8323-0e6269ce91ff

The street with the most Poor-and-tall screening records is BUSHY PARK with 33 qualifying records. No, the street with the largest overall inventory does not win this ranking, as GRIFFITH AVENUE has 1005 total records but only 25 Poor-and-tall records.

### Evidence
- SRC_a9426f7d7b10 | Street normalised = GRIFFITH AVENUE, all records | 1005 records, largest overall inventory

## 44e888ea-b127-45f0-809c-af4a7f9ef4e1

No, the percentage changes did not move in the same direction; requests decreased by 18.10% while unique visitors increased by 23.33%.

### Evidence
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'In 2024, PVGIS has had 819 million ...' | 819 million hits, 7.4 million unique visitors

## 4561842e-c691-4087-ac83-b548f8da3c28

There are 77,229 inventory IDs from the BK_ namespace and 72,900 from the TLM3D_ namespace; they are not interchangeable labels for the same input source.

### Evidence
- SRC_2af3e1e5670c | properties.baumnummer prefix (BK_ / TLM3D_) | BK_ 77,229, TLM3D_ 72,900

## 458438b2-6ab8-4519-aee1-fe4db5ecdb88

For Montréal-Nord, there are 11,158 data rows and 11,009 distinct Arrond/Invent/No_empl combinations. Yes, row counts silently overcount those recorded keys because 129 keys occur more than once, covering 278 rows, with 5 exact duplicate rows.

### Evidence
- SRC_ed743ed98277 | columns Invent, Arrond, No_empl, all 11,158 data rows | 11,158 rows, 11,009 distinct Invent/Arrond/No_empl

## 459ba5de-4725-4d39-81fc-162853319778

No, the OsmRoad inventory cannot be broken down into OSM nodes, ways, and relations because the provided source is a historical SQLite projection of the Helsinki graph, not a complete current city census, and the supplied file is a projection of the Helsinki graph, not the complete upstream Neo4j dump or a current city census.

### Evidence
- SRC_fe6123dfaea6 | paragraph 6 | Challenge adaptation: the supplied SQLite file is a projection of the…

## 45ef6630-1e6f-44e5-ac09-e047fff788e0

Applying the 2024 gas group means to 80 detached homes and 120 purpose-built flats results in a baseline consumption of 2,014.62 MWh. A 12% reduction in use would save 241.75 MWh, which at £0.07 per kWh equals a saving of £16,922.78.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells O27, V27 | 2024 gas means: Detached 15,295.8, Purpose built flat 6,591.3

## 470ed480-8c9e-4639-94dc-bcf5892ee7f8

Wajir qualifies because its scenario-7 one-hour access share is 24.21%, which is below the 30% threshold even at the upper bound of 27.23%.

### Evidence
- SRC_4a8d9f329087 | page 14, Table 3, Scenario 7 column, rows Garissa, Wajir, Mandera | Garissa 35.35 [30.32–37.52]; Wajir 24.21 [21.47–27.23]; Mandera 40.72…

## 475a06f0-ccc0-47be-9ef4-7febad339fdb

On working days, the highest mean count is 525.29 at hour label 17, while on other days the highest mean count is 372.73 at hour label 13.

### Evidence
- SRC_9653e8986c3b | workingday=0 and hr=13, cnt column | mean cnt 372.73 over 231 rows

## 47cc824c-55f1-4fae-b4a0-214a1035315b

The average footprint among buildings with a polygon is 174.34 m², and the total measurable footprint is 17,085.10 m².

### Evidence
- SRC_19befa46a111 | geometry of all Polygon/MultiPolygon features | 98 polygon footprints, total 17,085.10 m²

## 48fc0042-3f5d-4c6b-9990-6f74fc9ad0b2

83.09% of the CityGML Building records have at least one OSM enrichment link. There are 2476 of 2980 total Building records with such links, while 504 records have none.

### Evidence
- SRC_022c9f4ad7d0 | table edges, relationship_type=ENRICHED_BY | 3011 edges, 2476 distinct start Buildings, 2484 distinct end OSM nodes

## 4955ecfb-703f-4b66-bc8c-d620413d0c46

405 stops received the full checklist, while 26 stops lacked any form of identification. The 26 stops without identification were excluded from the analysis because they did not meet the accessibility requirements.

### Evidence
- SRC_4007ccef1d66 | page 9, section 'Results' | Of these, 26 lacked any form of identification, such as shelters, sig…

## 4997f6a7-22f1-4bc1-9977-1587701bafb0

There are 2,320 blank DHP values and 150 DHP values that are zero or negative.

### Evidence
- SRC_ed743ed98277 | column DHP, all 11,158 data rows | DHP: 2,320 blank, 150 zero, 0 negative

## 4a234914-4be4-4e6b-b32d-800b117c82e1

No, the API row represents 17.01% of the 194 total emails in the 2024 report, but this cannot be taken as the share of all service users who needed API help because the report only covers a fraction of the emails sorted by subject and the total includes requests not yet allocated to a subject, meaning the denominator does not accurately reflect the total number of users needing assistance.

### Evidence
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), Table 1, row API and row Total, column 2024 | API = 33, Total = 194 emails in 2024

## 4aae90b2-3a8c-46ef-aea4-fdb4f98f2e16

No, the register does not cover every tree in Zürich, including all private gardens and woodland. It only covers city-maintained trees in street space, supplemented by fruit-tree inventory and selected public green spaces, and excludes private gardens and forest entirely. The register contains 81,142 records, while the city-wide inventory covers the city area excluding forest.

### Evidence
- SRC_6d18ee871a91 | properties.status (value counts) | Grünanlage 47954, Strassenbaum 23257, Obst 7608, Kanton 2312

## 4b3ce667-6def-49fa-af78-1792f43e0ad4

The GISID 00008100_00150580 is outside the box, crossing the north edge by 0.38 meters.

### Evidence
- SRC_3b4b65dd8e3d | wfs:member gml:id=strassenbaeume.00008100_00150580, gml:pos | 00008100_00150580: E 391270.01759996, N 5820500.38479967

## 4b82882b-0564-45c9-9053-d72d7a0fd24c

The sum of the unfiltered flat-label selection is 114.50 m², which includes the KORIDOR (105 m²) and excludes the 1-2, 1-3, and 1-1 spaces because they have the name prefix '1-'.

### Evidence
- SRC_9d189c949620 | AR_Ruum.722_Eluruumi_number = '1' | 4 spaces: 1-2, 1-3, 1-1, 105

## 4bae11fa-4bef-4534-a5a5-710394f85ef1

When X7 changes from 0.10 to 0.40, Y1 increases from 10.36 to 14.52, representing a 40.15% increase relative to the initial value.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, row 74, columns A:J | X1 = 0.74, X6 = 2, X8 = 1, X7=0.1: 1 rows

## 4bbadf49-1d40-4132-b402-b7fabe7e0a80

No, you should not move them to Saturday. The Metropolitan Police recorded 172 collisions dated Sunday between 00:00 inclusive and 02:00 exclusive, and the analysis convention explicitly states that Sunday-midnight questions must use the calendar date, not a renamed Saturday-evening shift.

### Evidence
- SRC_e2c1af58e0f2 | date, time, day_of_week=1, police_force filter | 172 Sunday 00:00-02:00 collisions

## 4c061b01-0e8a-4db6-a47e-5a9b650af020

No, the authors did not say that the mere absence of a shelter breaks the legislative requirement; they stated that the presence of a bus shelter is not a legislative requirement, but specific requirements (such as side/centre, step access, width, height, and headroom) must still be met. The authors treated shelter presence as a factor for comfort and weather protection rather than a strict legal mandate, while still enforcing detailed physical specifications for any shelter that does exist.

### Evidence
- SRC_4007ccef1d66 | page 11, section 'Critical requirements' | The presence of a bus shelter (CS2) at each stop is not a legislative…

## 4c7b0f6d-6d9e-4cb5-8efd-804d0d50128e

Yes, the historical 2021 Tree cover area can be used in a planning briefing, but it is not a current tree survey or canopy measurement; it represents 4,492,815 cells (13.08% of the valid mapped area) within the 2020 City of Cape Town boundary, sourced from the WorldCover 2021 v2.0.0 map.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²

## 4d72e11f-a726-4ad0-9216-df66b1215c51

32.47% of the 77 minibuses had telematics, while 52 minibuses had feedback collection without those devices. Collecting passenger comments is necessary because sensor data alone does not explain driver behavior or passenger preferences, such as safety concerns or amenities.

### Evidence
- SRC_78771532494d | excerpt p.26 (original p.27, printed p.24) | 77 minibuses with feedback; telematics on 25

## 4d96b5e9-bd18-4732-b3f0-3df0f60a1324

No, the supplied catalogue does not tell us which code means north. The X6 codes occurring in the data are 2, 3, 4, and 5, but the metadata defines X6 only as an integer with no units or legend mapping the codes to compass directions.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns F | X6 codes 2, 3, 4, 5

## 4dbd5921-8a62-4012-ba55-4cf64d8acba2

No, MT_003 and MT_162 do not agree with the blanket statement that all points are zero during the spring missing hour at label 2012-03-25 01:15:00, as MT_003 reports 1.74 kW while MT_162 reports 0.00 kW.

### Evidence
- SRC_c895480d4a54 | columns MT_003, MT_057, MT_125, MT_162, MT_200, MT_279, MT_347, MT_370, timestamp 2012-03-25 01:15:00 (line 43110) | values of all eight clients at this label

## 4dfaccaa-548c-48cd-8d45-a100c159515b

No, a value of 50 does not represent a 50% chance of there being a building; it indicates the cell is classified as 'Built-up' according to the raster legend, which includes buildings, roads, and other constructed surfaces but does not provide a probability or object count [E1, E2].

### Evidence
- SRC_64eab3416b2b | TIFF tag legend | 50 = Built-up

## 4e41abc3-3226-41de-b439-fac8b9f02480

There are 341 DLR records listed for Weston Park, with a mean Act_height of 7.54.

### Evidence
- SRC_3670aa7c7878 | Site_name = "Weston Park", Act_height | 341 records; raw mean Act_height 7.54

## 4e70ec57-1f46-4342-a8b6-aca5e515927c

The feed is published by Transport Victoria, and the stop times should be in the Australia/Melbourne time zone.

### Evidence
- SRC_179f38e05b94 | agency_id=1, agency_name and agency_timezone | agency_name=Transport Victoria; agency_timezone=Australia/Melbourne

## 4e8a831e-db7e-4c5f-ba2a-38c43fff3c52

No, the two-date decline cannot be cited as proof of an energy-efficiency retrofit because the file lacks intervention, occupancy, weather, or tariff fields, and the single-day comparison is insufficient to establish a causal link.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2013-06-18 00:00:00 to 2013-06-18 23:45:00 (lines 86305-86400) | MT_162 2013-06-18: 96 rows, sum 27,251.33 kW-values, energy 6,812.83…

## 4e909e0b-34a7-4046-bc25-8e55cf2f88f7

The diameter is 31.83 cm.

### Evidence
- SRC_bcdbe3f3adae | xsd:element name=stammumfg, xsd:documentation | stammumfg = Stamm Umfang in cm

## 4f8a6762-e487-4eff-a17e-1439774d3641

No, there are 812,636 data rows in the supplied v3 CSV, which is fewer than one million; therefore, the description "more than a million records" is incorrect, and these rows should be described as simulation records or configurations, not as real homes surveyed.

### Evidence
- SRC_e962e3fc4df4 | header line 1 to last line 812,637 | 812,637 lines = header + 812,636 data rows

## 4f9660d7-f3d2-4c7b-8f29-dcacafd1ca95

There are 5 Miners Cabins lettered beside the fire-engine house in block L, and the yellow fill and "1 X" markings indicate that the buildings are frames, not that they are closed.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, brown=ADOBE

## 4fa4902f-c43a-4276-bbbb-ffa11b703f8d

The average daily count on working days is 4,584.82, while the average daily count on other days is 4,330.17.

### Evidence
- SRC_7824dbf4af25 | workingday=0, cnt column | 231 dates, sum 1,000,269

## 500b8f3b-c95a-498f-ac8a-94fde998e5f8

No, the stored centre is not a normal geographic pin; it is a Cartesian coordinate in metres (x = 25,498,468.916, y = 6,675,083.217) in EPSG:3879, which requires conversion to WGS84 (longitude = 24.972404, latitude = 60.188577) to be used as a geographic location.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: center_x, center_y, location | stored centre E 25498468.916, N 6675083.217 (EPSG:3879); location sri…

## 505ad393-7830-46d5-ac76-5d9eb921eafd

The formula yields a hypothetical peak-power estimate of 1,690.92 MW (1,690,921.58 kW) for the 2018/2019 period.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells B42 and I42 | 2018/2019: max kVA 1,708,346.72, power factor 0.9898

## 509b3d77-2779-4b59-acf8-6651158deb64

The join contains 3,011 links, 2,476 CityGML Building records, and 2,484 OSM objects.

### Evidence
- SRC_022c9f4ad7d0 | table edges, relationship_type=ENRICHED_BY | 3011 edges, 2476 distinct start Buildings, 2484 distinct end OSM nodes

## 50c85974-22e1-408e-8d20-0000b21a8a1f

No, the dictionary does not support the label 'kW' because the source data defines Photovoltaic_Power as 'kWh/year' (an energy quantity), whereas 'kW' is a unit of power (rate). The correct label is 'kWh/year' as shown in the ReadMe file. The CSV values range from 0.0 to 1233.25.

### Evidence
- SRC_e962e3fc4df4 | column Photovoltaic_Power (AA), all data rows | 65 distinct values: np.float64(0.0) to 1233.25

## 50e252e0-68ac-4ac1-a4c6-7b3863e53fde

The old Readme metadata reports a temperature of 9.84°C, while the current publisher metadata reports 3.28°C, resulting in a disagreement of 6.56°C.

### Evidence
- SRC_486d9b9703eb | section Dataset characteristics, field temp | temp: Normalized temperature in Celsius. The values are divided to 41…

## 524c7138-8db1-4a99-9267-a3c34deff6c4

There are 6 N57 departures from Nilai Sentral between 07:00 and 08:45 on Tuesday 3 November 2026, with specific times being 07:05, 07:25, 07:45, 08:05, 08:25, and 08:45.

### Evidence
- SRC_625739440a7f | stop_times.txt, trip_id R1705003_T8 to R1705003_T13, stop_id NS_NS departure_time | 6 departures 07:05-08:45

## 5266a198-becd-4f58-b04d-0b6ed0d281e5

No, the PDF and coverage CSV do not agree on the code for L'Île-Bizard / Sainte-Geneviève; the PDF lists code 24 while the coverage CSV lists code 22. The PDF also lists code 24 for Lachine, whereas the coverage CSV uses code 22 for this borough. To join files by borough number, one must verify the code against the data files rather than trusting either document alone.

### Evidence
- SRC_38ac8a9325e9 | page 1, Unité géographique list | L’Île-Bizard-Sainte-Geneviève (24)

## 52e3a554-e897-4d68-872f-0dd978231482

No, the 3D crown width cannot be used as a measured canopy width for a clearance decision because it is generated by scaling a standard tree model rather than being measured, and model/drawing results are not verified present-day physical measurements.

### Evidence
- SRC_9695810b87c3 | result.sszBemerkungen, sentence 'So stimmt das 3D-Objekt in der ...' | The 3D object matches the height attribute and has a fitting width, w…

## 52e3ea7a-fc8e-4731-94a8-b68248fc6257

There are 247 vehicle records flagged as e-scooters across 246 collisions, and 190 casualty records flagged as e-scooter users across 184 collisions. The vehicle-record total is 247, while the casualty-record total is 190, meaning the vehicle count exceeds the casualty count by 57 records.

### Evidence
- SRC_65a39d9d2386 | escooter_flag=1, collision police_force filter | 190 flagged casualties, 184 collisions

## 5368dab4-9404-4eca-84bc-0d772128861a

No, the 2010 total cannot be converted straight to tonnes of CO2 because the CSV lacks the necessary unit of value, energy carrier (gas or electricity), meter/block coverage, and an emission factor for that carrier and year.

### Evidence
- SRC_1ca120860499 | column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469

## 536d820d-99e2-4282-9878-c362e849295d

A circular crown with a diameter between 6 and 9 meters yields an area range of 28.27 to 63.62 m² per tree, and 4,456 records carry this band; however, adding these assumed circles would not provide measured canopy cover because the export lacks crown polygons or coordinates, and overlapping crowns would double count.

### Evidence
- SRC_a9426f7d7b10 | Spread = "6-9m (Diameter)" | 4456 records

## 538aff5b-c39d-4c0a-923b-04ef1a564ba3

Yes, 4 entries have a planting year of 2000 or later (WD-10646, WD-10654, WD-11616, WD-11614), representing 33.33% of the 12 selected entries.

### Evidence
- SRC_6d18ee871a91 | all features within 75 m of WD-10651 (EPSG:2056) | 12 records within 75 m incl. anchor

## 53949fcf-9dc3-4002-95f9-db954b866796

No, the 95th percentile of code-2 point Z (9.86 m) is not a measure of height above ground; it is an elevation relative to the vertical datum, whereas the admissible raster height difference (11.56 m) is a measure of surface-above-terrain height.

### Evidence
- SRC_f0fbee606ae6 | point records, fields Z and classification=2, inside Eastern blocks study | 1,648,477 code-2 records; p95 Z 9.859 m

## 53989afc-5210-405f-98ae-3e289be5c5d2

The spread between the largest and smallest Y1 values is 0.27.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 530, 531, 533, columns A:J | Y1 min 32.26, max 32.53 in subset

## 539eea94-8859-47f1-9050-8ac8958e1bd1

Harbour-crossing study selects 712,739 code-9 point records, which is 430,671 more than the 282,068 records selected by the Northern pocket study.

### Evidence
- SRC_157f7bbe36d1 | feature id=e40bb16a-6a8a-45f2-8c7e-9d232ba64f68 (properties.name=Harbour-crossing study) | Harbour-crossing study polygon geometry, EPSG:27700

## 54bf8891-5067-4f8a-931c-b2e0af56d50e

No, the larger count of 35,136 rows with a 2012 timestamp is not evidence of duplicate readings because the file contains 0 duplicate timestamps, and the 366-day count exceeds the 365-day year count by 136 rows, which are valid rows for the leap year rather than duplicates.

### Evidence
- SRC_c895480d4a54 | column timestamp, rows starting 2012- | 35136 rows with a 2012 timestamp

## 54cc3f4c-8d6f-43db-ba47-dc649495464b

There are 12 critical and 11 non-critical requirements, split as 5 critical access to stop, 7 critical stop itself, 2 non-critical access to stop, and 9 non-critical stop itself.

### Evidence
- SRC_4007ccef1d66 | page 7, section 'Data collection and methodology' | As a result, a total of 12 critical requirements and 11 non-critical…

## 5681338e-d065-411c-bd8d-819de2da3453

Yes, holding features X1 through X5 and X7 through X8 fixed creates 192 matched groups, and every group includes all four recorded X6 orientations (codes 2, 3, 4, and 5).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns A:J | 192 groups over X1, X2, X3, X4, X5, X7, X8

## 568f28d2-0503-4299-8c04-739e4cbaef2f

No, the authors did not mark the requirement as unmet because the shelters have five horizontal stripes; they marked it unmet because none of the installed shelters meet the specific standard of two horizontal stripes of 5–10 cm width, whereas the five stripes present are narrower than required.

### Evidence
- SRC_4007ccef1d66 | page 8, Table 3, requirement CS.5 | CS.5 (critical, stop itself): Appropriate and clear identification of…

## 585a7a0d-238a-44eb-bd98-155733aa2f78

The record is GISID 00008100_00229f65, and zero crown diameter and height alone do not establish that the tree was removed.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_00229f65, kronedurch and baumhoehe | 00008100_00229f65: kronedurch=0, baumhoehe=0

## 59c283d8-8fbe-47f9-bba2-02dcdbb7ab1d

No, the supplied paper does not support treating the value as a reliable construction specification because the printed nominal value of 0.45 cm is smaller than its own ±2 cm tolerance, making it not a usable specification as stated in the document.

### Evidence
- SRC_4007ccef1d66 | page 8, Table 3, requirement NCS.7 | NCS.7 (non-critical, stop itself): 0.45 cm seat height clearance from…

## 5a6fdc12-8fa7-4a11-bd5d-f69cbeadfbb0

The gas series covers mid-May to mid-May, and the electricity series covers February to January.

### Evidence
- SRC_7b50b79b250d | sheet Cover sheet, cell A4 | The gas years from 2018 onwards are mid-May to mid-May. For example,…

## 5a7896d5-f097-438b-b9ee-7f8fb2775283

No, downloading a frozen file today does not make the inventory's positions and heights observations from 2026; the positions reflect the 2021 Baumkataster and the heights reflect the 2018 LiDAR data.

### Evidence
- SRC_2af3e1e5670c | properties.datenstand | datenstand 2021-07-06 08:50 to 2022-12-15 15:57

## 5affc88c-d748-4a5e-a23c-e02dbaf11868

No, the supplied graph does not provide a route without stairs from La Trobe St (vic:rail:FGS_EN2) to platform 1 (10920) under the step-free model. The only recorded route from this entrance is via a path containing stairs (vic:rail:FGS_EN2 -> vic:rail:FGS_DP2 -> vic:rail:FGS_DP3 -> vic:rail:FGS_CN1 -> 10920), which takes a minimum of 102 seconds. While the stop has wheelchair boarding capability, the graph explicitly states no route exists under the step-free model, and the model results are not physical-accessibility guarantees.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN2_vic:rail:FGS_DP2_stairs_1, vic:rail:FGS_DP2_vic:rail:FGS_DP3_stairs_1, vic:rail:FGS_DP3_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN2 -> 10920 legs total 102 s

## 5b0c8179-f6af-4637-8085-4a13eb1d98aa

There are 32 rows with blank Location that still have a nonblank Site_name, and 10143 rows with blank Location where both fields are missing.

### Evidence
- SRC_3670aa7c7878 | Location blank AND Site_name trimmed nonblank | 32 records

## 5bb6e3a7-2393-4da6-bcb0-0f28e9015506

The published cumulative net total increased by 70,308 trees between 2023 and 2025, which exactly matches the sum of the two intervening annual entries (25,782 for 2024 and 44,526 for 2025).

### Evidence
- SRC_6eef62cb8980 | annee=2024, solde_net_annuel | 2024 annual net = 25782

## 5c2a53c3-11cf-47c5-ac1d-c345cc0d7f1f

No, the remainder is not a verified living-tree census because it still includes 53 "Suitable location" and 51 "Mixed Broadleaves" records, which are a partial historic inventory without condition verification. The count of excluded records is 166 (118 Stump, 40 Vacant tree pit, and 8 Unknown - Dead), leaving 16,069 records. This dataset is a partial historic inventory, not a verified current census.

### Evidence
- SRC_3670aa7c7878 | Common_nam in (Stump, Vacant tree pit, Unknown - Dead) | Stump 118; Vacant tree pit 40; Unknown - Dead 8

## 5c65005b-1ba0-46f1-b7ac-31b241392bba

No, the supplied Kenya study cannot be used to determine which side of a street has a safe step-free route to the nearest town because the model lacks pavement, kerb, street-side, or step-free (disability) data, and it only considers physical access rather than affordability or social access. Additionally, the study only considered physical access even though good physical access does not guarantee affordability or economic and social access to urban services.

### Evidence
- SRC_4a8d9f329087 | page 18, section 'Limitations' | physical access only; not affordability

## 5d428a4f-e736-430a-8969-024ecdfd7ce9

98.00% of the supplied buildings can be included in a polygon-footprint total, leaving 2.00% out.

### Evidence
- SRC_19befa46a111 | geometry.type of every feature | 98 polygon shapes, 2 Point shapes

## 5d8c502c-b3a1-44f8-b688-79c0a144fa72

The orientation that minimises the score is X6 = 4, with a score of 32.66.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 530, 532, columns A:J | S min 32.66, max 32.815 in subset

## 5d9abeb5-baba-4125-8e96-42074f3559f2

No, this cannot be described as an inventory of every tree in Montréal because the dataset only covers municipal public-domain trees and excludes private gardens, as well as some boroughs where street trees are missing.

### Evidence
- SRC_1da2ffe130b7 | result.notes | Données sur les arbres appartenant à la municipalité, désignés du « d…

## 5f4214ba-e320-470b-80e9-f53564d45ba3

There were 727 casualties under 16 in West Midlands in 2025, with 125 having missing ages and 10 recorded as age zero.

### Evidence
- SRC_65a39d9d2386 | age_of_casualty, joined to collision police_force via collision_index | West Midlands (police_force 20): 727 aged 0-15, 125 age -1, 10 age 0

## 5f8d6e69-a665-4e70-a3cc-e39083992323

No, it does not matter whether passengers receive a private leaflet or a public announcement because the study found that the private leaflet alone had no effect, and behavior only changed after the station publicly announced the GPS tracking. The specific change was a 25% drop in speeding alerts among the lowest performing companies.

### Evidence
- SRC_78771532494d | excerpt p.25 (original p.26, printed p.23) | 25 percent drop in speeding alerts among lowest performing companies

## 5fe569fc-5b53-4f0f-a1e3-0f608a945aea

79,574 records remain after excluding 1,568 records, which is a difference of 1,568 records. This does not substitute for a boundary overlay because the exclusion is based on a label attribute rather than a geometric point-in-polygon test against the municipal boundary. The register scope includes records outside the city, so the label 'ausserhalb Stadtgebiet' does not represent a spatial boundary.

### Evidence
- SRC_6d18ee871a91 | properties.quartier='ausserhalb Stadtgebiet' | 1,568 records labelled ausserhalb Stadtgebiet

## 5fece190-b44d-415c-9c65-c9e5fdfa723d

20,342 simulation rows meet the shortlist.

### Evidence
- SRC_e962e3fc4df4 | filter Wall_Insulation_U-Value <= 0.35, HVAC_Efficiency >= 3.5, Weather_File == Historical, Building_Type == Terraced, Renewable_Energy_Usage == Yes | 20,342 rows meet the shortlist

## 605fad4c-9bcf-491d-90f4-204eea7804c1

The 10/11 claims figure is 64,385.72 to two decimals. It is not an invalid count of unique households because it is an average claims figure, not a count.

### Evidence
- SRC_023c01f251ef | sheet Sheet1, cell B4 | 10/11 stored 64385.722222222226, format #,##0

## 629669a8-0e9e-4f32-a081-3751a4c9eae7

Our hour.csv file contains 17,379 records, which is 10 fewer than the 17,389 listed in the publisher's catalogue.

### Evidence
- SRC_2b60cf6d4341 | data.num_instances | num_instances = 17389

## 62cce95b-4bf8-4c8d-bce4-4310a6faabd2

No, the 1600 kW cap does not cover the combined reported power at every label on 16 January 2012; the largest excess is 5.64 kW at label 2012-01-16 18:45:00.

### Evidence
- SRC_c895480d4a54 | columns MT_125, MT_162, MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | combined MT_125+MT_162+MT_200 on 2012-01-16: peak 1,605.64 kW at 18:45

## 62f14f1c-a218-4ad5-8fd2-356fc21de4e6

No, using the focus roof's top-down area instead would miss 16.1 m², which is 18.9% of the 85.1 m² 3D roof surface.

### Evidence
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid, RoofSurface faces 21-24, decoded with metadata.transform | 3D roof area 85.1 m²

## 63004a12-c16e-4a51-843a-b913e418c071

The order is Wajir (75.79%), Garissa (64.65%), and Mandera (59.28%).

### Evidence
- SRC_4a8d9f329087 | page 14, Table 3, Scenario 7 column, rows Garissa, Wajir, Mandera | Garissa 35.35 [30.32–37.52]; Wajir 24.21 [21.47–27.23]; Mandera 40.72…

## 634441d4-dbab-4d2a-8af7-fddc9ca9966d

Yes, cnt always equals casual plus registered.

### Evidence
- SRC_7824dbf4af25 | columns casual, registered, cnt, all rows | 0 of 731 rows where cnt != casual+registered

## 65723dc8-1570-43a3-9105-d0fe5fdb0400

No, they are not measuring the same thing because the 83.8% figure refers to the proportion of households whose green spaces have lost or are losing their greenness, whereas the 33.6% figure refers to the proportion of households whose green spaces are depleting. The 83.8% figure is based on a sample of 600 respondents, while the 33.6% figure is based on a sample of 1914 respondents. The 83.8% figure includes households that feel the green spaces are depleting, whereas the 33.6% figure includes households that feel the green spaces are depleting and are worried about the depletion. The 83.8% figure is higher than the 33.6% figure because the 83.8% figure includes households that feel the green spaces are depleting but are not worried about the depletion.

### Evidence
- SRC_f2859e17ab7b | page 11, Table 5, block 'Feeling of green spaces depleting in neighbourhood/community' | Feeling of green spaces depleting in neighbourhood/community (n = 191…

## 6590af32-fc29-4938-af66-f2357003950b

The footprint would be overstated by 37.49 m².

### Evidence
- SRC_19befa46a111 | feature id=2NFE43TWFY9K, geometry (MultiPolygon) | 2NFE43TWFY9K footprint in EPSG:2154 = 325.40 m²

## 65aae79b-da56-4e5b-a238-6044443bc8ce

No, one combined mean tree height cannot be calculated because the inputs are not comparable: DCC Height uses imputed text band midpoints while DLR Height uses undocumented integer codes, and the datasets cover different years and scopes.

### Evidence
- SRC_a9426f7d7b10 | Height (value counts) | text bands incl. open-ended top band; nulls

## 65c108a6-5076-4888-b8cb-e7a16890e87d

The destination row corresponds to a UTC date and time of 2026-11-07 16:49:00 UTC.

### Evidence
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3084, stop_sequence=27, arrival_time | stop 11214 arrives 27:49:00

## 6644b254-578e-45bc-958b-82afa3a42abb

The hypothetical peak capacity is 17.8 kWp.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2

## 6676a336-d798-47ae-bf5b-9df552cb4831

No, the absence of a Previous Rating value does not establish that the building is new or that it is its first certificate; Swan Leisure (ID 448) has an empty Previous Rating cell in the 2025 snapshot, but the source notes state that blank Previous Ratings do not indicate construction dates or first certification.

### Evidence
- SRC_cbb06cd08102 | Building=Swan Leisure (line 24), column Previous Rating (empty) | Swan Leisure: Previous Rating blank

## 6705ba92-037d-46a7-9974-448a3958be9e

There are 9,270,522 records with code 2, which represents 38.55% of the total 24,049,593 point records, and 5,169,935 records with code 9, representing 21.50% of the total.

### Evidence
- SRC_f0fbee606ae6 | point records, classification field (all records) | 24,049,593 records; codes [1, 2, 7, 9, 21]

## 675135cc-0a6d-49b4-8774-c33cdc0cc064

No, there are 0 rows where the Simple_Building_Energy_Rating disagrees with the first letter of Building_Energy_Rating, and agreement does not prove these are official certificates for real addresses because the dataset consists of physics-based simulations without building identifiers, addresses, or survey data.

### Evidence
- SRC_e962e3fc4df4 | columns Simple_Building_Energy_Rating (A) and Building_Energy_Rating (J), all data rows | 0 rows where the simple rating differs from the first letter

## 67693a5a-f893-4859-a3ce-fe3fae33cb5a

No, the file does not describe the building's current layout as an as-built record; it is a preliminary design phase (Eelprojekt) export. The file is dated 2021-12-01T15:35:54 and contains a project-phase label of 'Eelprojekt', which corresponds to the early design stage. The workbook tracks requirements by design phase columns ES, EP, PP, TP, TJ, and the IFC is a separate export. Neither the workbook nor the IFC is a current operational certificate.

### Evidence
- SRC_9d189c949620 | IfcProject #68 'Maleva tänav 18 korterelamu', attribute Phase | Phase = 'Eelprojekt'

## 69b883f7-9a9a-41ce-a1d3-b7ba86f6619f

The geometry for tree WD-13735 fails due to a ring self-intersection, and we should not drop it quietly; instead, we must report the invalid row and explicitly state the area of the valid polygons excluding this defect.

### Evidence
- SRC_abecc73b3d4f | feature baumkataster_kronendurchmesser.69 (baumnummer=WD-13735, objectid=69) | invalid polygon: Ring Self-intersection[2680698.55499141 1247600.9200…

## 69df102e-4242-4f81-b38a-0916e9bd8076

2,178,672 records are removed and 4,194,400 remain. Adding the withheld and noise counts does not work because the withheld flag is already included in the class 7 and class 18 counts, causing a double-count of 2,163,802 for those specific records.

### Evidence
- SRC_43a81f2c544c | point records, withheld flag and classification field | withheld 2,178,672; class 7 20,748; class 18 2,143,054

## 6a0c9fc4-2aab-4589-914a-8797c2a32c4f

No, the averages do not tell the same story. For 2023, the simple mean (165.42 kWh/m²/yr) was 2.88 kWh/m²/yr lower than the floor-area-weighted mean (193.30 kWh/m²/yr), while for 2025, the simple mean (173.41 kWh/m²/yr) was 2.37 kWh/m²/yr higher than the floor-area-weighted mean (191.04 kWh/m²/yr). The simple mean increased by 7.99% and the weighted mean decreased by 1.17% between 2023 and 2025, indicating they move in opposite directions.

### Evidence
- SRC_132890ec7ad3 | columns Total m² and Electricity kWh/m²/yr (common cohort, 22 rows) | 2023: simple 165.42, weighted 193.30 kWh/m²/yr

## 6a3f0926-6fb3-4d59-98be-db5c8bad264e

The supplied Stamm geometry for BK_WD-10651 has a vertical extent of 4.50 m (from Z 426.9168 to 431.4168), which is 15.50 m shorter than the whole-tree height attribute of 20.00 m.

### Evidence
- SRC_3f651df50a11 | feature bauminventar_3d.2 (baumnummer=BK_WD-10651, baumteil=Stamm) | Z 426.917 to 431.417; span 4.50 m; hoehe_baum_total 20.0

## 6a453029-bb63-428b-99a3-d53c19ba7cd7

The average recorded building height is 13.59 m, based on 2972 records that have a measured height; 8 records are missing this data and are not treated as zero.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label Building, properties_json.measured_height | 2972 values, mean 13.59 m, 8 missing

## 6b837e1a-d1a3-40d4-a8db-b4bdbcec7547

No, Heyington's station-level flag of 0 does not settle access for all its stops because the replacement-bus stop (26194) has an explicit wheelchair_boarding value of 1, while the two rail platforms (12263 and 12264) have an explicit value of 2, meaning they do not inherit the parent's flag.

### Evidence
- SRC_9d999a4195e2 | stop_id=vic:rail:HEY, wheelchair_boarding | parent station wheelchair_boarding=0

## 6bacba06-7493-4abb-820a-e94f7a3b28a2

No, the calculated amount of 61.65 kWh/year does not reproduce the reported Total_Electricity_Energy of 1,483.884 kWh/year, resulting in a gap of 61.65 kWh/year. This gap cannot be assigned to a particular missing component because the source documents only include lighting, equipment, and photovoltaic generation, with no definition for other electrical end uses such as fans, pumps, or heat pumps. The gap is proportional to Photovoltaic_Power at 5.00% (61.65 / 1233.25 ≈ 0.0500), indicating a systematic difference rather than a missing component.

### Evidence
- SRC_e962e3fc4df4 | line 3, columns Interior_Lighting_Energy, Interior_Equipment_Energy, Photovoltaic_Power, Total_Electricity_Energy | Interior_Lighting_Energy=319.98, Interior_Equipment_Energy=2335.5, Ph…

## 6bcde794-45f9-4050-8bb0-b3a950921e42

11.99% of all 6,061 West Midlands casualties were under 16, while 12.25% of the 5,936 casualties with known ages were under 16.

### Evidence
- SRC_65a39d9d2386 | age_of_casualty, joined to collision police_force via collision_index | West Midlands (police_force 20): 727 aged 0-15, 125 age -1, 10 age 0

## 6bf68aff-e5be-4b75-8cb5-a0c24fbbcff0

Yes, you can reach KLIA2 by 08:45 using the N52 connection (trip R1705016_T2), which arrives at 08:45; alternatively, the N50 connection (trip R1705007_T3) arrives at 08:25.

### Evidence
- SRC_625739440a7f | stop_times.txt, trip_id=R1705003_T12, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 08:25 NILAI SENTRAL, arr 08:45 KLIA2

## 6c3d4728-148b-44cc-b895-0fb0468bddec

The rows tie at α = 0.40 with a common score of 8.97. For α < 0.4, row 26 is preferred; for α > 0.4, row 28 is preferred.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, cells A26:J26 | row 26 values

## 6c65faf4-e945-43fd-a168-074c8d017147

No, these pages cannot be treated as the complete building inventory because the API reports 60 and 58 matching buildings across the two pages, while the actual distinct building identifiers present are only 4. Additionally, the API indicates that further pages exist via "next" links, and the two pages use different bounding boxes.

### Evidence
- SRC_535ab8cab643 | links (rel=self, rel=next) | query bbox 85000,446700,85100,446800; a next page link exists

## 6ccf53c8-5cb9-44c0-b94c-8e1462c1a0c9

The Arizona Brewery is not located on sheet 2, and its fill material cannot be determined because the label was not found by OCR and requires direct image checking; consequently, its position relative to Fifth and Allen Streets cannot be determined because the labels for these streets were also not found by OCR on sheet 2.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols

## 6d57ac5d-6dba-43e9-a83a-57a659773b9f

There are 30 Ancient and 120 Over Mature entries; these labels cannot be averaged to report an average age in years because DCC Age is a descriptive life-stage category, not a number of years.

### Evidence
- SRC_a9426f7d7b10 | Age = "Ancient (Ruin)" | 30 records

## 6dce37d5-973b-45be-be55-2d7c79508b27

No, the figures are not a contradiction because 11.4 TB multiplied by 12 equals 136.8 TB, which rounds to 137 TB; however, the graph is not a sound basis for claiming growth because the measurement method varied along the period, and the report explicitly states the graph is only for a broad idea of data volume, not to draw conclusions on variations over time.

### Evidence
- SRC_bcf6d961527d | PDF page 12 (printed p. 10), section 3.1 Internet Access, sentence 'In 2024, 11.4 TB of data were ...' | 11.4 TB average monthly, 137 TB total for the year

## 6e23617a-ea38-4504-aa24-f13f77b73ef9

No, exact property-name matching would not reliably join the workbook's heated-area requirement to the export because the requirement name in the workbook is '720_Köetav-pind' while the model property name is '720_Köetav_pind', resulting in a mismatch due to differing hyphens and underscores. To handle this, you should normalize the names by replacing hyphens with underscores and case-insensitive matching, then join the records using the property set identifier (AR_Ruum) and the numeric code (720) before verifying the data type (IfcBoolean).

### Evidence
- SRC_2b362a842800 | sheet AR_Ruum, row 14 (B14, L14) | 720_Köetav-pind: Kas tegemist on köetava pinnaga?

## 6f153d11-7949-472b-8630-67ae37cf72d2

No, H and R in the inventory do not refer to height categories; they are inventory type codes where H stands for "Hors rue" (off-street trees) and R stands for "Rue" (street trees). In the current snapshot, there are 219,419 street trees (R) and 116,876 off-street trees (H), totaling 336,295 records. In the north snapshot, there are 8,573 street trees (R) and 2,585 off-street trees (H), totaling 11,158 records.

### Evidence
- SRC_0de361fa3c73 | column INV_TYPE, value counts over 336,295 data rows | R 219,419, H 116,876

## 701a5247-54c4-49ad-9203-373c79467ea9

No, the table does not support the claim that the newer release provides a finer solar-radiation grid because both the satellite (SARAH-2 to SARAH-3) and reanalysis (ERA5) grids remain at 5 km and 31 km, respectively, with no change in spatial resolution. The only difference is that the satellite grid covers the entire area while the reanalysis grid covers only the coastal zone.

### Evidence
- SRC_bcf6d961527d | PDF page 15 (printed p. 13), Table 2, row Solar radiation (satellite) | CMSAF SARAH-2 5 km -> CMSAF SARAH-3 5 km (unchanged)

## 70257725-5800-42d0-a7bd-4333572bee3e

No, electricity connectivity was measured in 2019 while under-five mortality was measured in 2014; the under-five mortality correlation was the non-significant one.

### Evidence
- SRC_4a8d9f329087 | page 11, Table 2, SDG 3 indicator 3.2.1 | Under mortality rate: data year 2014

## 70af7ec3-d8d2-4410-93b9-03db53278e24

Green in this key marks 'specials' (a building category), not vegetation, so it cannot be used to determine park or tree-cover totals. The map legend defines green as a building classification, not a vegetation layer, and the source notes explicitly state that the map has no park, tree, or canopy layer. Therefore, the count of green buildings does not provide park or tree-cover totals. The key also indicates that buildings are colored yellow, red, blue, or brown to represent frame, brick, stone, and adobe respectively.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, brown=ADOBE

## 70c29c7b-c86a-4f17-994a-4c9296016a36

There are 15,962 DCC rows and 15,824 distinct ID values, with 22 ID values occurring more than once. An ID-only deduplication would discard 138 rows.

### Evidence
- SRC_a9426f7d7b10 | ID (all records) | 15962 rows, 15824 distinct IDs, 22 repeated

## 70c7007e-b1f6-4bc1-8f1b-d194678c3797

For X1 = 0.74, X7 = 0, and X8 = 0, the orientation with the lowest Y1 is Code 28 (Y1 = 6.01), and the orientation with the lowest Y2 is Code 26 (Y2 = 10.90).

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26, 27, 28, 29, columns A:J | X1 = 0.74, X7 = 0, X8 = 0: 4 rows

## 714cbc1b-8f9f-40ac-bf99-5ec7b136a61f

The access tag is yes, but this does not establish that the woodland is legally protected because the record lacks a protect_class, protected, or designation tag.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/76186, properties_json (osm_* and other_tags) | tags natural=wood, access=yes, hoitoluokitus_viheralue=C1, type=multi…

## 720e41c9-ca3e-467d-995b-0e0fb77546a6

The residential gas use per delivery point in Île-de-France in 2023 was 10.68 MWh per point, calculated from a total consumption of 24,748,592.780 MWh divided by 2,318,107 delivery points.

### Evidence
- SRC_d760112284e3 | dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2023, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2023 Résidentiel: 24,748,592.780 MWh, 2,318,107 points

## 7278acdc-d691-4adc-88fc-7019be3bd9a4

No, the supplied files do not contain bus-stop locations, and the Montreal-Nord borough file explicitly states that geographic positioning (XY or lat/long) is not available, making it impossible to assign records to their nearest bus stop using only the provided coordinates.

### Evidence
- SRC_1da2ffe130b7 | result.methodologie, field `Coord_X` | Coord_X: (coordonnée spatiale) Coordonnée X NAD 83 MTM8.

## 7320ef84-d64d-4174-aff6-c85f158d5ea0

The hypothetical building implies 80.25 litres per day and 29,291.25 litres per year.

### Evidence
- SRC_e962e3fc4df4 | line 2, column Domestic_Hot_Water_Usage | Domestic_Hot_Water_Usage = 0.5

## 73266d38-1194-4260-9a05-5cd77e0cde03

There are 140 blank values and 383 values at or below zero in the consolidated file, totaling 523 records.

### Evidence
- SRC_0de361fa3c73 | column DHP, all 336,295 data rows | DHP: 140 blank, 383 zero, 0 negative

## 7357a6a2-b1cc-407e-a4ab-381869d4bd2e

Yes, a trim-aware check can find 10,143 missing Site_name records that are blank after trimming spaces, even though SQL reports zero nulls.

### Evidence
- SRC_3670aa7c7878 | Site_name: IS NULL vs trimmed empty | null 0; blank after trim 10143

## 73c301d2-20f9-4828-9f3a-56aafd6f5a8f

No, a street-versus-off-street split cannot be determined for Outremont because the INV_TYPE field is blank in all 7,683 data rows in the outremont.csv file, making it impossible to classify records as either street or off-street trees.

### Evidence
- SRC_18ad7d6486a3 | column INV_TYPE, all 7,683 data rows | INV_TYPE blank in every row

## 748e2730-e33b-400b-8134-546047cdf1b8

For Wajir in scenario 7, 75.79% of the population is outside the one-hour zone, with an uncertainty range of 72.77% to 78.53%.

### Evidence
- SRC_4a8d9f329087 | page 14, Table 3, Scenario 7 column, rows Wajir | Wajir 24.21 [21.47–27.23]

## 74b88ae4-e699-4ec5-8365-c2f57953b96b

Yes, the pair INV_TYPE and EMP_NO identifies one row in this consolidated snapshot because every unique combination occurs exactly once, as confirmed by the 336,295 distinct INV_TYPE/EMP_NO combinations in current.csv.

### Evidence
- SRC_0de361fa3c73 | columns INV_TYPE, EMP_NO, all 336,295 data rows | 336,295 rows, 336,295 distinct INV_TYPE/EMP_NO

## 7502cb43-2364-4b9b-93e7-a0709d9acf8a

The published 2025 cumulative entry stands at 114,201 trees, which is 14,201 trees above the 100,000 benchmark.

### Evidence
- SRC_6eef62cb8980 | annee=2025, solde_net_cumule | 2025 cumulative net = 114201

## 75a152e3-5bb3-4cb1-af98-e702161c6cfb

MT_162 energy on 18 June 2012 was 7,531.02 kWh, and the percentage change from that value to 18 June 2013 was -9.54%.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-06-18 00:00:00 to 2012-06-18 23:45:00 (lines 51265-51360) | MT_162 2012-06-18: 96 rows, sum 30,124.07 kW-values, energy 7,531.02…

## 76114296-9a50-4c3f-b5b6-508671a9a4d3

The straight-line distance is 539.3 meters, but this cannot be quoted as the walking distance because the projection holds no routed path between the two locations, and real walking routes follow streets and paths, making them normally longer.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/14189463, properties_json center_x, center_y | centre E 25498657.802, N 6674578.071

## 76163b71-e58f-4f82-9914-9d10989d2637

The average FBE claims indicator is 13.46% of all customer accounts, but this is not a proven coverage rate because the numerator includes indigent households who are not eligible for the program, and the denominator includes non-indigent households who are not eligible, while the files contain no count of eligible households.

### Evidence
- SRC_023c01f251ef | sheet Sheet1, cell B11 | FBE 17/18 = 103,378

## 76b2cf40-48e9-43a5-96e8-b289e6e33f61

No, you cannot label the dashboard "all buildings in Lille" because the collection is not complete and does not represent a random sample; it only contains the first 100 buildings returned by the API for INSEE code 59350, acquired on 2026-11-04. The download supports a label such as 'first 100 RNB records returned by the API for Lille (INSEE 59350), acquired 2026-11-04; not complete, not a random sample'.

### Evidence
- SRC_4d411f4ccabb | selection_method | Consecutive native API cursor prefix:20pages of5objects; acquisition…

## 76e8dde8-8a64-45b2-aa67-27a887be01d0

The dashboard should show 81.00% relative humidity.

### Evidence
- SRC_486d9b9703eb | section Dataset characteristics, field hum | hum: Normalized humidity. The values are divided to 100 (max)

## 770b31bf-26e9-4f8b-8b77-bf5b3b5044a0

17 building visits and a total budget of €3,680.00.

### Evidence
- SRC_c49f7085fa41 | all objects, addresses[] | 17 buildings with address links > 1, 41 address links

## 77a19e2e-ec71-477e-bee0-8e2794b762e4

No, Christmas Day 2012 was not a working day because the dataset explicitly flags it as a holiday (holiday = 1) and sets workingday = 0 for that date.

### Evidence
- SRC_7824dbf4af25 | dteday=2012-12-25, columns holiday, weekday, workingday | holiday=1, weekday=2, workingday=0

## 78088205-9547-4e76-acae-a70afc6e0b5a

No, the inclusion of Record 607 in the public inventory does not establish council ownership or current public access, as the record's location is explicitly stated as the "Back Garden of neighbouring hse" and the dataset contains no fields for ownership or access status. The record's age is 0, which does not establish new planting, and the dataset is a 2019 inventory that does not reflect current conditions.

### Evidence
- SRC_3670aa7c7878 | Tree_code = 607 (_id 1) | Act_height 15, Height 4, Age 0

## 78c765f9-ce5a-4215-9be0-178278627d02

No, you cannot assume all 24 pairs are present because only 16 distinct (X7, X8) pairs actually occur. The distribution code 0 occurs in 48 rows, always with X7 = 0, and conversely X7 = 0 occurs only with X8 = 0.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns G:H | 16 distinct (X7,X8) pairs

## 79b9a1c9-14ff-460c-bfb8-e3b4666b3f32

You should label the household interviews as January 2022 and the latest NDVI image as August 13, 2020.

### Evidence
- SRC_f2859e17ab7b | page 5, section 'Generation of Normalized Difference Vegetation Index (NDVI) maps' | NDVI images 2000/02/12, 2015/01/01, 2020/08/13

## 79c5834d-c34e-49e9-a797-2cf411182019

No, the horizontal body footprints of rooms 3-1 and 3-3 do not touch; their shortest planar separation is 0.12 metres. This geometric distance does not establish a usable walking route because the model's space geometry indicates no circulation between the rooms, and the gap is likely wall thickness.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'

## 7b96f9b6-3662-4fad-8181-8023c7ba8517

There are 18 Poor DCC records with no height band, and they should not be treated as measured zero-height trees because records with unknown height do not satisfy known height-band criteria.

### Evidence
- SRC_a9426f7d7b10 | Condition = "Poor (Low Vitality/Extensive Defects)" AND Height is null | 18 records

## 7c4fff15-32d3-44a6-aa13-6659f186e5b4

No, the survey did not find that women had a 6.92 times higher probability; it found an adjusted odds ratio of 6.92, which compares odds, not probability. The estimate was adjusted for population density of district, income level of district, and neighbourhood greenness.

### Evidence
- SRC_f2859e17ab7b | page 12, Table 6, row Gender: Female | Female: crude OR 5.91, adjusted OR 6.92

## 7d20894b-e4bc-45eb-8b95-4b6bb4d262f4

Row 28 has the smallest Y1 value of 6.01.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26, 28, columns A:J | Y2 <= 11: 2 rows

## 7d5799b2-65da-41ce-87fc-b23eebe85767

The hypothetical calculation results in a total energy removal of 2,888.41 kWh.

### Evidence
- SRC_c895480d4a54 | columns MT_125, MT_162, MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | combined MT_125+MT_162+MT_200 on 2012-01-16: peak 1,605.64 kW at 18:45

## 7dd4a2f7-5084-4ff9-afb1-2e9d9c00ca98

No, subtracting the two counts is not a valid estimate of trees removed because the history file covers 14 boroughs while the current file covers only 13, and the missing 14th borough (LaSalle) and the current file's Lachine borough mean the difference includes scope differences and renumbering rather than actual removals.

### Evidence
- SRC_1da2ffe130b7 | result.resources[1].description | history covers 14 boroughs

## 7ebfcde9-f954-44b1-bcc0-6890102a40c3

The disc area of the crown for tree 00008100_0014f10e is 38.48 square metres.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0014f10e, kronedurch and gml:pos | 00008100_0014f10e: kronedurch 7.0 m, point

## 7ed885b2-f4f4-43b6-a461-9d6b6dfa71d7

The lowest daily count is 22 rentals on 2012-10-29, with 2 casual and 20 registered rentals. There is only 1 hourly row for that day (hour label 0), and the missing 22 hours cannot be read as proof of closure because the data files lack a service-status or closure field.

### Evidence
- SRC_7824dbf4af25 | dteday=2012-10-29, columns casual, registered, cnt | cnt 22, casual 2, registered 20

## 7fe12ae7-c3af-47b2-ba34-1cb522e66608

No, sales and purchases did not move in the same direction. Energy sold decreased by 1.99% while energy purchased increased by 1.32%, resulting in a reported loss share that increased by 3.01 percentage points.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells D38, D39 and E39 | energy sold 2014/2015 10,186,830,978.35, 2015/2016 9,984,286,923.12

## 8037ac50-eaff-491a-836e-afcfa37e7507

There are 19 buildings with no address at all and 17 buildings that have an address but are missing at least one ban_id.

### Evidence
- SRC_c49f7085fa41 | all objects, addresses[].ban_id = null | 17 addressed buildings missing a ban_id

## 812a8e8e-ff16-44fe-a8a8-072933dac94e

Do not drop the roof; record the roof height as 9.51 m (70th percentile) or 9.79 m (maximum) NAP, as the building has a sloped roof surface with a LoD 2.2 solid containing 99.0 m² of roof area.

### Evidence
- SRC_a3f4365c0e45 | features[0] (Building NL.IMBAG.Pand.0503100000004561), child BuildingPart LoD 2.2 Solid, RoofSurface faces | 2 roof faces, 99.0 m² roof area

## 81ab7dfe-339e-41de-b284-13003750fb76

Yes, energy use has gone up since the 2023 file. Using all listed rows, the proxy increased by 22.57% (from 37,573,009.07 to 46,053,632.59 kWh/yr), while the common cohort of 22 buildings decreased by 5.11% (from 37,573,009.07 to 35,653,481.57 kWh/yr). The difference is that the 2025 data includes 10 additional buildings not present in the 2023 file, which significantly increased the total energy use.

### Evidence
- SRC_132890ec7ad3 | Total m² x heating/electricity columns (all listed rows, 22 rows) | 2023 all listed rows: heating-plus-electricity proxy 37,573,009.07 kW…

## 823836bf-9f47-41d5-8f07-5331ee0e3a6c

No, the supplied export cannot reliably place the records on a map because the Location and Site_name fields are blank, and the Tree_locn field only contains a fragment without coordinates. The maximum Act_height is 89, attained by two records: Tree_code 194608 (Small-leaved Lime) and Tree_code 205204 (Lime spp). These records cannot be mapped because their coordinates are missing, and the export contains no coordinate fields.

### Evidence
- SRC_3670aa7c7878 | Act_height = 89 (max) | Tree_code 194608, 205204

## 828abd00-8f62-4644-9e4c-eae906cee74c

For MT_162, the energy represented by the rows labelled 16 January 2012 is 9,392.10 kWh.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10…

## 82d74f9a-8a44-44ee-8e9f-c20bd3adec1d

No, you cannot route a present-day pedestrian shortcut through the open space around Pioneer Livery because historical map sheets are not current municipal surveys and do not reflect present-day public right of way, ownership, or legal access.

### Evidence
- SRC_6bc0da1d4d44 | sentences 1, 4, 6 | historical map; not current condition or access

## 839480ab-e2cb-40e9-bd84-6cd484eebee9

Yes, all 145 respondents who selected "not suitable for children to play" would fit in a hypothetical 150-person outreach pilot, representing 26.70% of non-users.

### Evidence
- SRC_f2859e17ab7b | page 9, Table 3, block 'Reasons for not using green spaces' | Reasons for not using green spaces (n = 543): Having to travel long d…

## 83d428f2-313f-4787-83e2-9b6d1a57e477

No, the arithmetic is inconsistent because the printed claim states 79 urban areas represent 29% of the total, but the counts imply 79 is only 25.73% of 307. The printed percentage is inconsistent with the two counts; the paper does not explain the difference.

### Evidence
- SRC_4a8d9f329087 | page 1, section 'Abstract' | total 307

## 842e0d30-d1b2-46f9-ac00-73268ad39981

There are 70,908 keys that occur in both the inventory and the register.

### Evidence
- SRC_2af3e1e5670c | properties.baumnummer starting 'BK_' (prefix removed) | 77,229 distinct BK_ keys

## 8457add5-d359-438e-b95f-4ddbec5bcfcb

For the 2009/2010 period, the published loss percentage is 5.00%, while the calculated figure of 100×(purchased−sold)/purchased is 4.97%.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells F33, D33 and H33 | 2009/2010: purchased, sold, published loss 5.00%

## 84a433c1-06b2-4a0e-ad6b-ef618e766cfd

No, the stored roofpitch value of 50.0 cannot be copied as tilt above horizontal because the calculated tilt from the 3D plane normals is 40.0°, which equals 90° minus the stored value, indicating the stored field uses a different reference. The two coordinate-derived roof planes have a tilt of 40.0° above horizontal, and the total roof surface area is 148.7 m². The stored roofpitch value of 50.0° does not represent the tilt above horizontal, as it is the complement of the actual tilt (90° - 50.0° = 40.0°).

### Evidence
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2

## 851c36d1-e79e-4a51-953c-18d52af14a5e

No, the high-income district row does not show lower odds after adjustment; the adjusted odds ratio is 0.97 with a 95% confidence interval of 0.63 to 1.50, which includes 1 and is not statistically significant.

### Evidence
- SRC_f2859e17ab7b | page 14, Table 8, row Income level of district: High-income | High-income: crude OR 0.27, adjusted OR 0.97

## 85253c5b-7f85-43e1-ad73-49c3dbb06691

The spaces assigned flat label 1 are 1-2, 1-3, 1-1, and 105. A room-name-prefix filter would miss 105, which carries the flat label '1' but a different name. The total area for these four spaces is 114.50 m².

### Evidence
- SRC_9d189c949620 | AR_Ruum.722_Eluruumi_number = '1' | 4 spaces: 1-2, 1-3, 1-1, 105

## 8532ae9f-788c-4392-8df5-bfaaaf09d393

The rule yields a capacity of 480.30 kWp and an annual generation of 432,268.38 kWh (approximately 432.27 MWh) per year.

### Evidence
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m²

## 8720ea1f-8abd-498a-b47b-a82daad8ab58

No, the Civic Offices building offers the largest annualised reduction at 823,124.13 kWh/yr, but it is not the highest-intensity building; the Markievicz Leisure Centre has the highest intensity at 484.43 kWh/m²/yr with a reduction of 68,837.50 kWh/yr.

### Evidence
- SRC_cbb06cd08102 | Building=Markievicz Leisure Centre (line 19), Electricity kWh/m²/yr | Markievicz Leisure Centre: electricity 484.43 kWh/m²/yr (highest)

## 884b9cbd-a0aa-4273-800b-620f2895cbd8

Adding Heating_Energy (9548.84 kWh/year) and Water_Systems_Energy (3460.44 kWh/year) yields 13009.28 kWh/year, which differs from the reported Total_Heating_Energy (13009.29 kWh/year) by 0.01 kWh/year.

### Evidence
- SRC_e962e3fc4df4 | line 2, columns Heating_Energy, Water_Systems_Energy, Total_Heating_Energy | Heating_Energy=9548.84, Water_Systems_Energy=3460.44, Total_Heating_E…

## 8868f281-b628-4dd9-86cb-9d4c90c3d449

No, these are not supposed to be 2023 district boundaries; the metadata indicates that the boundaries represent the year 2020, even though the build date is December 12, 2023.

### Evidence
- SRC_8d80d2687aeb | boundaryYearRepresented, buildDate, sourceDataUpdateDate | year represented 2020; build Dec 12, 2023

## 8902580b-6dfc-4166-a9a0-51590c7e7d57

No, the paper does not establish that residents can afford the journey or obtain the services they need; it explicitly states that physical access does not guarantee affordability or economic and social access to urban services. The study only considered physical access, which does not ensure affordability or access to services. Additionally, travel time was computed to the nearest urban centre, potentially bypassing the nearest center where services might be unavailable. Finally, the study did not discriminate between spatial access to different sized urban areas, which correspond to different resources and opportunities.

### Evidence
- SRC_4a8d9f329087 | page 18, section 'Limitations' | physical access only; not affordability

## 891eeaf0-e4e6-47ce-9ae4-947adaac1d09

Yes, 6,321,269 records were first returns, representing 99.19% of all 6,373,072 records in the tile.

### Evidence
- SRC_43a81f2c544c | point records, return number and number of returns fields | first returns 6,321,269; last returns 6,321,209

## 89bdc4d2-0e98-4a9e-bc64-aa16d7519be7

DCC contains 518 distinct non-null Species labels, while DLR contains 181 distinct non-null Common_nam labels. No, the larger label count is not enough to rank the two areas' biodiversity because the label systems differ (scientific vs. common names), the exports are partial inventories of different years and areas, and the counts do not account for abundance or evenness.

### Evidence
- SRC_a9426f7d7b10 | Species (distinct non-null values) | 518 distinct labels; 152 null

## 8ae7968d-cec5-477f-87c0-df83c84cfe2b

No, the two methods do not select the same 36th record. The full-precision sort selects record 459140 (Energy_Use_Intensity = 13.672237716462025), while the spreadsheet's rounded-and-line sort selects record 351531 (Energy_Use_Intensity = 13.674370350901556). The difference is that full precision ranks 13.672237716462025 before 13.674370350901556, whereas the spreadsheet rounds both to 13.67 and then uses line number 351531 as the tie-breaker.

### Evidence
- SRC_e962e3fc4df4 | line 351531, column Energy_Use_Intensity | Energy_Use_Intensity = 13.674370350901556 (rounds to 13.67)

## 8b1ec48a-4683-4133-a2f2-8bf94bae743f

No, you cannot assume the default horizon accounts for neighboring buildings; the report states that the default horizon is terrain-only and requires manual input for surrounding buildings. The report specifies that the default horizon uses a 90 m x 90 m Digital Elevation Model (DEM) database, which does not include buildings. To account for surrounding buildings, the user must manually insert the corresponding data for each case they want to evaluate. This manual input is required because the default horizon profiles only consider the impact of terrain and built structures on shading profiles.

### Evidence
- SRC_bcf6d961527d | PDF page 18 (printed p. 16), section 4.3 Horizon shading profiles, sentence 'Currently, PVGIS uses the Digital Elevation Model ...' | ...Digital Elevation Model (DEM) database “SRMT-3 DEM” with a spatial…

## 8be76725-66fe-4a0e-9121-96860e4a156d

No, you cannot put 45,000 distinct crashes in the combined summary because the 45,000 figure represents the total number of crash-report tweets, not unique crashes, and the police reports are reports rather than distinct crashes, so the label would be doubly misleading.

### Evidence
- SRC_78771532494d | excerpt p.8 (original p.9, printed p.6) to excerpt p.9 (original p.10, printed p.7) | 870,000 tweets; 45,000 crash reports; 30,000 unique crashes

## 8bf7bd6f-9118-4127-ba3c-be4948a914bd

September 2012 had the most recorded rentals with a total of 218,573.

### Evidence
- SRC_7824dbf4af25 | cnt summed over dteday 2012-09-01 to 2012-09-30 | 2012-09 total cnt 218,573

## 8d0b8fd5-3660-413c-92f7-bf422c3d7907

The total adjusted serious casualties plus recorded fatalities for Thames Valley is 792.04. Zero adjusted serious values on fatal rows do not mean there were no fatalities; they indicate that fatal casualties are excluded from the adjustment calculation because they are not given an adjustment probability.

### Evidence
- SRC_65a39d9d2386 | police_force=43 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Thames Valley: recorded serious 677, adjusted 734.04, fatal 58, IBRS…

## 8d75f85c-6583-401a-b04f-20548606683f

No, residential gas use per delivery point did not change at the same rate as total consumption between 2022 and 2023 in Île-de-France. While total consumption decreased by 5.54% and delivery points decreased by 1.62%, the consumption per delivery point dropped by 3.98%, which is not equal to either of the other rates.

### Evidence
- SRC_d760112284e3 | dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2022, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2022 Résidentiel: 26,200,821.770 MWh, 2,356,345 points

## 8d950ba0-a72d-42cf-8802-b14d47ff390e

There are 419,634 class-2 records with a minimum elevation of 1.81 m and a maximum elevation of 9.63 m.

### Evidence
- SRC_43a81f2c544c | point records, classification = 2, Z field | class 2: 419,634 records

## 8da04745-8126-44dc-9f65-b1ffbe501415

There were 52 Metropolitan Police collisions recorded on 30 March 2025, but you cannot simply subtract one hour from every recorded time to convert them to UTC because the file contains local clock times only without a time-zone offset.

### Evidence
- SRC_f52a2b9b119f | sheet 2024_code_list, row 72 (collision date) | date format (DD/MM/YYYY)

## 8dfeceb1-c59c-4825-bebd-c71d072dad8c

The LAZ header declares 24,049,593 point records and does not provide an embedded coordinate reference system.

### Evidence
- SRC_f0fbee606ae6 | LAS header: number of point records; VLR list | 24,049,593 point records declared

## 90267fa9-7b1f-4c84-b5d3-37986bb3fd53

Yes, the native record still identifies its Latin genus, which is Prunus.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0022a4bf, gattung_deutsch absent, gattung and art_bot | 00008100_0022a4bf: gattung_deutsch null, gattung=Prunus

## 917d20c9-3708-4254-b7d0-399679c22ee0

There are 6,369,670 records that survive, which is 6,272,808 single-return records. Simply adding the first-return and last-return totals is wrong because a single-return record is counted in both categories, causing a double count of 6,272,808 records.

### Evidence
- SRC_43a81f2c544c | point records, return number and number of returns fields | first returns 6,321,269; last returns 6,321,209

## 91aa028e-88bf-42ff-ac8c-37b7b44f2b43

There are 811,555 measurements and 375,064 distinct RAD_TYPE/RAD_EMP_NO pairs. No, the first number cannot be called a tree count because the EMP_NO field represents a location identifier repeated for each measurement row, not a unique tree count.

### Evidence
- SRC_6df6aac073d6 | columns RAD_TYPE, RAD_EMP_NO, all 811,555 data rows | 811,555 rows, 375,064 distinct RAD_TYPE/RAD_EMP_NO

## 91da2fe8-0d17-47f2-b7de-e9abf8e419a7

You should use July 1886.

### Evidence
- SRC_cd7894632d0a | sheet 2, oval stamp upper right | JULY 1886

## 9215659b-3154-43a2-9be4-9ad6c0f675b0

No, the 6,373,072 point records in the tile are not point records for buildings; they are laser returns classified into categories such as Bare earth ground, Water, and Ignored Ground Near Breaklines, with no building class present.

### Evidence
- SRC_43a81f2c544c | public header block, number of point records | 6,373,072 point records

## 92a82540-a8ca-427f-980b-517453b015f4

1232 park and street records remain, and 1 record is removed.

### Evidence
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)

## 9310d50e-6908-47a0-91ec-bb2cd3223b6f

Yes, a DLR record with Act_height=0 can exist. There are 359 total records with Act_height=0, of which 264 are not Stump.

### Evidence
- SRC_3670aa7c7878 | Act_height = 0 | 359 records; 264 not Common_nam Stump

## 932968c4-46a9-496e-bce8-7f3bf19ccabe

The candidate fails the requirement because the recorded coverage is "no" (does not meet the requirement), even though the capacity is 20 (meets the need) and the fee is "no" (meets the requirement).

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/14189463, properties_json (osm_* and other_tags) | tags amenity=bicycle_parking, bicycle_parking=stands, capacity=20, co…

## 93b6b84e-860b-4431-9f28-7d22767d6cde

The percentage reporting use of a community green space is 9.5% of the 31% of household heads who mentioned availability, not 9.5% of the entire sample. This is because the 9.5% figure in Table 3 applies to the full 600 respondents, whereas the 9.5% in the results text refers only to the 31% who mentioned availability.

### Evidence
- SRC_f2859e17ab7b | page 8, Table 3, block 'Use of green spaces in community/neighbourhood' | Use of green spaces in community/neighbourhood (n = 600): Yes 57, No…

## 9485d254-000a-4ec5-8325-e8f7e217cadc

No, not all zero rows are confined to the 01:00 to 02:00 window; there are 4 zero rows outside this range (02:15, 02:30, 02:45, and 02:00).

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-03-25 00:00:00 to 2012-03-25 23:45:00 (lines 43105-43200) | MT_162 2012-03-25: 96 rows, sum 15,776.25 kW-values, energy 3,944.06…

## 94e61108-ddd9-4456-9755-0c573da75e97

The total is 865 records, split as 451 for "Fairview Park" and 414 for "FAIRVIEW PARK".

### Evidence
- SRC_a9426f7d7b10 | Street, case-insensitive trimmed match = FAIRVIEW PARK | 865 records ("Fairview Park" 451; "FAIRVIEW PARK" 414)

## 94fee40c-16b7-419f-afdc-e8f1713ce410

No, a complete reported-area total cannot be produced without repairing source values because 23-2 (MAGAMISTUBA) has an invalid label '18-5' that must be fixed. The valid-entry subtotal for 2.korrus is 840.40 m², but this total is incomplete because 23-2 is excluded from the sum. To achieve a complete total, the invalid label '18-5' must be repaired to a valid decimal-comma AR_Ruum.120_Pindala value.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #166579 AR_Ruum of IfcSpace #166558 '23-2', property 120_Pindala | 23-2 label '18-5'

## 953f38f1-f263-4aec-a6e7-38cc9885f292

The two streets are Bushy Park and Fairview Park, with a total cost of 550 credits covering 50 Poor-and-tall screening records.

### Evidence
- SRC_a9426f7d7b10 | Poor-and-tall records, Street normalised in (BUSHY PARK, FAIRVIEW PARK) | 33 + 17 = 50 records

## 95a0bbc8-35d7-48f3-91d7-66bf3044bd78

No, there is no separate 2024 gas mean for homes between 201 and 250 m² because the data for that specific category is marked as [no data].

### Evidence
- SRC_7b50b79b250d | sheet Table_1, cells F27, Q27, AB27, G27, R27, AC27 | 2024 Over 200 count 487,937, mean 23,589.8, median 22,449.1; 201 - 25…

## 95e3380b-89e4-4558-ba91-095524bb6688

The dates 03/04/2025 and 04/03/2025 mean Thursday 3 April 2025 and Tuesday 4 March 2025 respectively, with 64 and 65 collisions recorded on each date.

### Evidence
- SRC_f52a2b9b119f | sheet 2024_code_list, row 72 (collision date) | date format (DD/MM/YYYY)

## 9609bdcb-3de5-43bc-ba0f-a52dd0d695e5

No, excluding all lift links alone cannot establish that the real station is closed because the step-free model without lifts still shows a route exists with a minimum travel time of 330 seconds (5 minutes 30 seconds) via the walkway and lift links, whereas the model without stairs shows no route exists.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN1_26168_walkway_1, vic:rail:FGS_LII_26168_walkway_1, vic:rail:FGS_LII_vic:rail:FGS_DP1_elevator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_elevator_1 | vic:rail:FGS_EN1 -> 10920 legs total 330 s

## 968e0e92-15e1-461d-a408-121e6adfb525

Yes, 1.6 inches on the original printed map equals 80.0 feet (24.384 metres); however, a resized screen image does not provide the same guarantee because screen pixels do not have a fixed inches-per-foot ratio.

### Evidence
- SRC_6bc0da1d4d44 | sentences 8, 9, 15 | scale exercise assumes original printed map

## 96b19d08-10d6-405c-8ff5-de30bf6d6aff

The map indicates that the City Water Works pipe is for family use only and does not belong to the stated fire-service provision, which is the Huachuca Water Co's system. The map shows 35 hydrants and 7-inch pipes supplied by the Huachuca Water Co's works, which are distinct from the City Water Works domestic supply.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes

## 97eb78f5-c53a-46de-bea9-15f7ebcc5de1

No, you cannot simply add the areas because the two studies overlap; the naive sum is 23,406.88 m², the correct union is 20,871.13 m², and the amount of double counting is 2,535.75 m².

### Evidence
- SRC_6341327af7f5 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | raw DSM-DTM values in the union selection

## 983581ce-6200-466e-8b75-f9f80e440eec

The closest entrance is "Spencer St" (stop_id: vic:rail:SSS_sEN4) at a distance of 119.62 metres.

### Evidence
- SRC_9d999a4195e2 | stop_id=vic:rail:SSS_sEN4 and stop_id=22188, stop_lat/stop_lon | vic:rail:SSS_sEN4 Spencer St is 119.62 m from 22188

## 98596035-9ecf-481c-abc4-b404ca895601

No, it is not possible to calculate the tree-covered area per resident from the provided files alone because the supplied sources contain no population or resident counts, and the available data only includes tree cover cell counts and total mapped area without resident information.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²

## 997501b5-df7f-4ded-811c-25db89dd17f0

No, Pioneer Livery and the Occidental Hotel are not on opposite sides of Allen Street; they are in the same block. The Occidental Hotel is located in block 38, bounded by Allen Street to the north, Tough-nut Street to the south, Fourth Street to the west, and Fifth Street to the east.

### Evidence
- SRC_cd7894632d0a | sheet 2, block number '38' at pixels (2784, 5371, 2864, 5456) | block 38

## 99786b9c-586f-4219-b7c1-658988f021e9

No, we cannot promise a wheelchair-accessible bus for that airport journey because neither the seremban_a.zip nor seremban_b.zip archives contain a column named wheelchair_accessible in their trips.txt files or wheelchair_boarding in their stops.txt files, leaving the accessibility status unknown.

### Evidence
- SRC_625739440a7f | trips.txt and stops.txt header rows | trips: route_id, service_id, trip_id, shape_id, direction_id

## 99ca2ec3-9369-4cc9-9fd7-24b5dcb0263e

There are 518 distinct non-null Species labels in DCC, with 152 rows containing no label. No, the distinct-label count does not necessarily represent biological species because 29 of those labels are genus-only, unknown, or non-tree entries such as Prunus sp. or Ulmus sp.

### Evidence
- SRC_a9426f7d7b10 | Species (distinct non-null values) | 518 distinct labels; 152 null

## 9a1a2f89-cc16-4d4b-9c7b-57bc40c3389b

No, a raw-difference area of 3,752.50 m² (29.02% of the 12,929.63 m² support) does not definitively indicate an obstruction because the DSM is the top surface, so it cannot distinguish between overhangs, bridges, or clearances beneath the obstacle, and the corridor geometry is hypothetical rather than an official road alignment.

### Evidence
- SRC_157f7bbe36d1 | feature id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c (properties.name=Inspection corridor) | Inspection corridor polygon geometry, EPSG:27700

## 9a2e8722-f2f3-477d-ac3d-ad207032b261

The standard space category is 'Residential and Recreation' and the custom 115_Kategooria field is 'elutuba/köök'. They should not be merged as identical values because they represent different data types (a broad category versus a specific room-type label).

### Evidence
- SRC_9d189c949620 | IfcPropertySet #10604 Pset_SpaceCommon and #10620 AR_Ruum of IfcSpace #10599 | Category 'Residential and Recreation'; 115_Kategooria 'elutuba/köök'

## 9a369e5e-aaa3-422c-85a5-5b45d3012909

The total roof surface area is 148.7 m², calculated by summing the 3D coordinates of the two roof surfaces (74.3582 m² and 74.3575 m²), which excludes interior holes and accounts for the 39.95° tilt above horizontal.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2

## 9b9f36d6-51bc-4a56-bc64-d3510a82df7f

The historical revisions CSV contains 824 change rows and 127 distinct collision IDs. Neither of these numbers should be added to the 2025 collision total because the rows are corrections to records already published for earlier years, not newly reported collisions.

### Evidence
- SRC_19af4c6b9290 | all data rows (accident_index, accident_year, effective_date_of_change) | 824 change rows, 127 distinct accident_index

## 9c31aaef-bf3c-46e3-b77f-b9fd8b88ff36

The period with the highest energy sold is 2007/2008, with a value of 11,163.19 GWh.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells D31 and A31 | energy sold 2007/2008 = 11,163,191,491.69 kWh

## 9c6c053b-075a-4f49-ae45-eda77edb0423

X4 is 21.43% of X2, and X3 + X4 is 110.25 units below X2.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, cells A2:J2 | row 2 values

## 9d24effd-5648-43b0-8ac9-cf3e70b2b0af

No, the DLR entries with Age code 0 (451 records) cannot be counted as the same age group as DCC's explicit "Newly Planted (Within 5 years)" label (617 records) because the DLR metadata does not define what Age code 0 means, and the DCC label is an explicit text description rather than a numerical code.

### Evidence
- SRC_3670aa7c7878 | Age = 0 | 451 records

## 9d7d21f4-f480-4335-a3ec-4b48d26e390e

After exceptions, there are 1,992 active trip IDs for Saturday 26 December 2026; using ordinary weekday flags and ignoring exceptions would yield 3,984 trip IDs.

### Evidence
- SRC_26d049dc8687 | service_id in ['UI'] | 1,992 trips active on 20261226

## 9e697cb0-cace-4829-b87d-542a67a77dcf

In 2024, 25,966 trees were planted, 184 trees were removed, and the net addition was 25,782 trees.

### Evidence
- SRC_6eef62cb8980 | annee=2024, plantes_annuel and abattus_annuel and solde_net_annuel and solde_net_cumule | 2024: planted 25966, removed -184, net 25782, cumulative 69675

## 9ee9edec-5d11-4273-be24-1beda194895a

No, the difference of 4,542,606 dwellings does not tell us how many homes have no gas, because both samples are filtered by consumption ranges (100–50,000 kWh for gas and 100–25,000 kWh for electricity) and exclude imputed values, meaning they do not represent the total population of all dwellings.

### Evidence
- SRC_7b50b79b250d | sheet Cover sheet, cell A21 | For gas, only properties with an annual gas consumption in the range…

## a1058c3d-3747-4ccb-b196-c8de3f3419b1

No, it is not fair to say the city gained that much actual tree cover in a year because the difference in map totals is due to different classification algorithms rather than real land-cover change.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary

## a106b266-075d-4e01-a9f0-9565d5c81f99

Measuring from above yields a plan area of 114.0 m², which understates the combined sloping surface area by 23.3%.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0, 3D area 74.36 m2

## a19321b2-0f6a-427a-99cd-83f2b4da5554

One legend calls season 1 spring because the Readme.txt file defines it as 'springer', while the other legend calls it winter because the publisher_metadata.json file defines it as 'winter'. The documents actually state that Readme.txt uses the code '1:springer' and publisher_metadata.json uses the code '1:winter'. The documents also state that season 1 covers months 1, 2, 3, and 12.

### Evidence
- SRC_486d9b9703eb | section Dataset characteristics, field season | season: season (1:springer, 2:summer, 3:fall, 4:winter)

## a2173b58-9992-4aeb-ac54-c0550ac0a2fe

WD-6294 has the largest planar area at 139.83 m², which is 98.19 m² larger than SE-5521 and 65.90 m² larger than WO-5718.

### Evidence
- SRC_abecc73b3d4f | feature baumkataster_kronendurchmesser.3 (baumnummer=WD-6294) | planar area 139.83 m² in EPSG:2056

## a3497c6c-d9e2-42d2-a73f-3c5585b6da8b

Thames Valley has a 41.78% injury-based reporting share, while Hampshire has a 37.92% share, meaning Hampshire's adjusted estimate carries the greater reporting-system uncertainty.

### Evidence
- SRC_65a39d9d2386 | police_force=43 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Thames Valley: recorded serious 677, adjusted 734.04, fatal 58, IBRS…

## a34b2f74-b1d5-49a2-8bfc-ede125cbc45f

The absent hour label is 5. The mean normalised temperature over the 23 recorded hours is 0.363478, which matches the daily mean when zero is inserted for the absent hour and divided by 24 (0.348333).

### Evidence
- SRC_9653e8986c3b | dteday=2011-01-02, temp column | 23 rows, sum temp 8.3600

## a40b495c-d7c6-4594-a4e0-961bc5003541

There are 185 DCC records marked Dead and 17 records marked Stump.

### Evidence
- SRC_a9426f7d7b10 | Condition = "Dead" | 185 records

## a56ab945-6a82-4c3a-af50-da8b31cee26a

Yes, the repeated autumn hour is represented by four rows per date, but duplicating those rows would not recover two separate observed hour profiles because the data aggregates consumption over two hours into a single set of four rows.

### Evidence
- SRC_c895480d4a54 | column timestamp, date labels 2011-10-30, 2012-10-28, 2013-10-27, 2014-10-26 | autumn clock-change days, 96 rows each

## a5cef3fb-b4bd-4ee4-bfab-9859550b236a

To cover the missing 511.7 km² gap to the south, we need the additional 2021 tile S33E030, which spans from 30°E to 33°E and 33°S to 30°S.

### Evidence
- SRC_5150452c4fae | features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²

## a672a8a9-5985-4aa4-9998-5f6c5872fb25

No, "measured canopy area" is not an appropriate label for the Tree cover total; the correct label is "Mapped Tree cover class area, ESA WorldCover 2021 v2.0.0 (10 m), within the 2020 City of Cape Town boundary."

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²

## a70e1b34-08a7-4963-9ca2-3377924bd9da

The group with Species text starting with "Acer" has a record count of 3648, with 259 records in Poor condition, representing a Poor percentage of 7.10%.

### Evidence
- SRC_a9426f7d7b10 | Species starts with "Acer " | 3648 records

## a7b050e8-3e29-42ef-9cae-5211b91d5941

The fastest step-free route to Platform 9 is via Collins St (vic:rail:SSS_cEN1), taking 180 seconds. The closest entrance on a map is also via Spencer St, but it takes 462 seconds to reach the platform. The straight-line distance to the closest entrance is 119.62 meters.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:SSS_cEN1_vic:rail:SSS_cCN1_walkway_1, vic:rail:SSS_cCN1_vic:rail:SSS_cDP4_fare_gate_0, vic:rail:SSS_cDP4_vic:rail:SSS_LI6_walkway_1, vic:rail:SSS_LI6_22188_elevator_1 | vic:rail:SSS_cEN1 -> 22188 step-free total 180 s

## a7e846be-4821-4b7a-bf39-d1a522718c47

No, this is not a 2025 survey; the fieldwork was conducted between January and June 2022, and the study was published on April 29, 2025.

### Evidence
- SRC_4007ccef1d66 | page 1, citation box | Published April 29, 2025

## a917ea1a-73fa-401d-af5f-dd78aa498f2b

There are 0 configurations that violate the numerical identity X2 = X3 + 2 × X4, as verified across all 768 rows where the maximum absolute deviation is 0.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns B:D | X2 vs X3 + 2*X4 for all rows

## a93c1a07-9f7d-4c61-b4e3-1c68420b953e

No, the handover note cannot state that NSRDB remains a supplied dataset because the JRC PVGIS Status Report 2024 explicitly states that the NSRDB dataset has been taken offline and removed. The report also notes that while a newer version could be considered in the future, the current release does not include it. This is confirmed by Table 2, which lists NSRDB as removed for the PVGIS 5.3 dataset.

### Evidence
- SRC_bcf6d961527d | PDF page 15 (printed p. 13), Table 2, row Solar radiation (satellite) | PVGIS 5.2.1: NREL NSRDB 2005-2015; PVGIS 5.3 (since Sept. 2024): NREL…

## a964c39a-7142-40e8-9064-a6a6f4353fad

No, the circles do not overlap; the gap between their nearest edges is 1.97 meters.

### Evidence
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)

## a9aa8b52-0d5c-4d48-be42-3e1077a1707b

The authors classified Braille and audio information as non-critical requirements, meaning they are important according to regulations but can be managed without significantly affecting autonomy and safety. These requirements are optional under accessibility rules, as they do not impact the ability to use public transport autonomously and safely. However, they are retained to ensure a more inclusive approach for people with other disabilities, such as those with visual or hearing impairments. The paper notes that while these features are not essential for a person with a physical disability, they significantly impact the experience of individuals with visual or hearing impairments.

### Evidence
- SRC_4007ccef1d66 | page 7, section 'Data collection and methodology' | Critical requirements must always be met to ensure the autonomous and…

## aa54d895-d321-4366-9da7-fe6e2cd5253f

Over 2024, the climate-corrected total represents 103.51% of the raw GRDF consumption, a difference of +7,895 GWh.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, annee=2024 (mois 1-12), columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf | 2024: raw 224,951, corrected 232,846, correction +7,894 GWh

## aa6b4cf0-c857-411d-8ec6-071038a94580

No, the latest end date of 20261231 does not mean every route runs on every date up to then. Only 16 of the 34 routes have trips on the services that reach 20261231, and 18 routes have trips only on earlier-ending services. Additionally, calendar_dates.txt removes services on 21 service-dates, meaning the end date does not apply to all routes.

### Evidence
- SRC_26d049dc8687 | route_id and service_id; services ending 20261231 | 16 of 34 routes have such trips

## ab07606c-d3df-459f-923c-68d87fce8ad4

For X5 = 3.5, the mean Y1 is 13.34, and for X5 = 7, the mean Y1 is 31.28. The sample count for both groups is 384 configurations. The difference in mean Y1 is 17.94, representing a 134.48% increase from the X5 = 3.5 group.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37 and 372 more, columns A:J | all rows, X5=3.5: 384 rows

## ab426c4d-94cd-439b-ad31-e633554ba83d

No, there are 876 history measurements with a DHP value at or below zero, but this does not indicate how many dead trees there were because a DHP of zero is a recorded diameter measurement, not a status indicator, and the source data lacks a separate column for tree status.

### Evidence
- SRC_6df6aac073d6 | column RAD_DHP, all 811,555 data rows | RAD_DHP: 0 blank, 876 zero, 0 negative

## ab52bffb-924d-4c5c-b78a-f3a4c88b2a15

We actually downloaded 4 distinct buildings across the two pages, as confirmed by the 5 total features in the source arrays, despite the page counters showing 9 total returns.

### Evidence
- SRC_535ab8cab643 | numberMatched, numberReturned and features array | numberMatched 60, numberReturned 3, 2 features

## ab945b47-cee4-4ce7-bcca-01441e27bf08

Energy sold grew by 0.76% relative to 2017/2018.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells D41, D42 and E42 | energy sold 2017/2018 10,238,624,410.00, 2018/2019 10,316,741,850.16

## ac0f2f90-327a-4406-9e4f-f0e922bf6a88

The statement should read "35% of road-crash deaths occurred within 20 meters of a matatu stop," as the data indicates this is a descriptive statistic about the location of fatalities rather than evidence that matatu stops cause crashes.

### Evidence
- SRC_78771532494d | excerpt p.13 (original p.14, printed p.11) | 35% of deaths within 20 m of a matatu stop

## ac12f62b-444e-4c84-ac63-966014eed484

No, the supplied snapshot cannot calculate a ticket price because the agency_fare_url is only a web link to an external page, not a fare amount or pricing table, and none of the supplied files contain a price, amount, or currency column.

### Evidence
- SRC_179f38e05b94 | agency_id=1, agency_fare_url | agency_fare_url is a web link only

## ac280272-800e-4ac7-bf7c-53acac799f71

No, the point header maximum of 661.574 m cannot be the height of the tallest building because it is an elevation of a single return above the vertical datum, not a building height, and it exceeds the maximum DSM value of 423.76 m. The actual recorded maximum point Z is 661.574 m at E 142,699.825, N 932,172.487.

### Evidence
- SRC_f0fbee606ae6 | LAS header Max Z; point record with largest Z | max Z 661.574 m, class 7

## acd38301-3366-4e8a-974c-78664fe9ab11

No, the power factor and monthly load-factor cells are not reported as zero; they are blank, and the actual reported loss percentage for 1978/1979 is 5.00%.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells F2, D2 and H2 | 1978/1979: purchased, sold, published loss 5.00%

## ace4ca34-a7a4-4f1c-bc5c-4ad26ee74876

You should tell someone the calendar date is Sunday, 8 November 2026, and the local clock time is 03:49:00 (or 02:49:00 if using the 24-hour clock format).

### Evidence
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3084, stop_sequence=27, arrival_time | stop 11214 arrives 27:49:00

## adb69e30-5504-492f-a302-4a08df8a09df

No, the roof surface in the supplied detailed mesh (85.1 m²) does not agree with the sum of the published flat and sloping attributes (90.84 m²); the mesh is 5.7 m² smaller (6.3% less) than the attributes.

### Evidence
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), attributes b3_opp_dak_plat and b3_opp_dak_schuin | flat 0.3 m² + sloping 90.54 m² = 90.84 m²

## adf804e8-7dd4-420c-9853-c4e2e5cda127

The historical guidance warns that filtering on vehicle_type 9 alone misses records coded under earlier specifications, requiring code mapping across specifications, and that a six-digit coordinate is not proof of one-metre accuracy because older coordinates were recorded to five figures and padded with a trailing zero.

### Evidence
- SRC_cd8e4f0d2a47 | paragraph 5 | historical guidance

## ae027518-96d1-4db0-b370-6ace78f4a9bf

There are 33 records with no planting year and 29 records with no stored age, totaling 62 records that have at least one null field.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, pflanzjahr and standalter null (element absent) | 33 null pflanzjahr, 29 null standalter

## ae16906e-b1f8-4666-8db5-820c2b9da738

The supplied sources do not provide enough information to answer this question.

### Evidence
- SRC_e2c1af58e0f2 | police_force=20 (collision_index) | West Midlands (police_force 20): 4,738 collisions in 2025

## ae2a9995-6f36-4665-9521-c93c16d40738

WD-6294's crown footprint is 98.19 m² larger than SE-5521's, calculated from the unrounded geometry areas of 139.83 m² and 41.64 m² respectively.

### Evidence
- SRC_abecc73b3d4f | feature baumkataster_kronendurchmesser.3 (baumnummer=WD-6294) | planar area 139.83 m² in EPSG:2056

## ae2da702-68ba-4da6-a42c-fa7bdf21b447

There are 247 Metropolitan Police vehicle records explicitly flagged as e-scooters, which belong to 246 distinct collisions.

### Evidence
- SRC_a1c476447c98 | escooter_flag=1, collision police_force filter | 247 flagged vehicles, 246 collisions

## ae4e61f8-cbce-49f3-a3ea-c2670203d989

No, the fact that both days have 96 rows does not prove a uniform one-to-one mapping from rows to elapsed quarter-hours because the spring day (March) has only 23 hours, while the autumn day (October) has 25 hours, meaning the rows do not represent equal elapsed time intervals.

### Evidence
- SRC_c895480d4a54 | column timestamp, date labels 2011-03-27, 2012-03-25, 2013-03-31, 2014-03-30 | spring clock-change days, 96 rows each

## ae4f7601-aa23-42c6-b6d2-0aa0d3c58504

No, the supplied codebook is not enough to justify labeling the rows an e-scooter total because the data guide lists two different labels for casualty_type 23 (row 1778: 'Electric motorcycle rider or passenger' and row 1779: 'Personal Powered Transporter'), making the classification specification-dependent rather than universally consistent. Additionally, filtering for casualty_type 23 selects 481 rows, but only 1,162 of all flagged casualties in the scope are e-scooter-flagged, and none of the 481 rows have the e-scooter flag set. EVIDENCE TAG, EVIDENCE TAG

### Evidence
- SRC_65a39d9d2386 | casualty_type=23 | 481 casualty rows with casualty_type 23

## aece4244-b798-4f63-8d1c-d7b0a12681f9

The RNB IDs satisfying all three conditions are X1MQXNXA5C4P, CG81TDJ17AXG, and 46JPDFD7KW3E.

### Evidence
- SRC_73c107c36dd2 | all objects, addresses[], plots[] and shape | 3 buildings meet: address links >= 2; parcel links >= 2; footprint ar…

## af51e25c-8fc2-4a59-9523-269ce38400ec

No, we have not lost all the tree locations. The geometrie_gdo attribute is empty in 81,142 features, but the actual tree positions are stored in the non-empty GeoJSON geometry within each feature.

### Evidence
- SRC_6d18ee871a91 | properties.geometrie_gdo and feature geometry | geometrie_gdo null in 81,142; 81,142 non-empty geometries

## afeeafa0-72b7-491e-85df-697c8eac97c7

The closest other supplied building marker is 1ZCBVGT8J9B2, located 244.70 m straight-line from CG81TDJ17AXG.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].point and [rnb_id=1ZCBVGT8J9B2].point | nearest marker 1ZCBVGT8J9B2 at 244.70 m

## b087f245-515f-40f9-97d6-c93cb4384426

The field stammumfg represents the trunk circumference in centimetres, not diameter; therefore, the value is 100 cm (1.00 m) circumference, which corresponds to a diameter of approximately 0.32 m.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_0014f10e, stammumfg | 00008100_0014f10e: stammumfg = 100

## b0c7ef9d-c362-494f-80f8-f7e1a31c6e31

One pixel represents exactly 0.0625 m² of ground area.

### Evidence
- SRC_6341327af7f5 | GeoTIFF geotransform (pixel size) and CRS | pixel 0.25 x 0.25 metre, EPSG:27700

## b2a95fd3-e76f-41e9-9eb8-552cc40eb3d6

The loader should not drop these links because the study rule explicitly permits recorded traversal times including zero, and zero values do not prove physically instantaneous travel as the feed holds no measured walking times. This is confirmed by the fact that pathways.txt contains 3,847 link records, but only 1 has a traversal_time of 0, which represents a bidirectional walkway link rather than a physical instantaneous travel event.

### Evidence
- SRC_4777e72e4288 | rows with traversal_time=0: pathway_id vic:rail:PKM_EN2_vic:rail:PKM_EN3_walkway_1 | 1 record(s) with traversal_time 0

## b31a0aa5-d8f8-4795-a905-f75bf73f9615

No, for each compactness value X1, there is only one distinct X2 value represented, so the table does not allow varying compactness while keeping X2 fixed to isolate a compactness-only effect because X1 and X2 are perfectly confounded.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns A:B | X1 and X2 for all rows

## b31d5ecd-0b4d-415b-8944-357f660cc6b3

Of the 225 under-16 weekday-window casualties, 155 were pedestrians, representing 68.89% of that group. No, it is not accurate to describe them all as walking to or from school because the casualty records lack a journey-purpose field, and the analysis explicitly states that it is not a verified school-journey or term-time population.

### Evidence
- SRC_65a39d9d2386 | casualty_class (window group) | 155 of 225 pedestrians

## b32503dd-7eca-49b9-b530-bd6094570ea0

No, the extract cannot estimate a complete count of every tree in Berlin. It only covers 1,233 records (838 park + 395 street trees) from a specific query window in district Mitte, and forests are excluded. The supported coverage is limited to street trees and the portion of park/green-space trees held in the register for the returned window only.

### Evidence
- SRC_19438b79f2d9 | paragraph 2 | The frozen WFS query requested bbox391000,5819500,392000,5820500 in E…

## b3951964-e40a-43f5-a64b-003da56af129

Among the 2,032 register entries with strasse 'Uni Irchel, Winterthurerstr. 190' and a known planting year, 629 were planted in 2000 or later, representing a share of 30.95%.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190', properties.pflanzjahr >= 2000 (non-null denominator) | 629 of 2032 known-year records planted 2000+

## b4bd486a-4813-43d8-a17a-c07ad0ca9757

No, there are no missing cells in the actual A2:J769 data table, and blank rows or columns K:L should not be counted as missing observations because the table contains 768 nonempty sample rows with 0 missing cells within the range A2:J769.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, header A1:J1 and data A2:J769 | 768 samples x 10 columns

## b5196d31-f17e-4555-9098-0bd7b069c6b9

No, the November 2021 publication date does not mean this was a November survey; the project acquisition window is April 1 to April 15, 2021, and the catalogue item was published on November 18, 2021.

### Evidence
- SRC_739c09237a6c | publicationDate, lastUpdated | publicationDate 2021-11-18

## b6131c7d-8c03-4558-97cc-e2a168e07f69

The declared 5.korrus level is 13.40 metres above the 1.korrus level.

### Evidence
- SRC_9d189c949620 | IfcBuildingStorey #7340 and #279276, Elevation | 1.korrus 0, 5.korrus 13400 (mm)

## b6d99ebd-f8ad-4de6-b6ff-2bae433c1c64

There are 1,037,143 coordinate records and 1,700 distinct shape IDs in shapes.txt. No, those coordinate records are not additional station locations; they represent vehicle alignments, while station locations are found in stops.txt.

### Evidence
- SRC_d7a61e0acc5f | all data rows, column shape_id | 1,037,143 point rows; 1,700 distinct shape_id

## b7a5258c-89bc-4de3-8e19-5537a73b5ee9

Between Coolock Swimming Pool and Civic Offices, Civic Offices has the larger annualised heating proxy at 3,396,858.06 kWh/yr compared to Coolock Swimming Pool's 854,514.86 kWh/yr.

### Evidence
- SRC_cbb06cd08102 | Building=Coolock Swimming Pool (line 33), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Coolock Swimming Pool 2025: D1, 782 m², heat 1092.73, elec 403.72

## b7a8ef8c-d345-4244-a4ec-52efaa54875c

There are 2231 OsmRoad node records tagged with street_lamp in the provided extract.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmRoad, osm_type=node, properties_json osm_highway=street_lamp | 2231 OsmRoad node records tagged highway=street_lamp

## b8a01e53-6f3e-44ad-a93b-2a4d2cc118ac

For detached homes, the 2024 gas-sample mean in Scotland (16,615.5 kWh) is 1,319.6 kWh higher than in England and Wales (15,295.8 kWh), representing an 8.63% increase.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells O27, B27 | England and Wales 2024 Detached mean gas 15,295.8 kWh

## b97306eb-848e-4d28-8ead-6160374d8654

No, the provided FACTS do not contain the specific departure time of 08:57:30 or the calculated latest start time of 08:51:30 required to answer the question.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN1_vic:rail:FGS_DP1_escalator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN1 -> 10920 legs total 90 s

## b9f0f184-8568-4b98-96f7-ae0bb4133841

173 DCC records qualify under the Poor-and-tall screening rule, and all 173 of those records have nonblank Street text.

### Evidence
- SRC_a9426f7d7b10 | Condition = "Poor (Low Vitality/Extensive Defects)" AND Height in 15 to 20m, 20 to 25m, Over 25m AND Species != "Suitable Planting Location" | 173 records meet the Poor-and-tall screen

## b9fe0353-11c1-47a9-a134-234665887141

No, the authorisation to replace the label "18-5" with "18.5" is not valid because the source label "18-5" is explicitly marked as invalid and remains unrepaired, whereas the geometry is a separate computed value that does not override the unrepaired source label.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #166579 AR_Ruum of IfcSpace #166558 '23-2', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 23-2: area label '18-5', flat '23'

## bacc0272-b174-4cc6-ad62-08abaa7fda46

For January 2024, GRDF gives a raw network consumption of 40,429 GWh and a climate-corrected consumption of 40,524 GWh, with an adjustment of +94 GWh, which represents 0.23% of the raw figure.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, mois_annee=2024-01-01, columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf, version | January 2024: raw 40429, corrected 40524, correction 94 GWh

## bb5eeaf3-55f9-4b62-b936-75e6a5038536

The best feasible subset is MT_200 only, which saves 1,120.99 kWh for €6,000, as any other combination either exceeds the €9,000 budget or results in lower total savings.

### Evidence
- SRC_c895480d4a54 | column MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_200 2012-01-16: energy 18,683.09 kWh (sum of kW values / 4)

## bc3e5a83-1ea9-47b2-991e-bcc8f35baec7

The index directs Tombstone Gas Works to sheet 1 and Pioneer Livery to sheet 2. Only the supplied detail sheets 1 and 2 are available for inspection.

### Evidence
- SRC_6bc0da1d4d44 | sentence 2 | only sheets 1 and 2 supplied

## bc6e84f3-a200-4941-ac1c-dbe9ed99f502

The actual 2024 gas-sample total for all dwellings is 18,942,019, which is the sum of 'All houses' (16,492,207) and 'All flats' (2,449,812). The 'All houses' subtotal includes 3,252,382 detached homes, while the 'All flats' subtotal includes 447,173 converted flats and 2,002,639 purpose-built flats. Adding every property-type column including the subtotals gives 37,884,038, which double-counts the subtotals because they are already sums of the detailed columns.

### Evidence
- SRC_7b50b79b250d | sheet Table_5, cells B27, L27 | 2024 gas sample counts by property type; all dwellings 18,942,019

## bd0240c9-3ad6-43ff-9f1a-4c7002ef6984

No, the value 20 is not the corridor's recorded area; it is an example value from the requirements workbook illustrating the NetFloorArea measure, whereas the recorded area for Space 119 is 63.80 m² as defined in the IFC model. The inventory question is answered by the IFC export, not the requirements workbook. The IFC model shows Space 119 has a geometric footprint of 63.84 m², while the IFC property label 120_Pindala specifies 63.80 m².

### Evidence
- SRC_2b362a842800 | sheet AR_Ruum, cell F12 (column F header 'Näide') | 120_Pindala example value 20

## bdc783c6-9203-4428-ba01-614ebe7c1070

The tabulated Y1 is larger than Y2 in 100 of the 768 configurations, which represents 13.02% of the sample table.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 59, 67, 68, 103, 107, 115, 116, 156, 164, 165, 205, 210 and 88 more, columns I:J | Y1 > Y2 in 100 of 768 rows

## be0c72a6-b65e-4aec-a8ff-9b5ef952b983

The difference arises because 7 records in the 'Strassenbaum' category have a status of 'Strassenbaum (A)', which does not match the exact status field 'Strassenbaum', causing them to be excluded from the status count while remaining in the category count.

### Evidence
- SRC_6d18ee871a91 | properties.kategorie='Strassenbaum' cross-tabulated with properties.status | status values inside kategorie Strassenbaum: Strassenbaum 23257, Stra…

## be1abd2b-7e8a-4f34-8381-76c377303cd5

The marker-to-marker distance is 360.38 m and the shortest gap between the supplied building geometries is 242.06 m.

### Evidence
- SRC_c49f7085fa41 | [rnb_id=CG81TDJ17AXG].point and [rnb_id=F4MYKX9KMHRT].point | marker distance 360.38 m

## be4f604e-7c6a-44d9-ab57-cfe0c00a2139

The new certificate file is nearly twice as long as the previous one, but it lists 42 buildings in 2025 compared to 22 in 2022 and 2023. Only 22 buildings appear in all three years, while 20 new entries were added in 2025. These extra entries are not newly built council properties because they carry a Previous Rating or are blank, indicating they are not new.

### Evidence
- SRC_7001d790487c | data rows (lines 2-23), column Building | 22 buildings listed

## be6ebdd8-6ead-40ef-a2de-415c6f01b082

No, a missing fare file does not mean the journey is free; the feed is simply silent on price, and the cost cannot be determined from the available archives.

### Evidence
- SRC_625739440a7f | archive member list | 7 members; fare files: none

## befcb93c-26b2-4cb2-8604-9507f2a926ec

No, instant 2 does not refer to the same thing in both files; in day.csv it is the date 2011-01-02, while in hour.csv it is the date 2011-01-01 and hour label 1. The Readme states that instant is a record index, so joining daily and hourly tables on it is not possible.

### Evidence
- SRC_7824dbf4af25 | instant=2 | dteday 2011-01-02

## bf42399c-4af5-4083-ab2a-ea48d71b9925

The journey departing TERMINAL ONE at 07:30 via NILAI SENTRAL, arriving KLIA2 at 08:45, works under the transfer rule.

### Evidence
- SRC_625739440a7f | stop_times.txt, trip_id=R1705007_T4, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 07:30 TERMINAL ONE, arr 08:15 NILAI SENTRAL

## bf4885d2-a29b-44d3-841f-c0b69a775fc2

The OSM object linked to Lautatarhankatu 10 is shared, not exclusive, with 3 distinct CityGML Building records pointing to it.

### Evidence
- SRC_022c9f4ad7d0 | table edges, relationship_type=ENRICHED_BY, end_node_id of osm:relation/4126 | 3 ENRICHED_BY edges from 3 distinct Building records

## bfd1e592-4607-42fb-8fe7-86e550aea120

The sum for spaces aggregated by 1.korrus is 861.40 m².

### Evidence
- SRC_9d189c949620 | IfcBuildingStorey #7340 '1.korrus' aggregated IfcSpace, AR_Ruum.120_Pindala | 50 spaces, 48 valid labels, sum 861.40 m²

## bfdf71bf-e4e9-48f4-bc0d-b2baa5e75dd7

No, the shared address 59 Rue de la Drève is not enough to merge the two RNB buildings (IDs 9WPKDNWAN51G and SDDFJ7GK1S2X) because the shortest gap between them is 16.64 meters and their footprints do not overlap. The address ID 59350_9427_00059 is linked to both buildings, but merging requires geometric evidence, not just a shared address link.

### Evidence
- SRC_c49f7085fa41 | addresses[id=59350_9427_00059] in [rnb_id=9WPKDNWAN51G], [rnb_id=SDDFJ7GK1S2X] | 59350_9427_00059 (59 Rue de la Drève) linked to 9WPKDNWAN51G, SDDFJ7G…

## bfeed801-877e-4950-bc4e-49009bb9be09

There are 36,042 total trip IDs in the file, but only 2,746 are active on 4 November 2026. The full-file count cannot stand in for that day as it is 13.1 times larger because it pools all weekdays and service windows.

### Evidence
- SRC_26d049dc8687 | all data rows, column trip_id | 36,042 rows; 36,042 distinct trip_id

## c13d0d1b-150b-42cb-9cbe-e496116e36f3

The closest park tree is 00008100_00229d31 and the closest street tree is 00008100_0015058f, with a planar centre-to-centre distance of 6.72 m.

### Evidence
- SRC_05a9394d05c7 | wfs:member gml:id=anlagenbaeume.00008100_00229d31, gml:pos and kronedurch | park 00008100_00229d31 kronedurch 3.5

## c14dc2ce-17ad-44b0-94ef-83719e204a98

The old range includes 16 calendar years (2005-2020) and the new range includes 19 calendar years (2005-2023), making the new range 18.75% longer than the old range.

### Evidence
- SRC_bcf6d961527d | PDF page 15 (printed p. 13), Table 2, row Solar radiation (satellite) | CMSAF SARAH-2 2005-2020 -> CMSAF SARAH-3 2005-2023

## c179c7e1-a7fd-4925-a2ef-73b5065b96c4

The 2025 file corresponds to a snapshot with a Valid Until date of 31 May 2026, meaning the certificate year itself is not the expiry date.

### Evidence
- SRC_cbb06cd08102 | column Valid Until (all rows) | Valid Until = 46173

## c1c9e15a-af5b-4305-8df0-86bf5af010a1

The two company-specific main sizes shown on Fremont Street in Sheet 2 are 0 inches (Huachuca Water Co.) and None inches (City Water Works Co.). This is not necessarily inconsistent with the supply note because the note describes the Huachuca Water Co.'s system, while the City Water Works Co.'s pipes are described as domestic supply for family use only.

### Evidence
- SRC_cd7894632d0a | sheet 2, pipe label on the north side of Fremont Street, pixels (2499, 2689, 3081, 2745) | 'None.W.Co.' main, 0 inch

## c249ed1f-b670-43f2-8f39-99509c9e9d5c

The workbook file contains a value of 6.366, while the CSV file contains 6.370, resulting in a difference of -0.004.

### Evidence
- SRC_a08b15340994 | line 32 (record matched on X1..X8), column Y1 | Y1 = 6.37

## c27d5b4e-15a5-4f89-a257-460146c89d4e

There were 67 bus stops equipped with information displays, and none of those displays offered audible announcements.

### Evidence
- SRC_4007ccef1d66 | page 15, section 'Non-critical Requirements' | Sixty-seven bus stops (15.55%) are equipped with bus information disp…

## c2c73306-bc32-4e93-b46f-b7e36c191a17

The land-cover slide should say 2021, not 2022, because the TIFF files were created in October 2022 but their reference period is 2021-01-01 to 2021-12-31.

### Evidence
- SRC_1c7414e9a264 | TIFF tags creation_time, time_start, time_end | created 2022-10-21; reference 2021-01-01 to 2021-12-31

## c3724348-95af-4eba-95ba-0859f965c6fe

No, the raw x/y values cannot be used directly on a longitude/latitude map because they are projected State Plane feet coordinates (NAD83/US survey), not geographic degrees. You must reproject them to geographic degrees using the source coordinate reference system (EPSG:6597) before plotting. The x and y values range from 1,264,500 to 1,268,999 and 220,500 to 224,999 respectively, while elevations range from -732.61 to 848.75 ftUS. The source data is stored in US survey feet, where 1 foot equals 0.3048006096 meters, not 0.3048 meters.

### Evidence
- SRC_43a81f2c544c | public header block (scale factors, min/max X Y Z) and WKT VLR units | scale 0.01; X/Y/Z in US survey foot

## c402917d-9505-4a3a-83ed-84ac954bbc67

58.46% of Cape Town's mapped area is vegetated, excluding cropland (farms), which equals 1,429.8 km². Including cropland, the total vegetated area reaches 76.37% or 1,867.9 km². This data comes from the 2021 City of Cape Town map, where 1,429.8 km² of 2,445.7 km² is classified as tree cover, shrubland, or grassland. The remaining 438.0 km² is cropland, which is excluded from the initial vegetated count.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10, 20, 30, 40, 90 | vegetated classes 1,867.9 km², of which cropland 438.0 km²

## c40b8c03-8bb6-4e5a-bc52-ae6deffd25e3

The data is contained in the Φύλλο1 worksheet, which has 768 nonempty samples and 10 data columns.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, header A1:J1 and data A2:J769 | 768 samples x 10 columns

## c487c2b9-d057-43a2-b573-9a5d10ecdbd8

No, the ID value "0.00E+00" appears in 110 rows, which are distinct records representing different species and buildings, not a single confirmed tree.

### Evidence
- SRC_a9426f7d7b10 | ID = "0.00E+00" (exact string) | 110 records

## c55d7801-50a3-4aa7-b6ff-13dff7112ce8

The Inspection corridor has the highest share of raw differences >= 6 m at 29.02%, with a qualifying area of 3,752.50 m². The North quay study has the second-highest share at 24.17% with a qualifying area of 19,654.38 m². The Eastern blocks study follows with 16.85% and a qualifying area of 15,779.44 m². The Harbour-crossing study has 1.10% with a qualifying area of 1,302.19 m². The Southern jetty study has 0.83% with a qualifying area of 718.13 m². The Northern pocket study has 0.74% with a qualifying area of 218.19 m².

### Evidence
- SRC_157f7bbe36d1 | feature id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c (properties.name=Inspection corridor) | Inspection corridor polygon geometry, EPSG:27700

## c57af44e-18cd-4844-9038-d12e8f0d59b7

No, the published percentage for maximum kVA in 1978/1979 is 4.23%, but it cannot be independently reconstructed from a preceding peak record because the workbook has no earlier period row.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells C2 and A2 | 1978/1979 published kVA growth 4.23%; first row

## c63a9596-b88e-4245-a1f6-2d3b2584091d

No, you cannot use pflanzjahr to report each Irchel tree's biological age in 2026 because pflanzjahr is a planting year, not a germination date, and filling missing years with zero would invent values.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr

## c667a09c-d10d-4801-a2e3-090bb9ede5ae

The combined loss percentage is 7.93%, which is 0.01 percentage points higher than the simple average of 7.92%.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells F38:F42 and D38:D42 | purchased and sold kWh, 2014/2015-2018/2019

## c68a97aa-1c55-4087-96de-99371ab0f789

The percentage is 49.02%, and 130 firms were outside the information-recipient group.

### Evidence
- SRC_78771532494d | excerpt p.24 (original p.25, printed p.22) | 125 of 255 firms received app information

## c6ae47a0-ce41-492d-9cbf-1cfb0b135d6d

The geometric area for room 3-1 is 25.25 m², while the reported custom-area label is 25.20 m², a difference of 0.05 m².

### Evidence
- SRC_9d189c949620 | IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'

## c718ec3d-c8eb-4404-86c9-769685523323

For a 41.2 m² wall, the window-to-wall ratio of 30% yields 12.36 m² of glazed area, while the ratio of 50% yields 20.60 m², resulting in an increase of 8.24 m².

### Evidence
- SRC_e962e3fc4df4 | line 3, column Window_to_Wall_Ratio | Window_to_Wall_Ratio = 30 (%)

## c7c8644a-ae35-4816-99fd-6caeb29b1b22

No, the survey was not flown on 22 November 2019; the LAZ header date 2019-11-22 is the file creation date, while the actual flight occurred between 7 June and 21 September 2019.

### Evidence
- SRC_f0fbee606ae6 | LAS header File Creation Day of Year / Year | file creation date 2019-11-22

## c86fc038-81d4-468f-8a56-9febb3f4d6fc

No, we should not delete it because the object has a valid amenity (bicycle parking) and a capacity of 20, and the reason for the match failure is that it does not contain a CityGML building, not that it is absent.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/14189463, properties_json (osm_* and other_tags) | tags amenity=bicycle_parking, bicycle_parking=stands, capacity=20, co…

## c885caff-f37f-4e74-9ae8-e54d6fe7294b

The decoded coordinates provide an enclosed volume of 582.1 m³ for the complete closed LoD 2.2 solid.

### Evidence
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid (25 faces), decoded vertices | closed-solid volume 582.1 m³

## c8c2bd93-289e-4b8e-a207-670343edb75c

No, the supplied 2025 collision file cannot be presented as all road incidents across the UK, including Northern Ireland and damage-only crashes. The FACTS indicate that the data represents only 101,525 personal-injury road collisions reported to the police in Great Britain, explicitly excluding Northern Ireland and damage-only crashes. This dataset is not an all-incidents census and does not include every road incident.

### Evidence
- SRC_e2c1af58e0f2 | all rows (collision_index; police_force) | 101,525 collisions, 101,525 distinct IDs, 44 forces

## c937a180-04c7-4688-99ae-5893afa8fe8e

No, there are 0 complete Latitude/Longitude pairs and 7,679 complete Coord_X/Coord_Y pairs. The map remains empty because the data uses projected coordinates (NAD83 MTM zone 8) rather than WGS 84 latitude/longitude, which are separate fields. While the coordinates can be mapped after reprojection, the current dataset lacks the necessary WGS 84 values.

### Evidence
- SRC_38ac8a9325e9 | page 2, fields Coord_X and Coord_Y, Projection | Projection : Québec Modified Transverse Mercator (NAD83) – Québec MTM…

## cb6085a2-4b85-4a7a-aef3-980c635972e8

The area labelled Tree cover in eThekwini is 949.79 km², which represents 46.46% of the valid mapped area.

### Evidence
- SRC_a062e48f5968 | band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 10 | Tree cover (10): 12,757,918 cells, 949.79 km²

## cba0c12d-9d72-4340-bbbb-0791999a7ef0

No, the empty min_transfer_time does not declare a zero-second walking transfer for every connection at Flinders Street because the specific record in question is a trip-specific in-seat continuation (transfer_type 4) rather than a walking transfer, and the source notes state that empty numeric fields are not zero.

### Evidence
- SRC_98d8b66003b6 | from_trip_id=02-ALM--73-T5-2212, to_trip_id=02-BEG--73-T5-3613 | transfer_type=4; min_transfer_time blank

## cc0f0c5f-c5de-4013-9484-06776912fa48

Yes, the mean of the reported MT_162 power values for 16 January 2012 is 391.34 kW.

### Evidence
- SRC_c895480d4a54 | column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10…

## cd09af7f-4610-459d-9c99-324121cba342

No, DHP is not the height of the tree; it is the diameter of the trunk measured at 1.4 m above the ground level.

### Evidence
- SRC_38ac8a9325e9 | page 2, Dictionnaire des données, field DHP | DHP: Mesure du Diamètre du tronc d’un arbre à la Hauteur de la Poitri…

## cd0ab38e-7bf4-4b2b-87c2-1e4c4392ed4f

The mean EUI for Renewable_Energy_Usage=No is 266.23 kWh/(m2*year), and for Yes it is 186.68 kWh/(m2*year), resulting in an absolute difference of 79.55 kWh/(m2*year). This comparison does not isolate the causal effect of installing renewables because the two groups differ in other inputs such as Building Orientation, Roof Insulation, Wall Insulation, and Domestic Hot Water Usage.

### Evidence
- SRC_e962e3fc4df4 | columns Renewable_Energy_Usage, Energy_Use_Intensity, filter Weather_File = Historical, lines 2-812,637 | No: n=160,446, mean 266.23; Yes: n=248,224, mean 186.68

## cd37a3a8-824a-4e72-8d72-7c329b68a6e6

Each independent hose cart would receive 500.00 feet (152.400 metres) of hose.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes

## cd9a942f-200a-401b-b758-1199c1f0159f

No, the notes do not state that 96 readings per day is literally true for every date label in the file, including the endpoints. The FACTS indicate that 1460 of 1462 date labels have exactly 96 rows, with exceptions for 2011-01-01 (95 rows) and 2015-01-01 (1 row). Additionally, the file starts at 2011-01-01 00:15:00 and ends with 2015-01-01 00:00:00, meaning the first and last labels do not correspond to a full 24-hour period or a complete day of 96 intervals.

### Evidence
- SRC_c895480d4a54 | column timestamp, rows grouped by date label | 1460 of 1462 date labels have 96 rows

## cdfaa432-cabe-4caa-b8ae-76bc16a9ef19

There are 13 total location records within 100 metres of Flagstaff platform 1, 5 of which are stop/platform-coded, and 1 station key remains after collapsing those stop/platform rows by parent_station.

### Evidence
- SRC_9d999a4195e2 | stop_lat/stop_lon of all rows within 100 m of stop_id=10920 | 13 records within 100 m; 5 stop/platform; 1 station keys

## ce6bdea1-87d3-4dc1-a773-3396a8583816

974 cells have both teaching-grid values, and 7.50% of those (974 of 12,985) have a maximum eligible Z minus minimum class-2 Z difference of at least 30 US survey feet.

### Evidence
- SRC_ab27302fdbf5 | band 1, all 452 x 452 cells (NaN = no value) | maximum eligible Z per cell, ftUS

## cea935a4-3a8d-44ad-b69e-ab35ab12b091

No, the supplied catalogue variable definitions do not establish that Y1 and Y2 are annual kWh per square metre. The Metadata.json file lists the units for Y1 and Y2 as null, and the SourceGuide text states that no compass legend or physical energy/area unit is provided. The catalogue does not establish kWh per square metre per year (or any other unit).

### Evidence
- SRC_584fe4da9221 | data.variables[*].units | units null for X1, X2, X3, X4, X5, X6, X7, X8, Y1, Y2

## cee8c4bd-44aa-43ca-8532-9a12d44e760b

The service that remains is UY (Mon, 20261113-20261231) with 1,992 trips.

### Evidence
- SRC_26d049dc8687 | service_id in ['UY'] | 1,992 trips active on 20261228

## cefa5fad-9554-4632-8649-9349c1359585

The markers for the buildings linked to 59 Rue de la Drève are 23.79 meters apart, and their supplied footprints do not overlap with an area of 0.00 m².

### Evidence
- SRC_c49f7085fa41 | addresses[id=59350_9427_00059] in [rnb_id=9WPKDNWAN51G], [rnb_id=SDDFJ7GK1S2X] | 59350_9427_00059 (59 Rue de la Drève) linked to 9WPKDNWAN51G, SDDFJ7G…

## cf900a74-9cb5-4fb4-86ef-812b8c1f32fc

The native GeoJSON coordinates use the ETRS89 / UTM zone 33N projection (EPSG:25833) and require transformation to WGS84 (EPSG:4326) for plotting. For tree 00008100_0014f10e, the coordinates are 13.407758, 52.521232.

### Evidence
- SRC_532eef0afda1 | features[id=anlagenbaeume.00008100_0014f10e].geometry.coordinates | 00008100_0014f10e: [391969.38079996, 5820205.05289967]

## d04f0ac0-82ea-4bff-9434-c49fe2572435

No, the office building was not completed in 2016; the recorded completion date is 2002-05-23.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: valmistunut, creation_date, integration_date, rakennuksen_tila | valmistunut=2002-05-23, creation_date=2016-05-23, integration_date=20…

## d05d2011-49c7-4da1-8e38-6276bd84fdfb

The counties that join the list are Samburu, Mandera, and West Pokot, bringing the total to 11 counties.

### Evidence
- SRC_4a8d9f329087 | page 12, section 'Results' | 8 counties >2 h, vehicle only

## d1fcb9ea-5f9e-4d45-bd19-5fbc4314e86d

No, you cannot simply count every cell in the rectangle for the municipal total because the rectangle overstates the actual municipal total by 54,878,074 cells (3,908.5 km²), which is 159.81% more than the correct count of 34,324,760 cells inside the boundary.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 34,324,760 cells inside boundary vs 89,202,834 in the rectangle

## d223b33d-8094-4d71-b5e2-be018599dc4f

Yes, you can keep only route_type=400, and 17 replacement-bus route records would slip through that filter.

### Evidence
- SRC_e461db035eba | rows with route_short_name=Replacement Bus (route_id suffix -R) | 17 replacement-bus routes, route_type 400

## d27370df-bd30-4577-89ee-eb86fd0487f0

No, there are 0 records where the stored age matches 2026 minus the planting year, and agreement does not provide the actual measurement date because the schema lacks a survey or measurement date field.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, pflanzjahr and standalter | standalter vs 2026 - pflanzjahr

## d28c224c-5098-4b3d-9107-6f960522aa9e

No, the documents do not establish that the physical unit is metres per second; the last hourly row value is 8.9981 (9.00), but the metadata explicitly states the units are null.

### Evidence
- SRC_486d9b9703eb | section Dataset characteristics, field windspeed | windspeed: Normalized wind speed. The values are divided to 67 (max)

## d2df0ea3-2a39-4e34-b892-ca54cdd0a6ff

No, the service does not report twice as many trees. The 3D feature count of 300,258 is exactly double the inventory point count of 150,129, but this ratio reflects that each tree is modelled as two parts (trunk and crown), not that the number of trees has doubled. The supplied view holds only 'Stamm' because it is a bounded native request, not the full service. tree-parts-count.xml is a publisher hits response, not a computed tree census.

### Evidence
- SRC_48dbc4d94819 | wfs:FeatureCollection@numberOfFeatures | service hits count numberOfFeatures=300258 (bauminventar_3d)

## d3f45957-5a8b-4fbe-a92d-c04cee8629ac

February 2024 has the biggest published climate correction in magnitude, with a signed figure of +7,792 GWh.

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, mois_annee=2024-02-01, columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf | February 2024: correction +7,792 GWh (raw 27,993, corrected 35,785)

## d400e19a-95e2-4bb3-9b56-f1ab53b17d94

The 10 km distance falls inside the stated 25 km coastal extension, while the 30 km distance falls outside it.

### Evidence
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence '— Data availability is extended to cover ...' | 5.3 data availability extended 25 km outside the coastline

## d52e8a63-fdd4-458c-b672-162f4b3f2b4b

Yes, the two fields retain different numbers of DLR rows, with Height > 0 keeping 16,139 rows and Act_height > 0 keeping 15,876 rows (a difference of 263).

### Evidence
- SRC_3670aa7c7878 | Height > 0; Act_height > 0 | Height>0 16139; Act_height>0 15876

## d63c8f87-d07d-4ab4-b7e5-b04cddfe938f

79.98%

### Evidence
- SRC_5150452c4fae | features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²

## d649ef35-58ef-4115-b2e7-40e86462cf5d

No, only 395 fid values occur in both files, but those matches do not identify the same trees because the two GeoPackage layers share 0 gisids, meaning a fid-only join pairs 395 different trees.

### Evidence
- SRC_9ca54b6f58c8 | table strassenbaeume, columns fid and gisid | fid 1..395 (395 rows)

## d649ff0a-ec75-45ff-9289-47d00b2f7c4c

No, you cannot display the 2019 and 2024 gas figures with the same long decimal precision because the publication rounds consumption values up to 2019 to the nearest 100 kWh, whereas 2024 values are provided with full decimal precision. The publication uses a specific rounding rule where values up to 2019 are rounded to the nearest 100 kWh, while 2024 values are provided with full decimal precision. This difference in precision means that displaying both years with the same long decimal precision would imply false precision for the rounded years. The publication changed its rounding rule in 2020, after which consumption values are provided unrounded.

### Evidence
- SRC_7b50b79b250d | sheet Cover sheet, cell A25 | Consumption values are provided in kWh. Consumption values up to 2019…

## d786546b-73ee-4896-a77c-05cfed583358

The OsmVegetation inventory contains 1264 records, but only 0 of these are individual trees because the natural=tree tag is not present in the OsmVegetation records; the 5161 individual trees are mapped under the OsmFurniture label instead.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, labels_json contains exact label OsmVegetation, grouped by properties_json.osm_type | 1264 OsmVegetation records: way 1246, relation 18

## d808f079-7d42-4e95-ba5e-810bbf1ee935

For the 2018/2019 period, 714.83 GWh of purchased energy was not sold, representing a loss of 6.48% of total energy purchased.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells F42, D42 and H42 | 2018/2019: purchased, sold, published loss 6.48%

## d8839dcf-cf61-4820-9ad6-b87c0b1d816e

No, the value 158,006362672322 is not a six-figure load; it represents 158.01 kW, which is a three-figure number. The field measuring is MT_162, defined as the average power over a 15-minute interval. This value is derived from the CSV file where the decimal comma indicates the unit is kilowatts. The timestamp for this measurement is 2011-01-01 00:15:00.

### Evidence
- SRC_c895480d4a54 | column MT_162, timestamp 2011-01-01 00:15:00 (line 2) | MT_162 = 158,006362672322 (decimal comma) = 158.006363 kW

## d8a4bdae-c519-464c-a460-d65218c68567

The pass is the approach pavement (1.60 m) and the step-free crossing (90.00 m), while the shelter entrance (0.85 m) fails the criteria.

### Evidence
- SRC_4007ccef1d66 | page 10, section 'Critical requirements' | CA.4: at least 1.50 m

## d91eaaf6-a65d-4245-a5eb-92e0f1b0bdde

The ground covered by at least one circle is 570.88 m².

### Evidence
- SRC_05a9394d05c7 | gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)

## d9a580f4-d7dd-480e-b48c-c941165ef1cf

No, the consolidated CSV files do not contain actual borough codes for LaSalle (code 13) or Saint-Laurent (code 27), even though the old coverage table marks them as included. The current.csv file shows 0 rows for ARROND = 13 and ARROND_NOM = 'LaSalle', and 0 rows for ARROND = 27 and ARROND_NOM = 'Saint-Laurent'. While dictionary.pdf lists these boroughs, the data files show no records for them.

### Evidence
- SRC_0de361fa3c73 | column ARROND = 27 / ARROND_NOM = Saint-Laurent | 0 rows with ARROND 27

## da72f4f8-abdc-4e6a-9c30-c346b7f60e41

The North quay study has 19,654.38 m² (24.17%) of selected raster support with a raw height difference of at least 6 m.

### Evidence
- SRC_6341327af7f5 | band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | North quay study: 314,470 of 1,300,914 selected pixels >= 6 m

## da7eabdb-9533-4cca-8234-a28f4f4997bf

No, you cannot label these grids as official USGS terrain or surface products, nor can their difference be used as an individual-tree height inventory. The FACTS confirm that the files are explicitly labeled as "Organiser teaching aggregate, not an official USGS DEM/DSM" with "interpolation = none," and the SOURCE NOTES state that no individual trees were segmented. These grids only cover 6.36% of the grid, so a difference exists for only 12,985 of 204,304 cells. The difference represents the height of the highest eligible return (which may be a building, bridge, water, or vegetation) minus the lowest ground return, not individual tree heights.

### Evidence
- SRC_ab27302fdbf5 | GeoTIFF metadata tags (derivative, interpolation) | derivative: Organiser teaching aggregate, not an official USGS DEM/DS…

## dab8e25e-5ac1-4d8a-9c83-cce908ed0339

The nearest other register entry is WD-10650, located 4.93 meters away.

### Evidence
- SRC_6d18ee871a91 | properties.baumnummer=WD-10650 (feature baumkataster_baumstandorte.29112) | nearest other record, 4.93 m away

## dbfb57b5-9b07-4db2-a74f-782ef565445e

The minimum Z coordinate is 14.30 m, the maximum Z coordinate is 17.30 m, and the vertical span is 3.00 m. The room 3-1's body has a horizontal footprint area of 25.25 m² and a bounding rectangle of 6.83 m x 6.85 m.

### Evidence
- SRC_9d189c949620 | IfcSpace #10599 Name='3-1' (GlobalId 2ca_7fVdg1tnEoP7lRg$Lz), Body representation (IfcFacetedBrep), world coordinates | footprint 25.25 m², Z 14.30-17.30 m

## dc0d0f68-8574-4db3-8abc-3d00abe65431

No, you cannot treat either entry as a promise that both sides of the street are shown there. The asterisk indicates that only one side of the street is depicted on the sheet, and the provided packet does not include sheet 3, which would be required to see the other side.

### Evidence
- SRC_78ae4e9d8616 | sheet 1, INDEX, entry 'Fourth' | Fourth: sheet 2 and *3

## dd3d19ec-456f-441c-b097-b428b9d82180

There are 1029 DCC records with no Height value, which represents 6.45% of all records.

### Evidence
- SRC_a9426f7d7b10 | Height is null | 1029 of 15962 records have no Height value

## dddf2c7b-42f8-4e51-86ea-b083553083a8

We can use 14,933 records with a height band, but the lower-edge mean is 8.98 m. The same bands do not provide a finite upper bound or an exact observed mean because the "Over 25m" category is open-ended.

### Evidence
- SRC_a9426f7d7b10 | Height (non-null bands) | 14933 records with a band; lower-edge mean 8.98 m

## de08df4b-65a6-42ac-a35f-55b7b7cae391

Among the 57 green-space users, 37 (64.91%) said they went at least once a week.

### Evidence
- SRC_f2859e17ab7b | page 8, Table 3, block 'Frequency of green space use' | Frequency of green space use (n = 57): Daily 8, 1x/Week 14, 2-3x/Week…

## de16b9dc-cf59-4338-9a34-6a763a01d802

The single whole-number count consistent with both percentages is 297, with denominators of 431 and 405.

### Evidence
- SRC_4007ccef1d66 | page 9, section 'Results' | Of these, 26 lacked any form of identification, such as shelters, sig…

## deb66739-7394-48be-8abe-3f1b1c262f55

No, the maximum kVA was not exactly unchanged; the value decreased by 62 kVA from 1,585,122 kVA in 1996/1997 to 1,585,060 kVA in 1997/1998.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells B20, B21 and C21 | max kVA 1996/1997 1,585,122, 1997/1998 1,585,060; growth cell 0.0

## ded0a7ba-148b-419e-92e7-e599850b1da1

The building should be described as a seven-storey structure because the OSM enrichment value is 7, whereas the CityGML attribute is 6.0.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: kerroksia, osm_building_levels | kerroksia=6.0, osm_building_levels=7

## df8a0d48-bb57-404e-9085-c1d51c255fac

We have 1,233 distinct registered trees, consisting of 838 park trees and 395 street trees.

### Evidence
- SRC_05a9394d05c7 | @numberReturned and wfs:member gisid | 838 anlagenbaeume features

## e09a874e-c818-4cb0-943d-6c846c52a218

No, the 2030 weather cases do not represent metered data from that year; they are hypothetical simulation scenarios. The Historical cases contain 408,670 rows, while the 2030 cases contain 403,966 rows.

### Evidence
- SRC_e962e3fc4df4 | column Weather_File (B), lines 2-812,637 | Historical: 408,670 rows; 2030: 403,966 rows

## e0f35594-ee5d-485d-af88-bfa9d10ac27a

The 36-second return understates the correct modelled return by 126 seconds.

### Evidence
- SRC_4777e72e4288 | pathway_id 11229_vic:rail:BON_EN3_walkway_0 | 11229 -> vic:rail:BON_EN3 legs total 36 s

## e107d082-c482-4299-b54b-fccd7273f6ba

There are 41 populated period records, with the first label being 1978/1979 and the last label being 2018/2019.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells A2 and A42 | period labels 1978/1979 (row 2) to 2018/2019 (row 42)

## e14504f8-a74a-416f-92a4-11452a9b7ae4

The paper's method gives an NDVI of 0.400 for the hypothetical pixel using Landsat 8 bands 5 and 4. No, you cannot use the same band numbers (5 and 4) for a Landsat 7 image because the paper explicitly states that for Landsat 7, the NIR range is band 4 and the red range is band 3.

### Evidence
- SRC_f2859e17ab7b | page 5, section 'Generation of Normalized Difference Vegetation Index (NDVI) maps' | L7 NIR=b4 red=b3; L8 NIR=b5 red=b4

## e19d4f2f-f0bc-40c2-a14d-536a6180af31

The 2011 column has 4 populated months (March, April, May, June) with a sum of 1,760,368, while the 2010 column has 12 populated months with a sum of 5,785,469. Because the 2011 column is a partial year, its sum cannot be reported as a full-year reduction against 2010; only the same months can be compared.

### Evidence
- SRC_1ca120860499 | column 2011, rows January-December (lines 2-13) | 2011: 4 populated months, sum 1,760,368

## e1ade73c-f653-4521-9d30-ae5749ab6a93

No, the change in the heating-plus-electricity proxy from 2022 to 2025 (a decrease of 778,012.48 kWh/yr or -6.27%) cannot be used to demonstrate a retrofit saving because the certificate snapshots only show changes in reported energy intensities and do not record any actual works, interventions, or measured energy savings.

### Evidence
- SRC_7001d790487c | Building=Civic Offices (line 2), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Civic Offices 2022: E1, 40,862 m², heat 92.67, elec 210.94

## e321b7aa-0731-4147-a121-e851c3f1ed78

No, the supplied DCC rows do not have a per-record observation date that would confirm their condition in November 2026, and the portal's file-update date of 2024-04-30 cannot stand in for that.

### Evidence
- SRC_9478c20ac637 | result.issued, result.metadata_modified, result['Date Range'], resources[0].last_modified | issued 2024-04-30; Date Range 2024

## e356b57c-4639-449c-a732-ed80bd5cb6c8

The non-crop vegetation area is 320.0 km², representing 13.3% of the total mapped area.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10, 20, 90, 95, 100 | group of 5 classes: 10,218,413 cells, 728.4 km²

## e386822f-1c08-4bb0-b126-f212ba20aa83

No, the point-record density of 24.05 records per m² does not prove the publisher's nominal 16 ppm specification is wrong because the publisher's figure represents the nominal capture specification for the entire survey, and a single tile's record count includes multiple returns, noise records, and overlapping flight strips, so a higher density in one tile is expected.

### Evidence
- SRC_9610497c9efb | result.notes | The point cloud data was captured at 16 points per square metre (ppm)…

## e3e2463b-4ce6-4e60-9577-922d07329f5a

The total measurable footprint area excluding holes is 1.70851 hectares.

### Evidence
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m²

## e4482190-43fb-48bb-9a7b-7d239e295bc4

One teaching-grid cell covers 9.29 m² (9.290341 m²), whereas treating it as 10 m x 10 m would result in an area of 100 m², which is 90.71 m² (976.39%) larger than the actual cell area.

### Evidence
- SRC_ab27302fdbf5 | GeoTIFF transform (pixel size) and CRS unit | cell 10 x 10 in US survey foot

## e49b1535-c05f-4a3f-8406-2cf9f02ebebb

No, the built-up area cannot be used as the available roof area for a solar programme because it includes buildings, roads, and other constructed surfaces rather than roof area, and the files do not contain building footprints, roof geometry, orientation, or shading data. The mapped built-up figure is 7,391,654 cells covering 526.32 km², which represents 21.52% of the valid mapped area.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 50 | Built-up (50): 7,391,654 cells, 526.32 km²

## e55936f2-2a19-4bb9-8b3b-98dd0e9406dd

The January through April 2010 subtotal is 1,888,208, while the January through April 2011 subtotal is 1,760,368, representing a decrease of 127,840 (-6.77%) relative to 2010.

### Evidence
- SRC_1ca120860499 | column 2011, rows January-December (lines 2-13) | 2011: 4 populated months, sum 1,760,368

## e55bfe8f-0e84-4b72-8b15-97cd53d43fd1

No, the label 'Unbekannte Qualität' does not justify treating all register locations as accurately surveyed points because 4,162 records (5.13%) have an unknown quality, meaning their positional accuracy is not known.

### Evidence
- SRC_6d18ee871a91 | properties.genauigkeit='Unbekannte Qualität' | 4,162 records 'Unbekannte Qualität'

## e626d735-baf0-448a-bad5-392285853893

No, the energy sold per reported customer account for 2018/2019 is 13,275.22 kWh per account, but this cannot be presented as average household electricity use because the customer count includes all eThekwini Municipality customers of every type, not just households, and the data files do not provide a residential split.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells D42 and K42 | 2018/2019: sold 10,316,741,850.16 kWh, 777,143 customers

## e634b339-4a59-4f8f-ba04-4cad27abf78b

No, the aligned maps do not show a net movement of cells from Tree cover to Built-up because the 2020 edition (V1.0.0) and 2021 edition (V2.0.0) used different classification algorithms, resulting in a difference of 282 cells (2021 Built-up: 50, 2020 Tree cover: 10) rather than a verified land-cover conversion.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary

## e65bfa59-eb8c-4f35-9f86-dabdbe1c5e08

No, the percentage of CG81TDJ17AXG that lies on parcel 59350000MP0409 is 97.72%, but this does not tell us what percentage of the parcel is built on.

### Evidence
- SRC_73c107c36dd2 | [rnb_id=CG81TDJ17AXG].plots | 4 plots; largest 59350000MP0409 ratio 0.9772

## e6b6f2b8-ab2e-44e1-b565-65613353a331

No, the day_of_week code does not disagree with the actual calendar date across the GB collision file; there are 0 mismatches out of 101,525 records.

### Evidence
- SRC_e2c1af58e0f2 | date and day_of_week (all rows) | 0 mismatches of 101,525

## e6b7d302-4e3e-4d09-b719-61467e4d4a99

Yes, you should start with the current register because it is the active source with a last update date of 30.08.2026, whereas the derived inventory has a datenstand range ending in 2022 and is explicitly stated not to replace the register.

### Evidence
- SRC_a906ac21f742 | result.dateLastUpdated / updateInterval / timeRange | register updated 30.08.2026, woechentlich

## e6c6b765-b2f8-4f8c-98e7-81d848e73596

There are 33 records with a null planting year but a stored age value, and the presence of a stored age does not make the native planting-year field known because the planting year remains null.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, pflanzjahr and standalter null (element absent) | 33 null pflanzjahr, 29 null standalter

## e6e3b713-90db-4343-87a0-9943d2766acc

No, you cannot report the summed area of the 200 features as the city's total canopy cover because the crown drawing's service-wide bounding box does not override its scope, meaning the 200 features represent only a bounded subset of the city rather than the entire city-wide extent. Additionally, the summed area of 18,277.81 m² only covers the 199 valid polygons and does not account for the 1 invalid feature (WD-13735), nor does it include the 81,142 records from the complete register, which are required to calculate the true city-wide total.

### Evidence
- SRC_abecc73b3d4f | all features, planar area in EPSG:2056 | summed area of 200 polygons 18,277.81 m²

## e7c1c500-77ec-47b5-8a13-79633b11c80a

No, the highest value of 848.75 ftUS (258.70 m) is not the height of the tallest building above ground; it is an orthometric elevation above NAVD88, and the record is withheld and unclassified.

### Evidence
- SRC_43a81f2c544c | public header block max Z; point record with max Z (classification, withheld) | max Z 848.75 ftUS, class 1, withheld True

## e8127164-224f-4f19-a3c5-f7d217e87d86

No, the total of 405 households across the five home-green-space type rows does not reconcile with the stated total of 406 households, leaving a gap of 1 unaccounted for response.

### Evidence
- SRC_f2859e17ab7b | page 11, Table 5, block 'Type of green spaces in house' | Type of green spaces in house (n = 406): Trees and flowers 315, Lawns…

## e825044e-8888-4044-a92b-b85bb38df4b5

No, an empty space list for Katus does not prove there is no roof because the file contains 2 IfcRoof elements within the Katus storey, which are separate entities from the IfcSpace children.

### Evidence
- SRC_9d189c949620 | IfcBuildingStorey #339235 'Katus', IfcRelContainedInSpatialStructure | 208 contained elements, 0 IfcSpace

## e84cd432-4729-4742-8034-cc081527d6ff

No, the local tree number standortnr is not enough to identify a record because it repeats across objects, and the technical key documented is gisid. There are 9 park records with the exact value "7", and the native field documented as the technical key is gisid.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, standortnr = '7' | 9 anlagenbaeume records with standortnr '7'

## e8578025-244a-4532-ab70-0562fbc76905

The Metropolitan Police area recorded 1,343 distinct collisions in 2025 involving a bus or coach, which represents 1,361 bus/coach vehicle records.

### Evidence
- SRC_e2c1af58e0f2 | police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025

## e85a4ad9-f6c9-4748-abb1-23c3f0378726

No, zero trees is not a defensible number for a borough comparison because the Anjou borough is not included in the consolidated file; its data is marked as unavailable, making the count unknown rather than zero.

### Evidence
- SRC_802b7f615d88 | row Numéro=10 (Anjou) | non; non; SIGMA; non; données non disponibles

## e92d0290-d7b3-4887-a971-15eba8df3de0

There are 2,045 register records for Uni Irchel, Winterthurerstr. 190, of which 13 have no planting year.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr

## e9b4268e-dc91-4653-b959-256d2f634154

Yes, the two versions are different. Including mapped water results in a tree-cover percentage of 13.08%, while excluding it results in 13.19%, a difference of 0.11 percentage points.

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²

## e9cec25c-ae08-4198-a601-c4dfd9d7c4ac

Yes, the 2024 GRDF roll-up totals 224.95 TWh (raw) and 232.85 TWh (climate-corrected), with a difference of 7.895 TWh (7,895 GWh).

### Evidence
- SRC_2c622d61f6e8 | dataset correction_climatique_grdf, annee=2024 (mois 1-12), columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf | 2024: raw 224,951, corrected 232,846, correction +7,894 GWh

## e9d24cbb-2e8c-409e-b4c7-4d9a94d35a25

You should use scenario 7, which represents a journey consisting of walking, followed by a motorcycle ride, and then a vehicle trip. This scenario is the most pragmatic choice because it combines the three common modes of walking, motorcycle, and vehicular transport used by the majority of Kenyans. The journey begins with walking across areas where no road network exists, followed by a motorcycle ride to a higher-class road, and finally a vehicle trip to town.

### Evidence
- SRC_4a8d9f329087 | page 10, section 'Travel scenarios' | scenario 7 = most pragmatic

## eaa5b884-3b36-418f-bbdc-aee93646a5df

No, those circles do not represent a measured trunk radius; they are a uniform CAD drawing symbol with a fixed radius of 10 cm (0.10 m) per the register metadata, and the model results are not verified present-day physical measurements.

### Evidence
- SRC_a906ac21f742 | result.sszBemerkungen, sentence 'Darstellung des Baumstandortes als Kreis (10cm ...' | Position-symbol layer: the tree location drawn as a circle of fixed r…

## eb209d73-d2fa-4fa5-931e-88af42ce631f

No, the Dataset node's bounding box cannot be used to fit every Building record because only 1 of the 2980 Building envelopes lies fully inside the Dataset bbox, meaning the Dataset bbox does not frame the records.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, label Dataset, properties_json bbox_min_x..bbox_max_z | Dataset bbox x 25497748.5-25497754.549, y 6676278.095-6676286.565

## eb520e72-c648-428a-9d46-975f26d62b66

No, the classification does not support calling these records trees because Class 1 is defined as "Processed, but Unclassified" and contains no vegetation or tree class, meaning it is a residual bin that mixes various non-vegetation objects rather than individual trees. There are 1,123,896 records in this class, which is the total number of returns labeled as trees. The source files confirm that Class 1 is a residual category containing mixed objects like buildings and vehicles, not individual trees.

### Evidence
- SRC_43a81f2c544c | point records, classification = 1, Z field | class 1: 1,123,896 records

## ebc720ee-6186-4357-b812-a8ce8669b930

In 2023, Île-de-France consumed 10.68 MWh per delivery point while Bretagne consumed 7.73 MWh per delivery point, making Île-de-France 38.19% higher than Bretagne.

### Evidence
- SRC_d760112284e3 | dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2023, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2023 Résidentiel: 24,748,592.780 MWh, 2,318,107 points

## ec451de6-5a7c-4394-a169-89cb228e3be0

No, the two crops do not need resampling before a cell-by-cell comparison because the grid check confirms they are already cell-aligned with identical CRS, window coordinates, and cell size. The change in algorithm does not prevent alignment but limits interpretation, as different classification methods can cause map-label differences that do not reflect real land-cover change. Both datasets use the same native pixel selection method (all_touched=False) and cover the identical 8379x10646 window within the Cape Town boundary. Therefore, the 2020 and 2021 editions were made with different algorithms, so observed label differences are due to method rather than actual landscape change.

### Evidence
- SRC_07b71d116ce1 | derivations[key=cape_town_2020].window | col_off 3686, row_off 5655, 8379x10646

## eccb78f2-a4c8-4dba-b1bb-2f7c9c84fe83

The PDF does not settle which pair is correct; the two pairs of figures are 819 million hits and 7.4 million unique visitors (PDF p. 11) versus 963 million hits and 6 million unique visitors (PDF p. 23). The difference is 144 million hits and -1.4 million unique visitors. The 2024 figures are 819 million hits and 7.4 million unique visitors. The 2023 figures are 963 million hits and 6 million unique visitors. The PDF does not provide a reconciliation or erratum to resolve this discrepancy.

### Evidence
- SRC_bcf6d961527d | PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'In 2024, PVGIS has had 819 million ...' | 819 million hits and 7.4 million unique visitors in 2024

## ecf3cf0d-7121-41b7-a3eb-dde09d78a388

No, you cannot use these exact timetables for tomorrow because the weekday flags only apply to the date range from 3 November 2026 to 3 November 2026, and tomorrow is 4 November 2026, which is outside that range.

### Evidence
- SRC_fba9b1d4b960 | paragraph 'Seremban' | historical scheduled snapshots, not real-time predictions

## eda74293-9623-40e7-96b5-631566291e4e

The colleague should check the service day Saturday 7 November 2026 instead of Sunday 8 November 2026, as the trip is active on Saturday 7 November 2026. The trip is active on Saturday 7 November 2026 because its scheduled end-to-end time of 4260 seconds (71 minutes) starts on that day, and arrival times beyond 24:00 extend to the same service day. The trip is active on Saturday 7 November 2026 because its scheduled end-to-end time of 4260 seconds (71 minutes) starts on that day, and arrival times beyond 24:00 extend to the same service day. The trip is active on Saturday 7 November 2026 because its scheduled end-to-end time of 4260 seconds (71 minutes) starts on that day, and arrival times beyond 24:00 extend to the same service day.

### Evidence
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3084, stop_sequence=1, departure_time | first stop 11120 departs 26:38:00

## ee1d88fb-cfcd-4e76-b9c5-5d5468a4b000

The actual minimum is 0.3 and the maximum is 4.5; 30,960 rows fall below 0.45 and 162,061 rows fall above 4.

### Evidence
- SRC_e962e3fc4df4 | column HVAC_Efficiency (K), lines 2-812,637 | min 0.3, max 4.5; 30,960 < 0.45, 162,061 > 4

## ee3dff0a-88d2-4b97-9d5f-da624fd0154a

Within the North quay study, 3,050,313 actual point records were selected, of which 1,152,209 (37.77%) have classification code 2.

### Evidence
- SRC_157f7bbe36d1 | feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700

## ee60e635-6d1b-42d6-a56d-d47a507b2bae

September 15, 2012 had the highest recorded daily demand with 8,714 total rentals, of which 3,160 were casual rentals.

### Evidence
- SRC_7824dbf4af25 | dteday=2012-09-15, columns casual, registered, cnt | cnt 8714, casual 3160, registered 5554

## eedab589-9360-484b-ad87-5480cc248aaf

No, we cannot confidently advertise it as an unrestricted public park because the record lacks an explicit "access" tag, and missing properties are not zero or negative observations, so the absence of access data does not confirm unrestricted public access.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/64489, properties_json (osm_* and other_tags) | tags operator=Korkeasaaren eläintarha, leisure=park, type=multipolygon

## ef3377fa-d65a-4382-adaf-c18ee8247cf2

No, the reported conditions are not the same. Manhole covers and grilles/gratings are reported as flush with pavement at 94.32% of stops, whereas tree trenches are reported as covered or flush with pavement at only 38.2% of tree surrounds.

### Evidence
- SRC_4007ccef1d66 | page 12, section 'Non-critical Requirements' | 94.32% of the stops have manhole covers, grilles, and gratings that a…

## efd50e33-9875-4550-a8a3-32819f631a73

For relation 64489, the bounding rectangle area is 42.70 hectares; for relation 76186, the bounding rectangle area is 7.29 hectares.

### Evidence
- SRC_022c9f4ad7d0 | table nodes, original_id=osm:relation/64489, properties_json bbox_min_x/y, bbox_max_x/y | envelope 821.80 x 519.53 m

## efe36c44-78a2-492d-8182-da2d8b11fcf5

The minimum modelled time from Williams St entrance to platform 1 is 90 seconds without mode restrictions and 330 seconds using the model without stairs.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:FGS_EN1_vic:rail:FGS_DP1_escalator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN1 -> 10920 legs total 90 s

## f0432119-5362-4241-96e2-9e4f81caf9ba

No, you cannot use the same route time going from platform 2 out to Station St and coming back because the minimum out time is 36 seconds while the minimum return time is 162 seconds, a difference of 126 seconds.

### Evidence
- SRC_4777e72e4288 | pathway_id vic:rail:BON_BR1_vic:rail:BON_EN3_walkway_1, vic:rail:BON_BR1_vic:rail:BON_LI2_walkway_1, vic:rail:BON_LI2_11229_elevator_1 | vic:rail:BON_EN3 -> 11229 legs total 162 s

## f10ceec8-2d9d-4c8d-84d6-2a6d7d9da65b

No, the report states that users can continue to use PVGIS 5.2.1, but it does not provide information regarding the use of PVGIS 5.1. The report confirms that PVGIS 5.1 is decommissioned and that access to it was removed in 2024. Additionally, the report indicates that both PVGIS 5.2.1 and 5.3 are currently available online.

### Evidence
- SRC_bcf6d961527d | PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence 'Currently, both PVGIS 5.2.1 and 5.3 (default) ...' | Currently, both PVGIS 5.2.1 and 5.3 (default) are available online, a…

## f187afa6-914f-4bb7-9ec8-c59858e18ba0

No, the supplied data cannot identify which clients are municipal offices or map them to wards because the CSV fields only contain timestamps and anonymous client identifiers (MT_003, MT_057, etc.), and the publisher metadata explicitly states that there are no variables, demographics, or ward fields available in the file.

### Evidence
- SRC_c895480d4a54 | header row (line 1) | only timestamp and anonymous MT_ client columns

## f1a37565-28bb-4012-b3e1-fdfdb369117f

Eastern blocks study has the higher admissible p95 value of 11.56 m, while North quay study has the larger raw >=6 m area of 19,654.38 m².

### Evidence
- SRC_157f7bbe36d1 | feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700

## f27784c0-7359-4cbc-8975-f580db5b978e

No, you cannot present a circle derived from a recorded crown diameter as the measured shaded ground area at noon because the supplied geometries are single tree points representing recorded locations, not crown polygons, and noon shade depends on sun angle, date, tree height, and crown shape, none of which the circle measures. The circle is a hypothetical modelled footprint, not a measured value.

### Evidence
- SRC_bcdbe3f3adae | xsd:element name=kronedurch, xsd:documentation | kronedurch = Krone Durchmesser in m

## f317182a-b479-45d6-b7e0-88ac0f5e8600

No, you cannot safely say someone measured an eight-metre crown there because the eight-metre value is the default placeholder used for trees without a measured crown diameter, and the register metadata explicitly states that crown diameters in the register are incomplete, irregularly updated, and only estimated.

### Evidence
- SRC_a906ac21f742 | result.sszBemerkungen, sentence 'Die Kronendurchmesser im Baumkataster sind unvollständig, ...' | Crown diameters in the register are incomplete, irregularly updated a…

## f3229933-8a3b-4f24-9d3c-5c1bbcac4cdc

No, you should not add Total_Heating_Energy, Heating_Energy, and Water_Systems_Energy together because Total_Heating_Energy already includes both components and the data confirms they are not duplicated. Adding them results in a value approximately 2.00 times the reported Total_Heating_Energy, which would double-count the energy.

### Evidence
- SRC_e962e3fc4df4 | line 2, columns Heating_Energy, Water_Systems_Energy, Total_Heating_Energy | Heating_Energy=9548.84, Water_Systems_Energy=3460.44, Total_Heating_E…

## f35043c9-58dd-4105-88cf-58c7bd546ed5

At hour 17 on working days, the mean use based on recorded rows is 525.29, while the mean using every working date (treating an absent hour as zero) is 524.24.

### Evidence
- SRC_9653e8986c3b | workingday=1 and hr=17, cnt column | 499 rows, sum cnt 262,120
- SRC_7824dbf4af25 | workingday=1 | 500 dates

## f41b77bf-0b32-4e6b-af44-046948e232d3

The Pareto-optimal configurations are row 28 with Y1=6.01 and Y2=10.94, and row 26 with Y1=6.07 and Y2=10.9.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 26, 28, columns I:J | 2 Pareto-optimal rows (Y1, Y2)

## f592d5ac-d144-4de5-be9b-f897f9b74948

Yes, the scheduled end-to-end trip is 4140 seconds long, and its arrival falls on the following calendar date, Sunday 8 November 2026.

### Evidence
- SRC_d06cdc5bef2e | trip_id=02-BEG--74-T2-3076, stop_sequence=1, departure_time | first stop 11120 departs 23:42:00

## f5bf4d23-d35d-41e5-ad96-a32ba035d284

There are 743 records for DLR rows with Height code 4, with a raw Act_height range of 15 to 19.5. This does not support reading the Height code as a four-metre measurement because the recorded values fall within the 15–19.5 range, which is inconsistent with a four-metre unit.

### Evidence
- SRC_3670aa7c7878 | Height = 4, Act_height | 743 records; Act_height 15 to 19.5

## f5de2d14-45f9-4aab-92f6-aa963cbe2c0f

No, the MT_347 trace does not end with zeros; its last positive timestamp is 2014-12-18 12:45:00, which cannot be called the confirmed closure date because the metadata states that consumption values are considered zero only for clients created after 2011, and a run of zeros is not an indicator of operational status.

### Evidence
- SRC_c895480d4a54 | column MT_347, timestamp 2014-12-18 12:45:00 (line 138964) | MT_347 last positive value

## f622b025-c963-4750-bd59-080f3e41a6bd

No, the 2015 label does not represent a year of 2015 consumption. The actual first timestamp is 2011-01-01 00:15:00 and the last timestamp is 2015-01-01 00:00:00. The year label is misleading because the series begins in 2011, meaning the 2015 label only marks the end of the final quarter-hour of the previous day, not a full year of consumption.

### Evidence
- SRC_c895480d4a54 | column timestamp, lines 2 and 140257 | first 2011-01-01 00:15:00, last 2015-01-01 00:00:00

## f6242c9d-7cd8-4d83-b10a-0774d0976844

Between 2023 and 2025, the Central Library's current rating changed from C2 to D2, and its electricity intensity increased from 158.34 to 259.07 kWh/m²/yr, a change of 100.73 kWh/m²/yr (+63.62%). No, the rating alone cannot tell us the amount of energy used because the rating is a band label without defining the scale, and the actual energy is calculated by multiplying the floor area by the listed intensities.

### Evidence
- SRC_132890ec7ad3 | Building=Central Library (line 12), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Central Library 2023: C2, 2,013 m², heat 117.67, elec 158.34

## f66e1f41-d46a-44e1-861e-b8002e9ebc36

The raw maximum difference is 415.25 m, 2,148 pixels fail the admissibility rule (0 <= d <= 30 m), and the p95 remaining after the filter is 11.56 m.

### Evidence
- SRC_6341327af7f5 | band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | raw max 415.25 m; 2,148 pixels outside 0-30 m

## f6c07c4f-204b-498f-864b-52a584c1dd63

The largest recorded maximum kVA was 1,897,005 kVA, which occurred in the period 2008/2009.

### Evidence
- SRC_2c00a653a45a | sheet Sheet1, cells B32 and A32 | maximum kVA 2008/2009 = 1,897,005 kVA

## f6c2f79b-cab0-4b48-b1f4-885331caf0c6

The returned parcels sum to 99.83% coverage, leaving 6.93 m² of the projected footprint outside them.

### Evidence
- SRC_19befa46a111 | feature id=CG81TDJ17AXG, geometry | CG81TDJ17AXG footprint 4,002.49 m² in EPSG:2154

## f7150f4c-4be0-4fdd-9a80-3ed1371bf09e

No, the supplied files alone do not let us calculate actual electricity-billing revenue for 2018/2019 because the workbook lacks a revenue, tariff, or price field, and the required electricity tariffs or recorded revenue for that period are not among the supplied files.

### Evidence
- SRC_e7bcea2ef31f | resources[5].description (EThekwini Electricity Tariff Booklet 2018_2019.pdf) | catalogue resource 'EThekwini Electricity Tariff Booklet 2018_2019.pd…

## f73f91fd-304f-443f-a1bb-34e790d015d5

Grouping by the five geometric features X1 to X5 yields 12 distinct templates, each containing 64 configurations.

### Evidence
- SRC_5d3e57420268 | sheet Φύλλο1, rows 2 to 769, columns A:E | 12 distinct X1..X5 templates

## f7fd9ad1-01d5-40ab-8432-285d4a67a741

There are 4,492,815 cells labelled Tree cover in the 2021 map, not the number of individual trees. This count represents 13.08% of the valid mapped area, which is 320.0 km². The total area of the City of Cape Town boundary is 2,445.7 km².

### Evidence
- SRC_1c7414e9a264 | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²

## f8dc0d2c-c554-4528-9993-e1fc36189b24

No, the export does not supply the room area as a typed NetFloorArea quantity; only 0 of 285 IfcSpace entities have an IfcElementQuantity for NetFloorArea, and the export header indicates 'IFC Base Quantities: Off'. The required location/type is AR_Ruum.722_Eluruumi_number, which is supplied only as a custom text property AR_Ruum.120_Pindala of type IfcLabel with decimal commas (e.g., space 119: '63,8'), not as an IfcAreaMeasure in Base Quantities. This matches the workbook requirement for room area: 120_Pindala -> property set 'Base Quantities', IFC reference 'NetFloorArea', data type IfcAreaMeasure, example (column F 'Näide') 20.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 120_Pindala | 119 120_Pindala = '63,8' (IfcLabel)

## f9e5f375-f345-43f4-b72e-9c70d9980903

The postage bill for one letter per distinct address ID is €249.60, and deduplicating saves €2.40 compared to one letter per address row.

### Evidence
- SRC_c49f7085fa41 | all objects, addresses[].id | 105 address rows, 104 distinct address ids

## fa8d0b7d-6bb4-484c-8274-e10e3678c3a8

No, you cannot use Date_Releve as the planting date when Date_Plantation is blank because Date_Releve represents the date of the latest DHP measurement, not the planting date, and using it would incorrectly date the measurement rather than the tree's planting.

### Evidence
- SRC_38ac8a9325e9 | page 3, Dictionnaire des données, field Date_relevé | Date_relevé: La date de la dernière prise du DHP.

## fab66d3f-c69a-4a7c-968c-88f2d79ef392

No, it cannot be concluded that visitors have unrestricted public access. The security zone for room 3-1 is currently set to 'Undefined', which is a default value rather than an explicit assignment of unrestricted access. While the room has a valid area of 25.20 m², the specific security policy or access level is not defined in the provided source files. Therefore, the current data does not support the claim that the room is open to the public.

### Evidence
- SRC_9d189c949620 | IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'

## fbb9044e-eacf-45b8-b467-931f7df885af

The first scheduled departure is N57 at 04:45 from Nilai Sentral to KLIA2, and the last scheduled departure is N57 at 23:25 from Nilai Sentral to KLIA2.

### Evidence
- SRC_625739440a7f | stop_times.txt, trip_id=R1705003_T57, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 23:25 NILAI SENTRAL, arr 23:45 KLIA2

## fc2b729f-aba4-4fc7-8a38-ade17fa97fd3

No, the minimum elevation of -732.61 ftUS (-223.30 m) is not evidence of an underground structure because it is a withheld record from the "Low Noise" class (class 7), which indicates a spurious return far below the ground surface rather than a valid geological feature.

### Evidence
- SRC_43a81f2c544c | public header block min Z; point record with min Z (classification, withheld) | min Z -732.61 ftUS, class 7, withheld True

## fc83f7cb-562a-4927-a1aa-dc6aafc52016

The nonblank postal codes are 59000, 59160, 59260, and 59800, while the recorded INSEE commune code for these addresses is 59350.

### Evidence
- SRC_c49f7085fa41 | all objects, addresses[].city_zipcode | nonblank postal codes 59000, 59160, 59260, 59800

## fd1d8d3c-851e-4ed2-8450-144f1d0ccf25

No, the working API on a development server does not prove the public service has launched; the report states the goal is to release PVGIS 6 in mid-2025, and the API is only available on a development server.

### Evidence
- SRC_bcf6d961527d | PDF page 20 (printed p. 18), section 5 Modernising the PVGIS Code and Launching PVGIS 6, sentence 'This is now being implemented, with the ...' | ...now being implemented, with the goal to release the new version (P…

## fdad4079-fa70-40d3-96af-74e2a70a3483

No, the repository's statement that there are no missing values does not mean every zero is an observed zero load. The FACTS indicate that some zeros are placeholders for clients not yet created or for March time-change hours, as explicitly stated in the SOURCE NOTES. Additionally, the FACTS show that values are in kW of each 15-minute interval, so energy in kWh must be divided by 4. The repository also notes that some clients were created after 2011, and their consumption was considered zero.

### Evidence
- SRC_320634154ffe | data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must…

## fddfb6e4-dae0-4c2e-baa6-3396c8ea424d

No, the balance does not match the net change because the 2020 count of 3,505,179 cells and the 2021 count of 4,492,815 cells differ by 987,636, which exactly equals the net change of 987,636 cells, but this difference is due to map-label differences caused by different classification algorithms rather than real land-cover change.

### Evidence
- SRC_64eab3416b2b | band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition, valid cells inside the boundary

## fe1de9b3-8097-41f9-9c42-d796263f620e

The building was originally constructed in 1928. We should use 1928 as the construction year, as the January 2024 date is a registration timestamp, not the actual build date.

### Evidence
- SRC_535ab8cab643 | features[1] (Building NL.IMBAG.Pand.0503100000004563), attributes oorspronkelijkbouwjaar, begingeldigheid, documentdatum, tijdstipregistratie, voorkomenidentificatie, status | oorspronkelijkbouwjaar = 1928, begingeldigheid = 2023-12-29, document…

## fe8da8d5-69d4-4083-8393-fba82b976649

4.75% of 1200 records with a known planting year were planted from 2020 through 2025 inclusive. The numerator is 57 records, and the denominator is 1200 records.

### Evidence
- SRC_05a9394d05c7 | all 838 wfs:member features, pflanzjahr | 18 of 805 known pflanzjahr in 2020-2025

## fed2222d-b0c1-48e5-848a-475ab4457404

No, an unknown planting year does not mean the trees are newly planted; the sources state that a missing value indicates the year is not recorded and nothing in the sources codes new planting as a null.

### Evidence
- SRC_2af3e1e5670c | properties.pflanzjahr is null | 87,139 of 150,129 records lack pflanzjahr

## fed8e8e3-8121-471d-8eb7-3cdfbf2c979f

No, the join fails because the ID column is not a stable building key; the SEAI Number changes in every snapshot (800862146 in 2022, 800917668 in 2023, and 801080581 in 2025), and the Analysis.md definition states that building names are exact unique strings within each snapshot, so joining on ID leaves the snapshot with the different ID unmatched.

### Evidence
- SRC_7001d790487c | Building=Civic Offices (line 2), column ID and SEAI Number | Civic Offices 2022: ID 935, SEAI 800862146

## ff20fcab-3ff6-460c-a58d-88f853131a59

The mean gas use for homes up to 100 m² in the 2024 sample is 9,130.2 kWh, representing 11,525,188 dwellings.

### Evidence
- SRC_7b50b79b250d | sheet Table_1, cells B27, M27, C27, N27 | 2024 gas counts and means for 50 or less, 51 - 100

## ff512123-f4eb-4a1b-bd56-6c3a4d001742

No, the file does not require converting area values from square millimetres to square metres because the declared area unit is square metre (#14), while coordinates use millimetres (#13); only length values require conversion.

### Evidence
- SRC_9d189c949620 | IfcSIUnit #13 and #14 (IfcUnitAssignment) | length unit millimetre; area unit square metre

## ff5faa73-fa03-42b8-bab8-a3e7ed94cdc8

The simulation to inspect first is line 6944, with a reported Energy_Use_Intensity of 11.15 kWh/(m2*year).

### Evidence
- SRC_e962e3fc4df4 | line 6944, column Energy_Use_Intensity | Energy_Use_Intensity = 11.154206487744563

## ffb2961c-a827-4658-9eda-729a96df4e2e

The geometric area of the excluded hole is 2,366.19 m², and filling it overstates the >=6 m raster result by 2.69 m².

### Evidence
- SRC_157f7bbe36d1 | feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study interior ring (hole), area 2,366.19 m²

## ffb8fe3f-a83d-4243-bc17-19e06adb1ca9

No, the feed does not confirm that a train will arrive on time or that lifts are running, as it only provides a static timetable without real-time status or operational data. The feed lacks a column indicating whether lifts are operational at specific times, and its routes are not physical-accessibility or real-time guarantees. Consequently, the provided information cannot verify actual arrival times or current lift availability.

### Evidence
- SRC_d06cdc5bef2e | columns arrival_time, departure_time | scheduled times only

## ffcb628e-fb8e-4c6b-bde3-06702144b19f

The model's IfcSpace inventory is divided across the standard Pset_SpaceCommon.Category values as follows: Residential and Recreation (260), Communication & Access (13), Office (5), Other Usage (4), and Technical Equipment (3). There are 285 total IfcSpace entities, 80 distinct flat labels, and 40 spaces with the '-' placeholder.

### Evidence
- SRC_9d189c949620 | Pset_SpaceCommon.Category on every IfcSpace | 285 spaces by category
