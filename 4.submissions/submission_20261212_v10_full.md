# Submission

## 0044bdd2-0acc-4876-a094-6257c2879406

Taking the reported US$2-a-day reduction as 46% literally, daily repair costs were roughly 2 / 0.46 = US$4.35 before the monitoring intervention and US$4.35 - 2 = US$2.35 after (implied estimates, not figures stated in the report). The 46% was not a reduction in fatal crashes: it was the fall in the vehicle owners' repair costs, which the study used as a proxy for damaging driving.

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.24 (original p.25, printed p.22) | repair costs fell US$2 per day (46 percent); RCT with 255 firms; locator values: 0.46; 4.35
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 0070918e-a309-4412-a57c-5ca340733f06

No. The N30A (trip R1705027_T3) reaches Terminal One (T1_T1R) at 08:54 and the N50 (trip R1705007_T7) leaves Terminal One (T1_T10) at 09:00, a 6-minute gap, below the 8-minute minimum transfer. From that arrival the next valid onward bus is the 09:30 N52, which reaches Nilai Sentral at 10:15.

### Evidence
- SRC_e4d02c4824ef | seremban_b.zip, stop_times.txt, trip_id=R1705027_T3, stop_sequence 1 (TPD_PD) to 55 (T1_T1R) | N30A dep 08:00 TERMINAL PORT DICKSON, arr 08:54 TERMINAL ONE; locator values: 1705007; 1705027
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705007_T7, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 09:00 TERMINAL ONE, arr 09:45 NILAI SENTRAL; locator values: 1705007
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705016_T4, stop_sequence 1 (T1_T1) to 46 (NS_57R) | N52 dep 09:30 TERMINAL ONE, arr 10:15 NILAI SENTRAL

## 00805c1a-1788-4690-a5e5-6bcb182447d9

Tilia is the most common Latin genus (gattung) in the supplied records, with 438 of the 1233 returned trees across both layers (264 park + 174 street), a share of 35.52%.

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, gattung | Tilia: 264 of 838 park records by gattung; locator values: 35.52; 1233
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, gattung | Tilia: 174 of 395 street records by gattung

## 0109ed59-5bcf-4936-a18b-0d8147675910

No. outremont.csv has no blank DHP values in its 7,683 records, but 3 rows record a DHP at or below zero (all equal to 0), so only 7,680 rows have a positive diameter measurement; a non-blank value is not necessarily a positive one.

### Evidence
- SRC_18ad7d6486a3 | outremont.csv, column DHP, all 7,683 data rows | DHP: 0 blank, 3 zero, 0 negative; locator values: 7,680; 7,683

## 01258147-9046-4919-9896-3b7811db652a

Corridor 119's modelled horizontal footprint is 63.84 m², so at €12 per m² the estimated charge is €766.09. Yes, a €800 budget is sufficient under that rule, leaving €33.91.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSpace #7627 Name='119' (GlobalId 2yu9t5gFecDw4PK0F5sh2s), Body representation (IfcFacetedBrep), world coordinates | footprint 63.84 m², Z 14.30-17.30 m; locator values: Charge at €12 per m² of 119's footprint: 63.8409 m² x 12 = €766.09 (rounded at the end); A €800 budget is sufficient: margin €33.91
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 119: area label '63,8', flat '-'

## 013024a7-2f68-4456-9895-83705b069bb4

GRIFFITH AVENUE has the most DCC records after trimming spaces and ignoring letter case, with a total of 1,005. Searching only the exact label "GRIFFITH AVENUE" finds 1,003, because 2 records are spelled "Griffith Avenue" (a letter-case difference only); under the rule, abbreviations and other spelling variants such as "Griffith Ave" (8 records) are not merged.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Street, case-insensitive trimmed match = GRIFFITH AVENUE | 1005 records ("GRIFFITH AVENUE" 1003; "Griffith Avenue" 2)
- SRC_a9426f7d7b10 | DCC.json, Street = "Griffith Ave" (exact stored label) | 8 records
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | Ignore English letter case when a question asks for street normalisation; do not merge abbreviations, punctuation or other spelling variants.

## 01711f46-41be-44b0-86a3-da28d430f6a6

With its excluded hole respected, the Eastern blocks study has 15,779.44 m² (exactly 15,779.4375 m²) of raw DSM-DTM height difference >= 6 m (252,471 centre-selected pixels of 0.0625 m², 16.85% of its 93,657.69 m² selected support).

### Evidence
- SRC_6341327af7f5 | surface.tif, band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | raw DSM-DTM values incl. hole pixels; locator values: 15,779.4375
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study interior ring (hole), area 2,366.19 m²
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | terrain values subtracted for Eastern blocks study
- SRC_4d4d5999b8ba | Analysis.md, paragraph 3 ('For raster analysis, read...') | include a pixel when its centre is on or inside the selected polygon, excluding hole

## 0193ab0c-74a8-402c-9ade-314c7b6d27ea

Among the 9 streets with at least 10 returned street-tree records and a Tilia share no higher than 50%, the highest Tilia share is on Am Zwirngraben with 7 Tilia of 16 street-tree records = 43.75%. There is no tie: the next highest eligible share is Hinter der Katholischen Kirche with 7 of 19 = 36.84%.

### Evidence
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, strname and gattung | Tilia records / all records by strname, 9 eligible streets: Am Zwirngraben 7/16 = 43.75%; Hinter der Katholischen Kirche 7/19 = 36.84%; Oranienburger Straße 4/12 = 33.33%; Garnisonkirchplatz 2/14 = 14.29%; Am Zeughaus 0/11 = 0.00%; Breite Straße 0/46 = 0.00%; Propststraße 0/16 = 0.00%; Schloßplatz…

## 01f0de00-a6da-4738-9a38-2fbb02f35f88

No, bicycles are not allowed on trip 02-WER-R-73-T5_WD07-BW0001 (Replacement Bus, headsign Werribee via Altona Loop): its bikes_allowed value in trips.txt is 2 (no bicycles allowed). The vehicle wheelchair flag wheelchair_accessible is 1, meaning the vehicle can accommodate at least one rider in a wheelchair.

### Evidence
- SRC_26d049dc8687 | trips.txt, trip_id=02-WER-R-73-T5_WD07-BW0001, bikes_allowed and wheelchair_accessible | bikes_allowed=2; wheelchair_accessible=1
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 5 | Trip bike flag 2 prohibits bikes; wheelchair vehicle flag 1 indicates accommodation.

## 0281d61c-f50b-486a-af46-d9c7602461dd

Customer accounts rose by 22.94% from 632,112 accounts in 2007/2008 to 777,143 accounts in 2018/2019 (a change of 22.94% with 2007/2008 as the base). Energy sold fell by 7.58% from 11,163,191,491.69 kWh in 2007/2008 to 10,316,741,850.16 kWh in 2018/2019 (a change of -7.58% with 2007/2008 as the base).

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells K31 and K42 | number of customers (customer accounts) 2007/2008 632,112, 2018/2019 777,143; locator values: 22.94
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells D31 and D42 | energy sold 2007/2008 11,163,191,491.69, 2018/2019 10,316,741,850.16; locator values: 7.58

## 0296d851-01f1-4ee4-8355-c54a9239419a

No. They are not invalid trees: 77,229 of the 150,129 inventory rows have an empty uuid_tlm3d, and every one of them is a BK_ record taken from the city tree register (Baumkataster), while all 72,900 TLM3D_ rows have a uuid. uuid_tlm3d only links a record to its swisstopo swissTLM3D source object, so an empty value is a native null meaning the record did not come from swissTLM3D, not an invalid tree, and these rows must stay in the inventory (the reading guide says to use native nulls without filling them).

### Evidence
- SRC_2af3e1e5670c | inventory.geojson, properties.uuid_tlm3d is null, grouped by baumnummer prefix | 77,229 null uuid_tlm3d, all with BK_ IDs; locator values: 72,900; 150,129
- SRC_9695810b87c3 | inventory-metadata.json, result.notes, sentence 'Stadtweites Bauminventar basierend auf dem Baumkataster ...' | The inventory combines the GSZ tree register (Baumkataster) with swisstopo TLM3D points
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Use native nulls without filling them. ...' | Keep native nulls; do not fill or treat them as errors

## 02b49f14-9564-4b95-9116-e1f35b18c45b

ethekwini_north_2021.tif covers 2,044.2 km² of the 2,555.9 km² supplied eThekwini boundary, which is 79.98% by WGS84 geodesic vector area; the remaining 20.02% (511.7 km²) lies outside the raster, so a figure for the whole municipality cannot come from this raster alone.

### Evidence
- SRC_5150452c4fae | municipalities.geojson, features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²; locator values: 20.02; 79.98; 511.7; 2,044.2
- SRC_a062e48f5968 | ethekwini_north_2021.tif, raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011; locator values: All eThekwini statistics from ethekwini_north_2021.tif describe only the mapped part (about 80% of the municipality), not the whole municipality
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 3 | The eThekwini case supplies the northern WorldCover tile only.
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## 033363ff-9b6a-4855-86e9-d9ba08844a22

Flattening X1MQXNXA5C4P's 3 address links and 2 ext_ids and joining them on its RNB ID gives 3 x 2 = 6 output rows. Those rows represent 1 building (X1MQXNXA5C4P); the join repeats each address once per external ID, so the row count is not a building count.

### Evidence
- SRC_c49f7085fa41 | Records.json, [rnb_id=X1MQXNXA5C4P].addresses and [rnb_id=X1MQXNXA5C4P].ext_ids | 3 addresses, 2 ext_ids

## 045f80fd-c218-45b4-930a-62732069e130

In the Southern jetty study, 11,490 of the 1,386,248 selected pixels of 0.0625 m² each (86,640.50 m² of selected raster support) have a raw DSM-DTM height difference >= 6 m, which is 718.13 m² (exactly 718.125 m²) and 0.83% of the selected support. No, it should not be labelled tree-canopy cover: a raw DSM-DTM difference at or above the threshold marks any raised surface (buildings, structures, vessels, vegetation or outliers), the packet carries no land-cover classification, and Analysis.md says not to infer a semantic label the data do not give.

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=f8cafa06-dcdc-4ea9-b4dc-db251172d11d (properties.name=Southern jetty study) | Southern jetty study polygon geometry, EPSG:27700; locator values: 0.0625; 0.83; 718.125; 11,490; 86,640.50; 1,386,248
- SRC_6341327af7f5 | surface.tif, band 1, rows 2823-3817, cols 1684-3728 (pixels centred in Southern jetty study) | Southern jetty study: 11,490 of 1,386,248 selected pixels >= 6 m
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 2823-3817, cols 1684-3728 (pixels centred in Southern jetty study) | terrain values subtracted for Southern jetty study
- SRC_4d4d5999b8ba | Analysis.md, paragraph 3 ('For raster analysis, read...') | pixels are selected when their centre is on or inside the polygon, hole interiors exc
- SRC_4d4d5999b8ba | Analysis.md, paragraph 2 ('StudyAreas is organiser-authored hypothetical...') | StudyAreas is organiser-authored hypothetical geometry, not official parcels, roads o

## 046cefe8-3337-43de-a98e-2de3e9e7bdbb

The frozen catalogue description says: "Only indigent households who consume less than 150 kWh per month, are eligible." Under that consumption test alone, 149 kWh meets it because 149 is less than 150, while 150 kWh fails it because 150 is not less than 150. Being indigent is a separate condition, and this is a historical rule example, not a current entitlement decision.

### Evidence
- SRC_e7bcea2ef31f | CatalogueRecord.json, resources[4].description (Annual Free Basic Electricity Claims (2008/2009 - 2017/2018)) | catalogue resource 'Annual Free Basic Electricity Claims (2008/2009 - 2017/2018)'

## 04bdf36c-3bd6-4168-8f92-bfc7846e0d9f

1,122 DCC records have Condition "Poor (Low Vitality/Extensive Defects)", which is 7.03% of all 15,962 DCC rows (denominator: every row). Using only the 15,015 rows with a recorded (non-null) Condition as the denominator, the share is 7.47%.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Condition = "Poor (Low Vitality/Extensive Defects)" | 1122 records; locator values: 7.03; 15,015; 15,962
- SRC_a9426f7d7b10 | DCC.json, all records | 15962 records
- SRC_a9426f7d7b10 | DCC.json, Condition is not null | 15015 records (947 null)

## 05464cf6-dd3d-4f07-a50c-963b641b3f25

No: the 14 parcel links for S9A8TZSDNXME are geometric cadastral intersections, and SourceGuide.txt states they are not ownership or fiscal assignments; the package has no owner field, so the owner cannot be identified.

### Evidence
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=S9A8TZSDNXME].plots | 14 plots; largest 59350298AD0274 ratio 0.9209
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 5 | "With withPlots=1, plots lists geometric cadastral intersections."
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 7 | "These are not ownership or fiscal assignments; alignment can produce small intersections."

## 05ac854c-6230-4fba-a949-52a328d4e3d6

register.geojson has 81,142 records and inventory.geojson has 150,129, a difference of 68,987 records. No. The difference cannot be described as trees planted since the older dataset: the bigger inventory is itself the older, derived product (datenstand 2021-07-06 to 2022-12-15, built on the Baumkataster Datenstand 2021), and its surplus comes from adding 72,900 TLM3D_ points from swisstopo's landscape model to 77,229 BK_ register records. The gap therefore reflects different scope and inputs, and the counts are records, not physical trees.

### Evidence
- SRC_2af3e1e5670c | inventory.geojson, FeatureCollection features (count) | 150,129 inventory records; locator values: 68,987
- SRC_2af3e1e5670c | inventory.geojson, properties.baumnummer prefixes BK_ and TLM3D_ | BK_ 77,229, TLM3D_ 72,900
- SRC_6d18ee871a91 | register.geojson, FeatureCollection features (count) | 81,142 register records
- SRC_2af3e1e5670c | inventory.geojson, properties.datenstand (min and max) | datenstand 2021-07-06 08:50 to 2022-12-15 15:57
- SRC_a906ac21f742 | register-metadata.json, result.dateLastUpdated / updateInterval / timeRange | register updated 30.08.2026, woechentlich
- SRC_6d18ee871a91 | register.geojson, properties.pflanzjahr >= 2022 | 9,065 register records planted 2022 or later
- SRC_9695810b87c3 | inventory-metadata.json, result.notes, sentence 'Das Ziel ist nicht die Ablösung ...' | Inventory goal: not to replace the register but a further-developed dataset based on it
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Count records, not inferred physical trees. ...' | Count records, not inferred physical trees

## 0658934a-d449-4c6f-a13a-42811b3ec7ea

Counting each building once, the LoD 2.2 roof faces with recorded tilt 15–50° and azimuth 90–180° (inclusive) across the 4 distinct buildings total 107.63 m² of roof area (0503100000004562 44.74 m², 0503100000004563 26.15 m², 0503100000004567 36.74 m²). Building 0503100000004561 contributes nothing: its face at azimuth 133.78° is excluded because its tilt of 50.48° is outside the 15–50° tilt range. At 55% panel coverage that is 59.20 m² of panel, which at 200 Wp/m² gives a hypothetical peak capacity of 11.84 kWp.

### Evidence
- SRC_535ab8cab643 | 3dbag_page_a.json, LoD 2.2 RoofSurface faces features[0] 0503100000004562 face 17, features[1] 0503100000004563 face 24 | passing faces: 4562 44.74 m², 4563 26.15 m²; locator values: 107.63; … 0.00 m² (no face passes) | 0503100000004567: 36.74 m² (face 15 tilt 46.80°, azimuth 122.29°, 36.74 m²); … m²; hypothetical peak capacity = 59.20 m² x 200 Wp/m² = 11.84 kWp (unrounded 11.8392)
- SRC_a3f4365c0e45 | 3dbag_page_b.json, LoD 2.2 RoofSurface faces features[2] 0503100000004567 face 15 | passing faces: 4567 36.74 m²
- SRC_a3f4365c0e45 | 3dbag_page_b.json, features[0] (Building NL.IMBAG.Pand.0503100000004561), 0503100000004561-0 LoD 2.2 Solid, face 12, semantics surface 4 attributes b3_hellingshoek and b3_azimut | b3_hellingshoek 50.48°, b3_azimut 133.78°: tilt outside the screen, face excluded

## 06ac27b3-c6e6-4a34-a4bb-8bb0fca5fb19

Yes. Although the catalogue (legacy-metadata.json) says monthly readings are available from November 2009 (Date Range 2009-11-07 to 2013-02-21), historic-monthly.csv has a full 2008 column: 12 of 12 months are populated, totalling 5,292,351, which matches the Totals row. The supplied sources do not explain why the dates differ.

### Evidence
- SRC_1ca120860499 | historic-monthly.csv, column 2008, rows January-December (lines 2-13) | 2008: 12 populated months, sum 5,292,351
- SRC_1ca120860499 | historic-monthly.csv, row Totals (line 14), column 2008 | 2008 Totals = 5,292,351
- SRC_1ca120860499 | historic-monthly.csv, column 2009, rows January-December (lines 2-13) | 2009: 12 populated months, sum 6,302,847
- SRC_1ca120860499 | historic-monthly.csv, row Totals (line 14), column 2009 | 2009 Totals = 6,302,847
- SRC_b12998e7aab5 | legacy-metadata.json, result.notes and result['Date Range'] | monthly from November 2009; Date Range 2009-11-07 to 2013-02-21
- SRC_1ca120860499 | historic-monthly.csv, header row (line 1) and row labels | only year labels and month names; no unit or carrier

## 076e61fe-9035-4074-8fb9-0859237cf23f

Wajir has the lower total transport-asset ownership (10.7% of households, versus 14.5% for Garissa, Table 1). Wajir also has the lower one-hour access share under the most pragmatic scenario 7 (walking followed by motorcycle and then vehicle transport): 24.21% (range 21.47–27.23%) versus 35.35% (range 30.32–37.52%) for Garissa (Table 3). The ownership total is the share of households owning a bicycle, motorcycle, car or other vehicle, not a measure of access.

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 14, Table 3, Scenario 7 column, rows Garissa, Wajir | Garissa 35.35 [30.32–37.52]; Wajir 24.21 [21.47–27.23]
- SRC_4a8d9f329087 | kenya.pdf, page 8, Table 1, row Garissa | Garissa household asset ownership total 14.5%
- SRC_4a8d9f329087 | kenya.pdf, page 8, Table 1, row Wajir | Wajir household asset ownership total 10.7%
- SRC_4a8d9f329087 | kenya.pdf, page 8, Table 1, row National | National household asset ownership total 31.9%; locator values: … transport-asset ownership among Garissa, Wajir: Wajir (10.7%)
- SRC_4a8d9f329087 | kenya.pdf, page 10, section 'Modelling travel time' | speeds varied ±20% to define upper and lower uncertainty bounds

## 080a2f5a-7089-4a17-830c-0b077d7654cb

No. The packet gives only roof geometry, tilt and azimuth, from which the screen yields 107.63 m² of roof and a hypothetical 11.84 kWp nameplate capacity. It contains no solar irradiance, specific yield (kWh per kWp per year), shading or system-loss data, so an annual kWh generation figure cannot be derived from it alone; kWp is a peak rating, not annual energy.

### Evidence
- SRC_535ab8cab643 | 3dbag_page_a.json, LoD 2.2 RoofSurface faces features[0] 0503100000004562 face 17, features[1] 0503100000004563 face 24 | passing faces: 4562 44.74 m², 4563 26.15 m²; locator values: 107.63; … m²; hypothetical peak capacity = 59.20 m² x 200 Wp/m² = 11.84 kWp (unrounded 11.8392); 0503100000004561 face 12 faces azimuth 133.78° but its tilt 50.48° is outside the tilt range, so it is excluded
- SRC_a3f4365c0e45 | 3dbag_page_b.json, LoD 2.2 RoofSurface faces features[2] 0503100000004567 face 15 | passing faces: 4567 36.74 m²
- SRC_fba9b1d4b960 | SourceGuide.md, introductory paragraph | questions use explicitly hypothetical planning assumptions

## 08632a10-8d56-4220-90d1-dafbf2c1c615

Yes. Adding the twelve monthly values for 2010 in historic-monthly.csv gives 5,785,469, which agrees exactly with the Totals row (5,785,469).

### Evidence
- SRC_1ca120860499 | historic-monthly.csv, column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469
- SRC_1ca120860499 | historic-monthly.csv, row Totals (line 14), column 2010 | 2010 Totals = 5,785,469
- SRC_1ca120860499 | historic-monthly.csv, header row (line 1) and row labels | only year labels and month names; no unit or carrier

## 08a9074e-4b17-4919-a1a7-c10ee49fc3dd

No. Weighting the published 2024 England and Wales gas medians ('Detached' 13,771.1 kWh for 3,252,382 dwellings and 'Purpose built flat' 5,703.8 kWh for 2,002,639 dwellings) by dwelling counts gives 10,696.7 kWh, but that is a weighted average of medians, not the median of the 5,255,021 combined dwellings. The exact combined median needs the underlying dwelling-level consumption distribution, which these headline tables do not publish; they only show that it lies between 5,703.8 kWh and 13,771.1 kWh. By contrast, the combined mean can be computed exactly from the counts and means: 11,978.6 kWh.

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cells B27, O27, AB27, I27, V27, AI27 | 2024 gas counts, means, medians: Detach…; locator values: 5,703.8; 13,771.1; 2,002,639; 3,252,382; Weighting the published medians by dwelling counts gives 10,696.7 kWh, but that is only a weighted average of medians, not the median of the 5,255,021 combined dwellings; … the combined median must lie between the two group medians (5,703.8 kWh to 13,771.1 kWh); and the exact combined MEAN is the count-weighted mean of the means = 11,978.6 kWh
- SRC_68eec9486ea6 | SourceGuide.txt, line 5 | Means, medians, sample counts and population totals are different quantities.
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## 0946babd-9f63-4e6c-94d4-d0fc7e8f6a36

No, the peak month moved: the highest monthly entry in 2009 was October (594,067) and in 2010 it was July (532,181).

### Evidence
- SRC_1ca120860499 | historic-monthly.csv, column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469; locator values: 532,181; No, the peak month moved: 2009 peak October = 594,067; 2010 peak July = 532,181
- SRC_1ca120860499 | historic-monthly.csv, column 2009, rows January-December (lines 2-13) | 2009: 12 populated months, sum 6,302,847; locator values: 594,067
- SRC_1ca120860499 | historic-monthly.csv, row Totals (line 14), column 2009 | 2009 Totals = 6,302,847
- SRC_1ca120860499 | historic-monthly.csv, row Totals (line 14), column 2010 | 2010 Totals = 5,785,469
- SRC_1ca120860499 | historic-monthly.csv, column 2009, row October (line 11) | 2009 peak month October = 594,067
- SRC_1ca120860499 | historic-monthly.csv, column 2010, row July (line 8) | 2010 peak month July = 532,181
- SRC_1ca120860499 | historic-monthly.csv, header row (line 1) and row labels | only year labels and month names; no unit or carrier

## 094b1a00-0341-464e-8bc8-0d46eca99ab5

With X1 = 0.98 and X6 = 2, mean Y1 is 15.55 for X7 = 0 (row 2) and 24.38 for X7 = 0.1 (n = 5, rows 50, 98, 146, 194 and 242). That is an increase of 8.83, or 56.76% relative to the X7 = 0 value. No, it is not a matched comparison: X8 (Glazing Area Distribution) is 0 in the X7 = 0 group but 1, 2, 3, 4 and 5 in the X7 = 0.1 group (X8 = 0 never occurs with X7 = 0.1 in the table), so the difference mixes the X7 change with a change in X8.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 50, 98, 146, 194, 242, columns A:J | X1 = 0.98, X6 = 2, X7=0.1: 5 rows; locator values: 24.38; … Y1 from X7 = 0 to X7 = 0.1: 15.55 -> 24.38, difference 8.83, percentage change relative to X7 = 0: 56.76% (unrounded 56.7588%)
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, row 2, columns A:J | X1 = 0.98, X6 = 2, X7=0: 1 rows; locator values: 15.55
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 09b82bdd-6c34-444b-8f24-46f380627272

The rectangle between the file's recorded x/y extrema is 4,499.99 by 4,499.99 US survey feet, which is 1,881,285.72 m² (188.13 ha, 20,249,910.00 square US survey feet at 1200/3937 m per foot), and the 6,373,072 point records over it give a mean of 3.39 records per m². This is only a mean record density over a bounding rectangle: it counts every return of every pulse, including 2,178,672 withheld records and 2,662,683 class 9 water records, and the points are not spread evenly, so it should not be presented as a uniform pulse density across the area.

### Evidence
- SRC_43a81f2c544c | Survey.laz, public header block, number of point records | 6,373,072 point records; locator values: 3.39; 1,881,285.72; That count includes all returns of every pulse and 2,178,672 withheld records (classes 7/18 noise and some class 1); 2,662,683 records are class 9 water
- SRC_43a81f2c544c | Survey.laz, public header block, min X/max X/min Y/max Y | X 1264500.00 to 1268999.99, Y 220500.00 to 224999.99 ftUS; locator values: 4,499.99; 20,249,910.00; … ftUS² x (1200/3937 m per ftUS)² = 1,881,285.72 m² (188.13 ha; 1,371.60 m x 1,371.60 m)
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, lidar/ldrinfo (ldrnps, ldrdens, ldranps, ldradens) | NPS 0.5 m, 4 ppsm; ANPS 0.30 m, 10.98 ppsm

## 0a6abad0-8a30-4929-9db5-8954c8208223

Join history.csv to current.csv on RAD_TYPE = INV_TYPE and RAD_EMP_NO = EMP_NO, compared as strings: that pair is unique in current.csv (336,295 pairs for 336,295 rows) and 327,453 of the 375,064 distinct history pairs find a match. No, the Latin species name is not enough: current.csv has only 807 distinct Essence_latin values for 336,295 rows (the most common, 'Acer saccharinum', covers 29,562 rows), and even EMP_NO alone repeats across R and H (91,090 numbers), so use the species name only as a check after the key join (it agrees for 327,453 of 327,453 matched pairs).

### Evidence
- SRC_0de361fa3c73 | current.csv, columns INV_TYPE and EMP_NO | 336,295 rows, 336,295 distinct INV_TYPE…; locator values: Match check: 327,453 of 375,064 distinct history pairs find a current row; 8,842 current rows have no history pair and 47,611 history pairs have no current row; EMP_NO alone is not enough: 91,090 EMP_NO values occur under both INV_TYPE R and H in current.csv, so the type code must be part of the key
- SRC_0de361fa3c73 | current.csv, column Essence_latin, value counts | 807 distinct names; top 'Acer saccharinum' 29,562 rows; locator values: 327,453; 336,295
- SRC_6df6aac073d6 | history.csv, header row | columns RAD_TYPE, RAD_EMP_NO, RAD_DHP, RAD_DATE_PRISE, ESSENCE_LATIN
- SRC_6df6aac073d6 | history.csv, columns RAD_TYPE, RAD_EMP_NO matched to current.csv INV_TYPE, EMP_NO | 327,453 of 375,064 distinct history pairs match a current row
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, Dictionnaire des données, field EMP_NO | EMP_NO: Numérotation correspondant à l’emplacement de l’arbre dans la base de données. E

## 0af88b7d-e542-4268-8b1a-faf2bfbbbf36

For Foxrock-Carrickmines, the raw mean Act_height over all 2,483 records is 8.72; keeping only strictly positive values leaves 2,453 records with a mean of 8.83, so 30 values are removed. No, the filter only shows that those values are zero, not that they are bad measurements: the export has no quality flag, and the removed records include entries such as "Suitable location" and "Stump", where a zero height can be a genuine record.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Location = "Foxrock-Carrickmines", Act_height | 2483 records; raw mean Act_height 8.72
- SRC_3670aa7c7878 | DLR.json, Location = "Foxrock-Carrickmines", Act_height > 0 | 2453 records; mean 8.83
- SRC_36c9e32d5795 | Analysis.md, paragraph 4 | DLR raw Act_height summaries use every matching numeric value, including zero, unless the question explicitly asks for a positive-only filter.

## 0b24a2ac-60dd-4a17-bbf0-da7128b24bb3

All 200 of the 200 features in the supplied 3D file tree-parts-view.geojson have baumteil = 'Stamm'. No. That does not show the full service has no crown models: the supplied file is a bounded native subset that must not be extrapolated to the full service, the 3D metadata says each tree model is split into trunk (Stamm) and crown (Krone), and the service's hits count is 300,258 features, exactly two per inventory point (150,129).

### Evidence
- SRC_2af3e1e5670c | inventory.geojson, FeatureCollection features (count) | 150,129 inventory records; locator values: 300,258
- SRC_3f651df50a11 | tree-parts-view.geojson, properties.baumteil (value counts) | Stamm 200
- SRC_48dbc4d94819 | tree-parts-count.xml, wfs:FeatureCollection@numberOfFeatures | service hits count numberOfFeatures=300258 (bauminventar_3d)
- SRC_9695810b87c3 | inventory-metadata.json, result.sszBemerkungen, sentence 'Diese Geometrie wird in den Stamm ...' | 3D processing splits a standard tree geometry into trunk (Stamm) and crown (Krone)
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Do not extrapolate a supplied view ...' | Supplied CAD and 3D views are bounded subsets; do not extrapolate a view to its full ser
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 2, sentence 'tree-parts-count.xml is an unchanged publisher hits ...' | tree-parts-count.xml is a publisher hits response, not a computed tree census

## 0bdc7a8d-544d-4251-9b80-a37f83565790

CG81TDJ17AXG has 8 address links: 5 from BAN and 3 from bdnb. 3 of its address links have no ban_id (59350_3411_00001, 59350_3411_00002 and 59350_3411_00004).

### Evidence
- SRC_c49f7085fa41 | Records.json, [rnb_id=CG81TDJ17AXG].addresses[].source and .ban_id | 8 address links: 5 from BAN, 3 from bdnb; 3 without ban_id; locator values: 00001; 00002; 00004; 3411; 59350
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 3 | "addresses contains known links, with id, optional ban_id, source, street fields, postal code and commune INSEE code."

## 0c038a49-9bfa-463e-8902-77cb2e8dadc9

For the North quay study, the mean raw DSM-DTM height difference is 2.9065 m over 1,300,914 selected pixels, and the mean after the admissibility filter (0 to 30 m inclusive, 1,297,509 pixels) is 2.9143 m. Their difference, computed before rounding, is 0.0078 m (the admissible mean is higher than the raw mean; raw minus admissible = -0.0078 m).

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700; locator values: 0.0078; 2.9065; 1,297,509; 1,300,914
- SRC_6341327af7f5 | surface.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | raw DSM-DTM values
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study
- SRC_4d4d5999b8ba | Analysis.md, paragraph 4 ('Raw height differences retain...') | only when a question asks for the admissible statistic, retain 0 <= DSM-DTM <= 30 m i

## 0c1794db-da2d-4452-b3a2-4e832094ddad

Total_Building_Area has 4 different values across the 812,636 data rows of the CSV (85.91, 91.66, 107.69, 130.81). No, it is not a suitable unique key: every value repeats (between 196,668 and 216,988 rows per value), and each value occurs with exactly one Building_Type (85.91 = Bungalow, 91.66 = Terraced, 107.69 = Semi Detached, 130.81 = Detached), so a join on it would match each value to many simulation rows. The CSV has no building identifier at all; the SourceNote describes physics-based simulations, not a municipal address census.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, column Total_Building_Area (column U), lines 2-812,637 | 4 distinct values across 812,636 rows; locator values: 85.91; 91.66; 107.69; 130.81; 196,668; 216,988
- SRC_63cc71defad6 | SourceNote.txt, sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus and constructio
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A22 and E22 | Total_Building_Area: The total area of the building, which is used for calculati

## 0c8afc53-a160-4849-b41f-cc627e853894

Yes, the mapped part of eThekwini (ethekwini_north_2021.tif, 2021 v200) contains Mangroves: 0.41 km² (5,469 cells), which is 0.02% of the 2,044.2 km² valid mapped area including water, so the value is not zero. These figures cover only the 79.98% of the eThekwini boundary inside ethekwini_north_2021.tif, not the whole municipality.

### Evidence
- SRC_a062e48f5968 | ethekwini_north_2021.tif, band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 95 | Mangroves (95): 5,469 cells, 0.41 km²; locator values: 2,044.2
- SRC_5150452c4fae | municipalities.geojson, features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²; locator values: 79.98; 2,044.2
- SRC_a062e48f5968 | ethekwini_north_2021.tif, raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011; locator values: All eThekwini statistics from ethekwini_north_2021.tif describe only the mapped part (about 80% of the municipality), not the whole municipality
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 3 | The eThekwini case supplies the northern WorldCover tile only.
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## 0d64fd67-bf44-49c9-848c-d40a7b176930

Using the approximate worst-case SID counts in the missing-data discussion (PDF page 14), SARAH-3 is missing about 1300 of 166536 hourly timestamps over its 19-year range, or 0.78%, and SARAH-2 is missing about 8670 of 140232 hourly timestamps over its 16-year range, or 6.18%. No, a clean ERA5LandPlus check would not justify saying that neither SARAH series contains gaps: the report found no NaN values in ERA5LandPlus but did find NaN values in the original files of both SARAH versions, inherited from the raw SARAH data, so neither series is gap-free, even though the report judges the gaps not critical.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'For SARAH-3, the higher number of SID ...' | SARAH-3 worst-case SID NaN ~1300 of ~166536 hourly stamps; locator values: 0.78
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'For SARAH-2 the higher number of SID ...' | SARAH-2 worst-case SID NaN ~8670 of ~140232 hourly stamps; locator values: 6.18
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'In short, no NaN values were found ...' | In short, no NaN values were found in the developed ERA5LandPlus dataset, but some...
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'The SARAH-2 and SARAH-3 datasets utilized by ...' | ...contain not available numbers (NaN), which are inherited from the raw SARAH datase...
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'Considering the available hourly values, the presence ...' | Considering the available hourly values, the presence of NaN values is not critical.
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'It should be noted that in PVGIS, ...' | ...be noted that in PVGIS, only the hourly timestamps are utilized and for this reaso...

## 0df244bf-c3f1-41e6-ab44-56cfe5df630c

No. Tilia is 264 of 838 park records (31.50%) and 174 of 395 street records (44.05%), so it is 12.55 percentage points more common in the street layer.

### Evidence
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, gattung | Tilia: 174 of 395 street records by gattung; locator values: … as denominator): park (Anlagenbäume) layer 264 of 838 = 31.50%; street (Straßenbäume) layer 174 of 395 = 44.05%
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, gattung | Tilia: 264 of 838 park records by gattung; locator values: … Tilia is NOT equally common in the two layers (difference 12.55 percentage points)

## 0e000229-2b6a-467a-9c84-5f79b7c5a2ce

No, the hourly export did not drop 29 February 2012 (2012-02-29) altogether: hour.csv has 23 hourly rows for that date, and the labels present are 0-3, 5-23; hour label 4 is absent. day.csv carries that date with cnt 1,834 rentals, which equals the sum of those 23 hourly rows.

### Evidence
- SRC_9653e8986c3b | hour.csv, dteday=2012-02-29, instant 10056-10078, hr column | 23 rows; absent hr 4; locator values: 1,834
- SRC_7824dbf4af25 | day.csv, dteday=2012-02-29, cnt | daily cnt 1834

## 0e42ae13-4308-4c6f-bac4-7bd52ffb0001

The absolute difference between level index 0 (Williams St entrance vic:rail:FGS_EN1) and level index -3 (platform 1, stop 10920) is 3. No, it cannot be called a 3-metre drop: the reading guide says level indices order levels and do not measure height, and levels.txt has no height or elevation field.

### Evidence
- SRC_9d999a4195e2 | stops.txt, stop_id=10920, level_id | level_id=Level -3; locator values: 10920
- SRC_9d999a4195e2 | stops.txt, stop_id=vic:rail:FGS_EN1, level_id | level_id=Level 0
- SRC_9d999a4195e2 | stops.txt, stop_id=vic:rail:FGS_LII, level_id | level_id=Level 0
- SRC_5c706a161653 | levels.txt, columns level_id, level_index, level_name | no height or elevation field
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 10 | Level indices order levels and do not measure height.

## 0e5910dd-11ac-4688-b476-8f80d528a572

The workbook gives Total_Building_Area the unit 'kWh/year' (ReadMe row 22). No, that unit cannot be used as a floor-area measure without further questions: 'kWh/year' is an energy-per-year unit, which contradicts the field's own description ('The total area of the building, which is used for calculating energy use per unit area') and the 'kWh/(m2*year)' unit of Energy_Use_Intensity, so treating the values (85.91, 91.66, 107.69, 130.81) as m² is an assumption that must be confirmed or stated explicitly.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, column Total_Building_Area (U), all data rows | 4 distinct values: 85.91, 91.66, 107.69, 130.81
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A22 and D22 | Total_Building_Area unit 'kWh/year', Input
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells E22 | Total_Building_Area: The total area of the building, which is used for calculating en; locator values: 85.91

## 0f0bc4fc-0b6f-4977-b12d-6566baaf2438

Table 2, 'Gender' gives n = 1,914, but its 2 rows (Male 921, Female 907) sum to 1,828, so 86 responses are unaccounted for (the Missing row has no count). The printed percentages are consistent with a denominator of 1,828 (Male 921 / 1,828 = 50.38%), not 1,914 (921 / 1,914 = 48.12%).

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 7, Table 2, block 'Gender' | Gender (n = 1914): Male 921, Female 907; locator values: Check: the rows sum to 1828, not the stated n = 1914 (gap 86, 86 response(s) unaccounted for); … 1828 (921 / 1828 = 50.38%, whereas 921 / 1914 = 48.12%)
- SRC_f2859e17ab7b | accra.pdf, page 6, section 'Results' | text describing 50.4%

## 0f22c57c-6c9e-4237-b4d1-e72411f4bdc7

The Fire Eng. Ho. is filled brown, which this map's key defines as adobe construction, so the fill encodes the building material, not its use. Its storey number and roof symbol are too small to read reliably from this scan, so check them on the image against the key, where the number gives the stories and the x, solid dot and open circle marks give the roof covering.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, grey=IRON, brown=ADOBE, green=SPECIALS
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, label 'Fire Eng. Ho.' at pixels x3826-3951, y7013-7113 | Fire Eng. Ho.: building fill, storey number, roof mark
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 10005598-b3b5-46e5-816e-94f0b4aab084

Scenario estimates: if the report's shares for its 200 high-risk Nairobi locations (55% of deaths and 53% of injuries, from its 2012-2018 early findings) applied to 1,000 road deaths and 2,000 injuries, about 550 deaths and 1,060 injuries would fall at those sites. These are hypothetical scenario figures built on the report's shares, not numbers reported for any real period.

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.13 (original p.14, printed p.11) | 200 high-risk locations in Nairobi = 55% of deaths, 53% of injuries (early findings, RTCs in Nairobi 2012-2018); locator values: … thetical totals from the question, not report data): deaths 1,000 x 55% = 550; injuries 2,000 x 53% = 1,060 would fall at the 200 sites
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 10441392-e0d0-4f31-8387-759905d7eb5f

Among the 2,045 register records whose strasse is exactly 'Uni Irchel, Winterthurerstr. 190', the most common genus (baumgattunglat) is Quercus with 323 records, ahead of Acer with 299.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190', properties.baumgattunglat (value counts) | most common genus Quercus: 323 records

## 104a966e-3b7d-4f38-bd2b-4850a6df4ca6

Yes. Corridor 119's model-world axis-aligned bounding rectangle is 288.42 m², while its modelled horizontal footprint is 63.84 m², so using the rectangle would overstate the floor area by 224.58 m², or 351.78% of the footprint.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSpace #7627 Name='119' (GlobalId 2yu9t5gFecDw4PK0F5sh2s), Body representation (IfcFacetedBrep), world coordinates | footprint 63.84 m², Z 14.30-17.30 m; locator values: 288.42; … for 119 would overstate the footprint: 288.42 - 63.84 = 224.58 m², i.e. 351.78% of the footprint (the space is not rectangular)
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 119: area label '63,8', flat '-'

## 108e75f2-6d91-40ab-9d74-e8f62b4e9b12

Yes: 281 Rue du Faubourg des Postes (address ID 59350_3312_00281) and 281 BIS Rue du Faubourg des Postes (address ID 59350_3312_00281_bis) are both linked to the same RNB building, 46JPDFD7KW3E.

### Evidence
- SRC_c49f7085fa41 | Records.json, addresses[id=59350_3312_00281] in [rnb_id=46JPDFD7KW3E] | 59350_3312_00281 (281 Rue du Faubourg des Postes) linked to 46JPDFD7KW3E
- SRC_c49f7085fa41 | Records.json, addresses[id=59350_3312_00281_bis] in [rnb_id=46JPDFD7KW3E] | 59350_3312_00281_bis (281 BIS Rue du Faubourg des Postes) linked to 46JPDFD7KW3E

## 117d1775-5e21-4216-be9f-93051de19297

On sheet 2, the Stage appears to be marked 2 (two storeys), while the Theatre number cannot be read reliably from this scan. No: the two parts carry different storey numbers, so they cannot both be labelled two-storey; the number written in a building is its stories, per the key.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, grey=IRON, brown=ADOBE, green=SPECIALS
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, label 'Stage' at pixels x1175-1392, y1953-2698 | Stage: building fill, storey number, roof mark
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, label 'Theatre' at pixels x1239-1403, y2217-2569 | Theatre: building fill, storey number, roof mark
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, storey number lettered beside the label 'Stage', pixels x1092-1291, y1868-1978 | Stage: marked 2
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 11a6a660-a758-4433-acb6-f394237db28b

3 of the 57 respondents said yes (5.3%) and 54 said no (94.7%) (Table 4, 'Improvement in physical health from use of green spaces').

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 10, Table 4, block 'Improvement in physical health from use of green spaces' | Improvement in physical health from use of green spaces (n = 57): Yes 3, No 54; locator values: 5.3; 94.7

## 11d58094-1c11-4694-b74e-08de597ed8b4

No. Matching passenger-stations.csv Id_Gare to the station GUID inside each StopPlace id of NeTEx_20261102.xml, 2,792 GUIDs are shared, 0 occur only in the CSV and 8 occur only in the XML (2,792 CSV rows versus 2,800 StopPlaces), so 8 GUIDs are on one side only. The shared GUIDs match one-to-one, but the CSV lacks 8 XML StopPlaces (Digne les Bains, Saléchan - Siradan, Luchon, Fondettes, Loures - Barbazan, Monaco - Monte-Carlo, Pont-de-Claix-L’Étoile, Marignac - Saint-Béat), so it is a subset of the XML's StopPlaces, not a complete copy.

### Evidence
- SRC_300616157ffd | passenger-stations.csv, column Id_Gare, rows 2-2793 | 2792 station rows, 2792 distinct Id_Gare; locator values: 2,800
- SRC_ab3be2a176cc | NeTEx_20261102.xml, StopPlace elements (station GUID embedded in @id, e.g. FR:39173:LMO:0258f2bb-139b-4108-9539-2a15fdae4ffb:LOC) | 2800 StopPlaces
- SRC_ab3be2a176cc | NeTEx_20261102.xml, StopPlace ids FR:04070:LMO:24f9b393-4c2d-4ffc-b0cd-4739d871ab0d:LOC (line 66430); FR:65398:LMO:5cfddae2-9a98-4773-9ec1-795e08407654:LOC (line 121269); FR:31042:LMO:72b86a83-9f07-47f9-af36-2ce15caa1ae4:LOC (line 244457); FR:37109:LMO:8495fc5d-4278-4c31-bbfc-1e76d77365da:LOC (line 267745); FR:65287:LMO:9183fd10-739f-4ffc-a74c-ab9ac457e949:LOC (line 35770); MC:99138:LMO:b1d68c2e-db5c-4112-bae5-62b622cad960:LOC (line 87715); FR:38317:LMO:b71226fd-fcbf-419e-8fcc-f51c8f509c9f:LOC (line 174629); FR:31316:LMO:cf894225-b0c5-4af8-a870-82a85af39729:LOC (line 56275) | 8 StopPlaces whose GUID is not an Id_Gare in passenger-stations.csv: Digne les Bains, Saléchan - Siradan, Luchon, Fondettes, Loures - Barbazan, Monaco - Monte-Carlo, Pont-de-Claix-L’Étoile, Marignac - Saint-Béat

## 121f2e2d-e6b2-4545-acda-2237faf3691c

The 2,389 concatenated stops.txt rows (966 in seremban_a.zip + 1,423 in seremban_b.zip) represent 2,265 distinct stop IDs, because 124 stop IDs appear in both archives with identical attributes. No, that is not the number of physical bus stops: many IDs are directional or bay variants with the same name and coordinates (only 1,336 distinct coordinate pairs), and parent_station is empty, so the feed does not group stop IDs into physical stops.

### Evidence
- SRC_625739440a7f | seremban_a.zip, stops.txt, stop_id column | 966 stop rows; locator values: 1,423; Verdict: No, 2,265 is a count of stop_id records, not physical stops; … are directional or bay variants sharing one name and point (1,336 distinct coordinate pairs, 884 distinct names; e.g. 10 AVENUE SQUARE: AVES_AVESR, AVES_AVES); parent_station is empty for every row, s …
- SRC_e4d02c4824ef | seremban_b.zip, stops.txt, stop_id column | 1,423 stop rows; locator values: 2,265
- SRC_e4d02c4824ef | seremban_b.zip, stops.txt, stop_id values also present in seremban_a.zip stops.txt (e.g. BPRHG_BPR1) | 124 shared stop_ids; 2,389 - 124 = 2,265 distinct stop_ids
- SRC_625739440a7f | seremban_a.zip, stops.txt, columns stop_lat, stop_lon and parent_station | 591 distinct coordinate pairs in this file (1,336 across both files); parent_station empty in all 966 rows
- SRC_e4d02c4824ef | seremban_b.zip, stops.txt, columns stop_lat, stop_lon and parent_station | 807 distinct coordinate pairs in this file (1,336 across both files); parent_station empty in all 1,423 rows
- SRC_625739440a7f | seremban_a.zip, stops.txt, rows with stop_id T1_T1R, T1_T51R, T1_505R, T1_T54R, T1_T60, T1_T60R, T1_53, T1_53R, T1_505 | 9 stop_ids named TERMINAL ONE share stop_lat 2.72152011, stop_lon 101.93715513

## 1253846b-a687-4337-8d9d-bd84c1e9100f

Choose North quay study and Inspection corridor: their total cost is 11,504.55 + 6,034.33 = 17,538.88 units, within the 23,000-unit budget, and together they cover 20,871.13 m² (exactly 20,871.125 m²) of distinct raw DSM-DTM >= 6 m area, with overlapping pixels counted once. The next-best affordable combination is North quay study + Northern pocket study (cost 11,504.55 + 7,353.73 = 18,858.28 units), covering 19,872.56 m² (exactly 19,872.5625 m²) of distinct raw DSM-DTM >= 6 m area (317,961 px); North quay study alone covers 19,654.38 m² (exactly 19,654.375 m²); Northern pocket study alone covers 218.19 m² (exactly 218.1875 m²).

### Evidence
- SRC_f717c60ec3d8 | AuditCosts.csv, feature_id=95c4250e-0f5e-451e-ae3b-43e00d23d466, hypothetical_audit_cost_units | North quay study cost 11,504.55; locator values: 6,034.33; 17,538.88; 20,871.125
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700; locator values: 3 + 19872.56 = 19872.5625; … ombinations: North quay study + Northern pocket study: cost 18,858.28, area 19,872.56 m²
- SRC_f717c60ec3d8 | AuditCosts.csv, feature_id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c, hypothetical_audit_cost_units | Inspection corridor cost 6,034.33
- SRC_6341327af7f5 | surface.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | union selection: 333,938 px >= 6 m
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c (properties.name=Inspection corridor) | Inspection corridor polygon geometry, EPSG:27700
- SRC_6341327af7f5 | surface.tif, band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | union selection: 333,938 px >= 6 m
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | terrain values subtracted for Inspection corridor

## 125fe809-2cb5-4372-9894-0e6558d72e10

Using the Lighting_Density of 7 W/m² from the first data record (CSV line 2), a hypothetical 160.5 m² space has an installed lighting power of 1,123.50 W (1.12 kW). Operated for 2,670 hours per year at full lighting power, that gives 2,999,745.00 Wh, or 2,999.75 kWh per year.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 2, column Lighting_Density | Lighting_Density = 7 W/m²
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A15 and D15 | Lighting_Density unit W/m²

## 12899bc7-a928-41e5-8743-cd0985234912

The pair with the greatest combined area within the 6,000 m² cap is CG81TDJ17AXG (4,002.49 m² (4,002.485 m² at three decimals)) and 46JPDFD7KW3E (987.18 m²), together 4,989.67 m² (4,989.665 m² at three decimals) of EPSG:2154 polygon footprint.

### Evidence
- SRC_19befa46a111 | Buildings.geojson, feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m² (4,002.485 m² at three decimals); locator values: 987.18; 4,989.67
- SRC_19befa46a111 | Buildings.geojson, feature id=46JPDFD7KW3E, geometry (MultiPolygon) | 46JPDFD7KW3E footprint in EPSG:2154 = 987.18 m²

## 129b49fc-d320-4d8a-b08c-860d597cd936

From the decoded coordinates, building 0503100000004563's complete closed LoD 1.2 solid encloses 675.0 m³ and its LoD 2.2 solid 582.1 m³. The LoD 2.2 mesh volume is therefore 92.9 m³ smaller, a 13.8% reduction relative to LoD 1.2. The building appears on more than one page with identical decoded geometry, so it is counted once.

### Evidence
- SRC_535ab8cab643 | 3dbag_page_a.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 1.2 Solid (12 faces), decoded vertices | closed-solid volume 675.0 m³; locator values: … LoD 1.2 (675.0 - 582.1); reduction relative to LoD 1.2 = 13.8%
- SRC_535ab8cab643 | 3dbag_page_a.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid (25 faces), decoded vertices | closed-solid volume 582.1 m³
- SRC_a3f4365c0e45 | 3dbag_page_b.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid (25 faces), decoded vertices | identical copy, volume 582.1 m³ (counted once)
- SRC_a3f4365c0e45 | 3dbag_page_b.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 1.2 Solid (12 faces), decoded vertices | identical copy, volume 675.0 m³ (counted once)

## 129e782e-be8c-4a6a-91e7-232f69932a7a

Leaving at or after 07:25 on Tuesday 3 November 2026, the earliest scheduled arrival at Nilai Sentral is 09:45: take the 07:30 N30B from Terminal Port Dickson (TPD_PD), arriving Terminal One at 08:27, then the 09:00 N50 from Terminal One (T1_T10), arriving Nilai Sentral at 09:45. The N50 and N52 departing at 08:30 leave only 3 minutes after the 08:27 arrival, so they break the 8-minute transfer rule.

### Evidence
- SRC_e4d02c4824ef | seremban_b.zip, stop_times.txt, trip_id=R1705041_T2, stop_sequence 1 (TPD_PD) to 58 (T1_T1R) | N30B dep 07:30 TERMINAL PORT DICKSON, arr 08:27 TERMINAL ONE
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705007_T7, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 09:00 TERMINAL ONE, arr 09:45 NILAI SENTRAL
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705007_T6, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 08:30 TERMINAL ONE, arr 09:15 NILAI SENTRAL
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705016_T3, stop_sequence 1 (T1_T1) to 46 (NS_57R) | N52 dep 08:30 TERMINAL ONE, arr 09:15 NILAI SENTRAL

## 12a9ebdb-ea69-446c-897e-41aefba64d56

The total charge for MT_162 on the rows labelled 2012-01-16, using the literal labels without shifting and excluding tax and fixed charges, is €2,143.24. Energy is each kW value divided by 4; the 28 labels from 00:00 to 06:45 use 1,575.29 kWh at €0.12/kWh (€189.03) and the 68 labels from 07:00 to 23:45 use 7,816.81 kWh at €0.25/kWh (€1,954.20), out of 9,392.10 kWh for the date; the total is rounded once at the end.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 28 labels 1,575.29 kWh at €0.12, 68 labels 7,816.81 kWh at €0.25; MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10 kWh; locator values: 189.03; 1,954.20; 2,143.24
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 12ab2471-7560-47ae-a8f6-0dd4976c9e2a

No bus route can be ranked or called the most dangerous per passenger journey from these files: the collision, vehicle and casualty tables contain no bus-route identifier and no passenger-journey (exposure) data, and the source guide says the data is not an exposure-normalised risk ranking or a source of route identities. To rank routes you would need the route of each bus vehicle and the passenger journeys per route; the files only show that 1,343 Metropolitan Police collisions in 2025 involved 1,361 bus or coach vehicle records.

### Evidence
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1432 (vehicle vehicle_type) | vehicle_type 11 = Bus or coach (17 or more pass seats); locator values: 1,343; 1,361
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_a1c476447c98 | dft-road-casualty-statistics-vehicle-2025.csv, vehicle_type=11, joined to collision police_force | 1,361 bus/coach vehicle records in 1,343 collisions
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, casualty_class, joined on collision_index (+ vehicle_reference for linked) | pedestrians: 308 in bus collisions, 286 linked to bus vehicles
- SRC_6ff2cf7300da | Analysis.md, paragraph 1 | analysis convention
- SRC_a1c476447c98 | dft-road-casualty-statistics-vehicle-2025.csv, header row (all columns) | no route or passenger-journey column
- SRC_ec619d0d86cc | SourceGuide.md, paragraph 3 | source population and limits

## 1340f4ba-e1a9-4847-97b4-ed0e52e4db50

Starting from the published 2025 cumulative net of 114,201 trees, adding 12,000 plantings and subtracting 350 removals gives a new net total of 125,851 trees. That would pass the 125,000 benchmark, being 851 trees above it. The added plantings and removals are hypothetical assumptions, not published observations.

### Evidence
- SRC_6eef62cb8980 | records.csv, annee=2025, solde_net_cumule | 2025 cumulative net = 114201; locator values: 125,851
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of net since 2020
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.modified | catalogue modified 2026-05-12T11:45:02+00:00
- SRC_1a80f3e7097f | SourceGuide.txt, paragraph 1 (flows, stock, negative removals, June 2025 update) | annual counts are flows; cumulative net is a stock; CSV stores removals negative; 2025 data updated June 2025

## 1372f704-3cc1-463f-bedf-146d8fe00b8a

No: none of the supplied files contains population or resident figures, park locations or a walking network; the boundary features carry only shapeGroup, shapeID, shapeISO, shapeName and shapeType, and the rasters hold land-cover class codes, so this cannot be calculated from the attached files. ProductNotes also says urban parks and sports grounds are not part of the Built-up class, and the legend has no park class, so parks cannot be picked out of the map either.

### Evidence
- SRC_5150452c4fae | municipalities.geojson, feature properties | fields: shapeGroup, shapeID, shapeISO, shapeName, shapeType
- SRC_c0bd49744fb1 | ProductNotes.txt, section 2 (Classification values) | Built-up includes buildings, roads and other constructed surfaces; urban parks and...

## 14703786-e833-4cc1-a684-241e4fe116a2

The Tree cover area should be 320.0 km², not roughly 449 km²: the 2021 v200 map has 4,492,815 Tree cover cells inside the City of Cape Town boundary, and 4,492,815 x 100 m² = 449.28 km², but the cells are 1/12000-degree cells whose WGS84 geodesic areas average about 71.2 m² here. The 100 m² shortcut overstates the area by 129.3 km² (40.4%).

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²; locator values: … m² here); the 100 m² shortcut overstates by 129.3 km² (40.4%)
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## 15328645-571a-404d-8048-fc1eff92d17a

No. Magenta's lift "ASC.PMR 1013 ASA5" (Voies 52 et 54 / terrasse médiane) carries status="active" in NeTEx_20261102.xml, but every one of the 2,543 equipment items in that file is "active", so the flag marks an inventoried item rather than a working state. The supplied equipment-status.csv gives this lift (id 003f7009-a023-452e-9eb2-5d8067b93abb, Magenta) the state KO, which status-metadata.json defines as "non fonctionnel" (not working), so it should not be recommended as a working lift in the frozen snapshot. The metadata adds that this state is updated every hour and is not contractual for availability.

### Evidence
- SRC_ab3be2a176cc | NeTEx_20261102.xml, LiftEquipment id=003f7009-a023-452e-9eb2-5d8067b93abb (line 190345) | ASC.PMR 1013 ASA5: status=active; locator values: 7009; 8067
- SRC_ab3be2a176cc | NeTEx_20261102.xml, status attribute of every Lift/Escalator/TravelatorEquipment element | status="active" on 2,543 of 2,543 equipment items
- SRC_5195dc68e716 | equipment-status.csv, Id_equipement=003f7009-a023-452e-9eb2-5d8067b93abb (line 1083), Etat de fonctionnement | ASC.PMR 1013 ASA5: KO; locator values: 7009; 8067
- SRC_74b554b1291a | status-metadata.json, metas.default.description | OK = fonctionnel, KO = non fonctionnel, Inconnu = état inconnu; state updated every hour, not contractual for availability

## 1677ccc8-6951-44b7-8b13-0139d3ceea54

The supplied files cover 1 January 2011 to 31 December 2012, and day.csv has 731 daily records, one per date. The yr code maps 0 to 2011 (365 records) and 1 to 2012 (366 records), as the Readme states. hour.csv holds 17,379 hourly records over the same period.

### Evidence
- SRC_9653e8986c3b | hour.csv, dteday column, instant 1 to 17379 | 2011-01-01 to 2012-12-31, 17,379 rows, 731 distinct dates
- SRC_7824dbf4af25 | day.csv, dteday column, instant 1 to 731 | 2011-01-01 to 2012-12-31, 731 rows
- SRC_7824dbf4af25 | day.csv, yr and dteday columns | yr=0: 2011-01-01 to 2011-12-31, 365 daily records; yr=1: 2012-01-01 to 2012-12-31, 366 daily records
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field yr | yr : year (0: 2011, 1:2012)

## 16ec7355-7068-46bb-9800-d824a862313a

Across the 6 published entries from 2020 to 2025, total plantings (gross) were 116,823 trees and total removals were 2,622, giving a net addition of 114,201 trees. Gross planting is larger than the net figure because removals are subtracted; the net matches the published 2025 cumulative net of 114,201.

### Evidence
- SRC_6eef62cb8980 | records.csv, annee=2020 to 2025, columns plantes_annuel, abattus_annuel | 6 entries: planted sum 116823, removed sum -2622; locator values: 114,201
- SRC_6eef62cb8980 | records.csv, annee=2025, solde_net_cumule | 2025 cumulative net = 114201; locator values: 116,823
- SRC_6eef62cb8980 | records.csv, annee=2020, plantes_annuel and abattus_annuel and solde_net_annuel and solde_net_cumule | 2020: planted 4005, removed -545, net 3460, cumulative 3460
- SRC_6eef62cb8980 | records.csv, annee=2025, plantes_annuel and abattus_annuel and solde_net_annuel and solde_net_cumule | 2025: planted 44635, removed -109, net 44526, cumulative 114201
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of net since 2020
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.modified | catalogue modified 2026-05-12T11:45:02+00:00
- SRC_1a80f3e7097f | SourceGuide.txt, paragraph 1 (flows, stock, negative removals, June 2025 update) | annual counts are flows; cumulative net is a stock; CSV stores removals negative; 2025 data updated June 2025

## 170daeee-4afd-4aab-970d-8caac61246d7

The mapped Tree cover area within the City of Cape Town boundary is 320.0 km² in the 2021 v200 map and 249.6 km² in the 2020 v100 map, so the 2021 figure is 70.4 km² larger, which is 28.21% of the older 2020 figure.

### Evidence
- SRC_64eab3416b2b | cape_town_2020.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10) in 2020: 3,505,179 cells, 249.59 km²; locator values: 28.21; 70.4; 320.0
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10) in 2021: 4,492,815 cells, 320.00 km²
- SRC_c0bd49744fb1 | ProductNotes.txt, section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, so a change in map...
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## 1724856f-448d-4a42-a653-a023f544c3cb

Energy_Use_Intensity is 616.90 kWh/(m2*year) on CSV line 4 and 41.45 on CSV line 3, so the change from line 4 to line 3 is -93.28% (a 93.28% decrease). No, the entire change cannot be attributed to the different HVAC_Efficiency (0.7 on line 4 vs 3.9 on line 3): 16 of the 22 ReadMe input parameters differ between the two simulation rows, including Floor_Insulation_U-Value (0.42 vs 0.15), Door_Insulation_U-Value (1.5 vs 0.81), Roof_Insulation_U-Value (1.42 vs 0.07), Window_Insulation_U-Value (2.4 vs 1.2), Wall_Insulation_U-Value (0.7 vs 0.35), so the effect of any single parameter is not isolated.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, lines 4 and 3, input columns | 16 of 22 ReadMe inputs differ; locator values: 0.07; 0.7; 1.5; 3.9
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, lines 4 and 3, column Energy_Use_Intensity | Energy_Use_Intensity: line 4 = 616.8982299518385, line 3 = 41.45145946263812; locator values: 93.28
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, lines 4 and 3, column HVAC_Efficiency | HVAC_Efficiency: line 4 = 0.7, line 3 = 3.9
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, lines 4 and 3, column Floor_Insulation_U-Value | Floor_Insulation_U-Value: line 4 = 0.42, line 3 = 0.15
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, lines 4 and 3, column Door_Insulation_U-Value | Door_Insulation_U-Value: line 4 = 1.5, line 3 = 0.81
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, lines 4 and 3, column Roof_Insulation_U-Value | Roof_Insulation_U-Value: line 4 = 1.42, line 3 = 0.07
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, lines 4 and 3, column Window_Insulation_U-Value | Window_Insulation_U-Value: line 4 = 2.4, line 3 = 1.2
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, lines 4 and 3, column Wall_Insulation_U-Value | Wall_Insulation_U-Value: line 4 = 0.7, line 3 = 0.35

## 178eba84-14c0-4ac7-9f1b-6e38e6fb578d

The highest simultaneous reported total of MT_125, MT_162 and MT_200 on the rows labelled 2012-01-16 is 1,605.64 kW at label 2012-01-16 18:45:00. Adding the separate maxima (MT_125 67.95 kW at 13:45, MT_162 622.48 kW at 09:30, MT_200 992.29 kW at 12:45) gives 1,682.72 kW, which is 77.08 kW (4.80%) higher, because the clients do not peak at the same label.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, columns MT_125, MT_162, MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | combined MT_125+MT_162+MT_200 on 2012-01-16: peak 1,605.64 kW at 18:45; locator values: Separate maxima: MT_125 67.95 kW at 13:45; MT_162 622.48 kW at 09:30
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_125, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_125 2012-01-16: highest 67.95 kW at 13:45, 96 rows
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: highest 622.48 kW at 09:30, 96 rows
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_200 2012-01-16: highest 992.29 kW at 12:45, 96 rows
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 17a24aeb-88ff-4a13-9570-eb4316b7021e

No, that combination does not make sense under the definitions: P011 covers low-consumption customers (mostly hot-water or individual cooking uses) using under 4 MWh per year, but the bill shows 125 MWh in a single month, about 31.25 times that annual level. The first thing to check is the customer's profile assignment (and that the MWh unit is right) before applying any P011 correction ratio. In any case the published February 2024 P011 ratio of corrected to raw consumption (1.136) is an aggregate over all P011 customers on the GRDF-France perimeter, not a customer-specific factor.

### Evidence
- SRC_caab194617f5 | correction_climatique_definitions_v2_pdf.pdf, page 4, section Profils, P011 | P011 definition: annual consumption threshold 4 MWh/year; locator values: Check: the bill's 125 MWh in a single month is 31.25 times the P011 annual level of 4 MWh/year in that definition, so the quantity and the profile are inconsistent: check the profile assignment (and …
- SRC_2c622d61f6e8 | records.csv, dataset correction_climatique_grdf, mois_annee=2024-02-01, columns ratio_consommation_corrigee_consommation_brute_profil_p011_grdf, ratio_correction_climatique_car_p011_grdf | February 2024 P011: corrected/raw 1.136, correction/CAR 1.128%
- SRC_caab194617f5 | correction_climatique_definitions_v2_pdf.pdf, page 5 | profile ratio definition
- SRC_caab194617f5 | correction_climatique_definitions_v2_pdf.pdf, page 4 | profile indicators: GRDF-France only
- SRC_dc100a94ccc0 | SourceGuide.txt, line 10 | No live household-level data are supplied.

## 17c8a8c6-6ca6-4f70-8002-b406a74cba4f

No. The model has 285 IfcSpace entities but 80 distinct nonblank flat-label values (AR_Ruum.722_Eluruumi_number, excluding the '-' placeholder carried by 40 spaces). Spaces are individual rooms, several of which share one flat label, and the distinct-label count is only indicative because labels are model entries, not verified dwellings, and can also be attached to non-residential spaces such as corridors.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, AR_Ruum.722_Eluruumi_number on every IfcSpace | 285 IfcSpace; 80 distinct flat labels, 40 '-'
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, row 16 (L16) | Korteri (eluruumi) number (mitteeluruumi vms korral "-") [vastavalt Määrus 57-le

## 17ec9b34-128e-422e-a46b-d7b2ec6dad1e

2 of the 100 records have a shape that is only a Point and still need an outline before their footprints can be measured: AFNXDGS3A76N and RPJ52H7SWNR2.

### Evidence
- SRC_c49f7085fa41 | Records.json, all 100 objects, field rnb_id | 100 building objects, 100 distinct rnb_id
- SRC_19befa46a111 | Buildings.geojson, geometry.type of every feature | 98 polygon shapes, 2 Point shapes
- SRC_19befa46a111 | Buildings.geojson, feature id=AFNXDGS3A76N, geometry | AFNXDGS3A76N shape is a Point
- SRC_19befa46a111 | Buildings.geojson, feature id=RPJ52H7SWNR2, geometry | RPJ52H7SWNR2 shape is a Point
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 1 | "Field meanings, paraphrased from the official API documentation linked in Collection.json: point locates a building in WGS84; shape is its representative geometry and can be a Point, Polygon or MultiPolygon."

## 185c14fc-4d8b-452b-a630-dce2fe7729a7

Typical use is best described by the median: in the 2024 England and Wales gas sample ('All dwellings', 18,942,019 dwellings) the median is 10,012.3 kWh and the mean is 11,191.4 kWh. The mean is 1,179.1 kWh higher, i.e. 11.78% above the median, because a minority of high users pulls the mean up (a right-skewed distribution).

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cells Y27, AL27, L27 | 2024 All dwellings gas: mean 11,191.4, median 10,012.3 kWh; locator values: 11.78; 1,179.1; 18,942,019
- SRC_68eec9486ea6 | SourceGuide.txt, line 5 | Means, medians, sample counts and population totals are different quantities.
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## 18983a50-4abf-437f-8869-6f52830e7391

No, the supplied DCC tabular export has no X/Y or latitude/longitude columns; its fields are ID, Age, Condition, Proximity, BuildingNumber, Street, Area, StemDiameter, Spread, Height and Species. 1,241 of the 15,962 DCC records have Street recorded as null.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Street is null | 1241 records; locator values: 15,962
- SRC_a9426f7d7b10 | DCC.json, record keys (all records) | fields: _id, ID, Age, Condition, Proximity, BuildingNumber, Street, Area, StemDiameter, Spread, Height, Species
- SRC_9478c20ac637 | DCC_metadata.json, result['Spatial Projection'] and result.resources[].format | projection IG(EPSG:10200); formats csv, shp.zip
- SRC_446335db0716 | SourceGuide.md, paragraph 4 | The selected exports contain tabular records;no coordinates have been invented.

## 18a9e136-04af-40c8-87e1-5508ab351834

No exact count is possible from the published distance bands (Table 3, 'Proximity of house to preferred green space', n = 57). The bands entirely below 150 m (<50m 13, 50–99m 4) give a minimum of 17, and the 100–199m band (10 respondents) straddles 150 m, so the maximum is 27.

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 8, Table 3, block 'Proximity of house to preferred green space' | Proximity of house to preferred green space (n = 57): <50m 13, 50 – 99m 4, 100 – 199m 10, 200 – 399m 12, ≥400m 18

## 19015b3f-d8b7-462e-b7c8-c78a8ce91cdb

In collision 2025010606376, casualty 1 is aged 0 and is recorded as a passenger, not the driver (casualty_class 2; bus or coach passenger: seated passenger). The associated vehicle 1 (Bus or coach (17 or more pass seats)) has a recorded driver age (age_of_driver) of 60, so the flagged age belongs to the casualty, not the driver, and the record should not be changed on that basis.

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, collision_index=2025010606376 | collision record
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1692 (casualty casualty_class) | casualty_class 2 = Passenger
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, collision_index=2025010606376, casualty_reference=1 | casualty_class 2, age 0
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1432 (vehicle vehicle_type) | vehicle_type 11 = Bus or coach (17 or more pass seats)
- SRC_a1c476447c98 | dft-road-casualty-statistics-vehicle-2025.csv, collision_index=2025010606376, vehicle_reference=1 | vehicle_type 11, age_of_driver 60
- SRC_6ff2cf7300da | Analysis.md, paragraph 1 | analysis convention

## 190c08e7-49a7-4188-b2ea-c1056051e2eb

All 285 spaces are marked heated (AR_Ruum.720_Köetav_pind = True) and 0 are explicitly unheated (False). No, this is not evidence of metered heating use: the field is a design flag stating whether a space is a heated area, and the files contain no meter or consumption data.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, AR_Ruum.720_Köetav_pind on every IfcSpace | True 285, False 0
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, row 14 (B14, L14) | 720_Köetav-pind: Kas tegemist on köetava pinnaga?

## 191501a2-bcbd-466c-809e-a67a8c352af8

Across the complete point file of 24,049,593 records, 727,810 records have code 21 (3.03% of 24,049,593). No, you cannot confidently rename code 21 from this packet: neither Analysis.md nor the publisher metadata defines the classification codes, and Analysis.md says not to infer a semantic label for an unexplained classification code; code 21 is also not a standard ASPRS LAS 1.2 class.

### Evidence
- SRC_f0fbee606ae6 | survey.laz, point records, classification field (all records) | 24,049,593 records; codes [1, 2, 7, 9, 21]; locator values: 3.03; 727,810
- SRC_4d4d5999b8ba | Analysis.md, paragraph 4 ('Raw height differences retain...') | do not infer a semantic label for an unexplained classification code; count actual po

## 1922f8cc-1712-4f2d-b74d-3e1d5ca54b8b

Take the 08:30 departure: the N50 (from T1_T10) and the N52 (from T1_T1) both leave Terminal One at 08:30 and reach Nilai Sentral at 09:15, so they tie.

### Evidence
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705007_T6, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 08:30 TERMINAL ONE, arr 09:15 NILAI SENTRAL
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705016_T3, stop_sequence 1 (T1_T1) to 46 (NS_57R) | N52 dep 08:30 TERMINAL ONE, arr 09:15 NILAI SENTRAL

## 19aaa756-f839-4c0a-b5e9-74e3f468d757

No. The 20,666 OsmRoad records are OSM elements, not separate roads: for example, the single street Hämeentie is stored as 159 separate way records and 5,277 records are point nodes rather than road segments (including 2,231 highway=street_lamp nodes), and 91 records are relations.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label OsmRoad, grouped by properties_json.osm_type | 20666 OsmRoad records: way 15298, node 5277, relation 91
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label OsmRoad, osm_type=node, properties_json.osm_highway | 5277 node records, e.g. highway=street_lamp 2231, highway=crossing 1871
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label OsmRoad, osm_type=way, properties_json.name=Hämeentie | 159 separate way records named Hämeentie
- SRC_37c01579003b | SourceGuide.md, paragraph 2 | Exact label membership matters: Building, OsmBuilding and OsmFeature are different ...
- SRC_37c01579003b | SourceGuide.md, paragraph 1 | It is not a new municipal survey.
- SRC_fe6123dfaea6 | Attribution.md, paragraph 6 | Challenge adaptation: the supplied SQLite file is a projection of the Helsinki graph, ...

## 19c14448-43f4-4a17-9571-c544b1cdb88b

No. The inventory's x and y are Swiss LV95 (EPSG:2056) coordinates in metres, while the GeoJSON coordinates are WGS84 longitude/latitude in degrees (EPSG:4326), so the two cannot be mixed in one distance calculation. Transform the longitude/latitude geometry to EPSG:2056 with x/y order as the reading guide specifies (this reproduces x and y to within 0.06 m) and then compute Euclidean metres for the 75 m test.

### Evidence
- SRC_2af3e1e5670c | inventory.geojson, feature bauminventar.1: geometry.coordinates and properties.x / properties.y | lon/lat 8.548822, 47.413622 vs x/y 2683783.95, 1252015.69; locator values: 4326; … reproduces properties x and y to within 0.044 m (x) and 0.062 m (y), so x/y are Swiss LV95 (EPSG:2056) metres while the geometry is longitude/latitude degrees
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'For hypothetical planar distance/area questions, transform ...' | Transform native lon/lat from EPSG:4326 to EPSG:2056 with x/y order and use Euclidean me

## 1ae0ebbd-e58a-4b76-8d0b-ca3981eea2c0

Treating the crowns of 00008100_0029b9f2 and 00008100_0029b9f6 as circles with their recorded diameters (both 22 m) and centres 8.92 m apart in EPSG:25833, the area covered by both circles is 189.39 m²; this is a planning approximation, not a measured canopy.

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres); locator values: 8.92; Area covered by both circles (intersection, lens) = 189.39 m² (unrounded 189.3890); … the plain sum 760.27 m² would double-count the shared 189.39 m²
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0029b9f2, kronedurch and gml:pos | 00008100_0029b9f2: kronedurch 22.0 m, point; locator values: 25833
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0029b9f6, kronedurch and gml:pos | 00008100_0029b9f6: kronedurch 22.0 m, point; locator values: 25833
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Question-defined circles and survey rules are explicit hypothetical calculations, not actual canopy polygons, measured shade or municipal policy.

## 1af4836b-738a-4c81-86c7-59930c609c8d

stops.txt has 2,868 rows: 778 stop/platform-coded rows (location_type 0 or blank; all 778 are blank here), 226 stations, 746 entrances/exits and 1,118 generic nodes. Its row count is not a count of boarding platforms because it mixes stations, entrances and pathway nodes with the stop/platform rows, and even those 778 rows include 224 rail replacement bus stops; only 526 carry a numbered platform code.

### Evidence
- SRC_9d999a4195e2 | stops.txt, column location_type, all rows | blank: 778, 1: 226, 2: 746, 3: 1118; locator values: 2,868
- SRC_9d999a4195e2 | stops.txt, column platform_code, rows with blank or 0 location_type | 526 numbered platform codes; 224 replacement-bus stops
- SRC_d06cdc5bef2e | stop_times.txt, column stop_id, distinct values | 553 distinct stop_ids served; locator values: 2,868
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 4 | Location types 0/blank,1,2,3 mean stop/platform,station,entrance,generic node.

## 1b5c617d-c179-4340-b0b6-fc2d616c3c39

The supplied CSV contains 8 client series (MT_003, MT_057, MT_125, MT_162, MT_200, MT_279, MT_347 and MT_370), while the original ElectricityLoadDiagrams20112014 dataset describes 370 clients.

### Evidence
- SRC_320634154ffe | PublisherMetadata.json, data.abstract and data.num_instances | This data set contains electricity consumption of 370 points/clients. num_instances = 370; locator values: 20112014
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, header row (line 1) | header: timestamp + 8 client columns
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 1b8082c9-8205-47c8-b0b7-ddc9151a6852

No: SourceGuide.txt says is_active concerns the RNB identifier and status describes the building's physical state, and the package adds no occupancy data, so is_active cannot be read as currently occupied. In these 100 records, is_active is true for all 100 and status is 'constructed' for all 100.

### Evidence
- SRC_c49f7085fa41 | Records.json, all objects, fields is_active and status | is_active true for all 100; status 'constructed' for all 100
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 2 | "is_active concerns the RNB identifier; status describes physical state."
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 4, sentence 4 | "No height, measured roof surface, occupancy or metered energy consumption is added."

## 1c02e517-afb6-4790-8cd9-56792cd47f0e

No. On a normal Saturday, Massiac - Blesle is open 06:35-18:50, i.e. 12 h 15 min (735 min, 12.25 h), while on a public-holiday Saturday it is open 10:40-21:55, i.e. 11 h 15 min (675 min, 11.25 h). On the holiday it closes 3 h 05 min later but opens 4 h 05 min later, so the holiday opening is 1 h 00 min (60 minutes, 1.00 h) shorter.

### Evidence
- SRC_fe5a1ab1b0b3 | station-hours.csv, Gare=Massiac - Blesle, UIC 0087734871, Jour=Samedi (line 3666), columns Horaire en jour normal and Horaire en jour férié | Samedi: normal 06:35-18:50, holiday 10:40-21:55; locator values: 1.00; 11.25; 12.25

## 1c7bc3e3-d5a5-49dd-9a44-cca55bdcf537

CG81TDJ17AXG has the largest measurable footprint, 4,002.49 m² (4,002.485 m² at three decimals) (planar area of its supplied polygon in EPSG:2154, holes excluded).

### Evidence
- SRC_19befa46a111 | Buildings.geojson, feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m² (4,002.485 m² at three decimals)
- SRC_19befa46a111 | Buildings.geojson, geometry of all Polygon/MultiPolygon features | 98 polygon footprints, total 17,085.10 m²

## 1d1103b2-a67f-4a14-b22f-993a3dad5ea9

12 register records lie within 75 m of WD-10651, anchor included, using Euclidean distance in EPSG:2056 with the boundary included (the farthest selected record is 70.99 m away and the nearest record outside the circle 117.77 m).

### Evidence
- SRC_6d18ee871a91 | register.geojson, all features within 75 m of WD-10651 (EPSG:2056) | 12 records within 75 m incl. anchor; locator values: 70.99; 117.77
- SRC_6d18ee871a91 | register.geojson, properties.baumnummer=WD-10651 (feature baumkataster_baumstandorte.28267) | anchor lon/lat 8.516043, 47.346903
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'For hypothetical planar distance/area questions, transform ...' | Euclidean metres in EPSG:2056, radius boundary included
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Hypothetical computations do not certify current ...' | Hypothetical computations do not certify current ground conditions

## 1d545a2a-0164-4267-b383-c765415ae5b2

Yes: transfers.txt has a trip-specific transfer_type 4 record from trip 02-ALM--73-T5-2212 to trip 02-BEG--73-T5-3613 at stop 11214 (Flinders Street Station), which permits an in-seat continuation, so the rider can remain on board. The incoming trip arrives at 15:40:00 and the onward trip departs at 15:44:00, a scheduled separation of 240 seconds (4 minutes).

### Evidence
- SRC_98d8b66003b6 | transfers.txt, from_trip_id=02-ALM--73-T5-2212, to_trip_id=02-BEG--73-T5-3613 | transfer_type=4 at stop 11214; min_transfer_time blank
- SRC_d06cdc5bef2e | stop_times.txt, trip_id=02-ALM--73-T5-2212, stop_id=11214, stop_sequence=14, arrival_time | incoming arrival 15:40:00; locator values: 11214
- SRC_d06cdc5bef2e | stop_times.txt, trip_id=02-BEG--73-T5-3613, stop_id=11214, stop_sequence=1, departure_time | onward departure 15:44:00; locator values: 11214
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 7 | A trip-specific type 4 transfer permits an in-seat continuation.

## 1d6a4082-81b1-4681-a180-6c133921a3b3

In the 2024 England and Wales gas sample, the mean for 'Detached' was 15,295.8 kWh against 6,591.3 kWh for 'Purpose built flat', so 'Detached' used 8,704.6 kWh more on average. 'Detached' divided by 'Purpose built flat' gives a ratio of 2.32.

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cells O27, V27 | 2024 mean gas: Detached 15,295.8, Purpose built flat 6,591.3 kWh; locator values: 2.32; 8,704.6
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## 1d73f7b8-7e34-441a-9f9e-3045a48836d1

No. The final record is labelled 2018/2019, a split-year period spanning parts of 2018 and 2019, and neither workbook nor the data dictionary states the start and end months of a period, so a January-to-December interval is not known. It should not be relabelled as calendar year 2019; keep the source label 2018/2019.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cell A42 | period label '2018/2019' (stored as text)
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, data title column | dictionary lists fields; no entry defines Year
- SRC_e7bcea2ef31f | CatalogueRecord.json, notes | This data is available from 1978 - 2019

## 1dc0217e-65ca-463e-8274-3f8a4417e15e

Between NeTEx_20261018.xml (2,537 equipment IDs) and NeTEx_20261102.xml (2,543), 7 equipment IDs were added and 1 disappeared, so the net change is +6 while 8 IDs differ between the editions. The 7 added IDs, by station: Strasbourg (lift 6a8db7e4-29bd-4927-807a-1f0227de36d5, lift da881130-45ca-4383-b96e-7e3032a17e2e); Herrlisheim (lift 918db26b-5dde-4e2c-ad5e-dff1d0c1e980, lift e73c5414-6e87-4b22-b1f8-ce6282ff8c15); Rémilly (lift 9bc7de30-7d88-4606-998d-1f98a07ddd04); Saint-Agne (lift a72a7b3c-6dcb-4e34-bec0-7b81b2b58f5d, lift ee54abbf-ef00-47a3-b403-c62c2a2ee8f2). The 1 disappeared ID, by station: Marseille Saint-Charles (escalator 'Esc mec - Définitivement arrêté', eeabf0ed-f141-46b5-8bfd-96b817fde4f6). The +6 is a net count of inventory IDs, not a number of installations: it hides 7 additions and 1 removal, and the XML carries no installation date, so an ID appearing in the newer file does not prove newly built equipment.

### Evidence
- SRC_ab3be2a176cc | NeTEx_20261102.xml, LiftEquipment id=6a8db7e4-29bd-4927-807a-1f0227de36d5 (line 156301, StopPlace Strasbourg); LiftEquipment id=918db26b-5dde-4e2c-ad5e-dff1d0c1e980 (line 101399, StopPlace Herrlisheim); LiftEquipment id=9bc7de30-7d88-4606-998d-1f98a07ddd04 (line 261934, StopPlace Rémilly); LiftEquipment id=a72a7b3c-6dcb-4e34-bec0-7b81b2b58f5d (line 137219, StopPlace Saint-Agne); LiftEquipment id=da881130-45ca-4383-b96e-7e3032a17e2e (line 156317, StopPlace Strasbourg); LiftEquipment id=e73c5414-6e87-4b22-b1f8-ce6282ff8c15 (line 101383, StopPlace Herrlisheim); LiftEquipment id=ee54abbf-ef00-47a3-b403-c62c2a2ee8f2 (line 137236, StopPlace Saint-Agne) | 7 equipment ids present in NeTEx_20261102.xml and absent from NeTEx_20261018.xml; locator values: 0227; 3032; 4383; 4606; 4927; 5414; 6282; 881130
- SRC_6afa987dea8c | NeTEx_20261018.xml, placeEquipments (Lift/Escalator/TravelatorEquipment @id) | 2,537 equipment ids
- SRC_ab3be2a176cc | NeTEx_20261102.xml, placeEquipments (Lift/Escalator/TravelatorEquipment @id) | 2,543 equipment ids
- SRC_6afa987dea8c | NeTEx_20261018.xml, EscalatorEquipment id=eeabf0ed-f141-46b5-8bfd-96b817fde4f6 (line 93258, StopPlace Marseille Saint-Charles) | 1 equipment id present in NeTEx_20261018.xml and absent from NeTEx_20261102.xml

## 1dcc2703-7442-4618-9ae2-35d2a178236c

Joining the workbook and data.csv on all eight features, 768 feature tuples match one-to-one, with no unmatched or duplicate tuples. By more than 1e-10, 1 Y1 cell differs (worksheet row 32: 6.366 in the workbook vs 6.37 in the CSV) and no Y2 cell differs, so the CSV is not an exact replacement for the workbook.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 2 to 769, columns A:J | 768 workbook data rows; locator values: … by more than 1e-10: 1 (worksheet row 32 (cell I32) = 6.366 vs CSV line 32 = 6.37, difference 0.004)
- SRC_a08b15340994 | data.csv, 768 records, columns X1..X8, Y1, Y2 | 768 CSV records
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, cell I32 | Y1 = 6.366
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 1e0748e7-b9ae-43cb-ae1d-a587a67e666d

No: the supplied WorldCover rasters are single-band categorical Map files that store only class codes, with no per-cell confidence or probability values, so the cells cannot be filtered to 90% confidence. According to ProductNotes, InputQuality is a separate product that counts Sentinel-1 and Sentinel-2 observations and the percentage of invalid Sentinel-2 observations, which describes the input data rather than class probabilities, and no InputQuality files are supplied.

### Evidence
- SRC_64eab3416b2b | cape_town_2020.tif, TIFF band count and tag product_type | 1 band, LandCover Map
- SRC_c0bd49744fb1 | ProductNotes.txt, section 3 (Map and InputQuality) | The distinct InputQuality product reports counts of Sentinel-1 and Sentinel-2...; These describe input observations, rather than per-cell posterior class probabilities.

## 1e95c9f4-c419-4e37-8ad5-2169b2d6b674

No. The publisher states that some clients were created after 2011 and that their consumption was then considered zero, so MT_370's zeros in 2011 and 2012 mark the period before it entered the series, not a customer operating with no demand. Its first positive value is at 2013-01-01 00:15:00 (8,086.49 kW).

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_370, timestamp 2013-01-01 00:15:00 (line 70178) | MT_370 first positive value: 8,086.49 kW
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_370, timestamp 2015-01-01 00:00:00 (line 140257) | MT_370 last positive value: 7,135.14 kW
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_370, timestamp 2013-11-16 08:15:00 to 2013-11-17 12:30:00 (lines 100834-100947) | MT_370 longest interior zero run: 114 rows
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 3, sentence 2 to sentence 3 | Some clients were created after 2011. In these cases consumption were considered zero.
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 1ed6a738-af9b-45ed-a5cb-c6e21b222150

On Wednesday 4 November 2026, 4 of the 2,746 active trips prohibit bicycles (bikes_allowed = 2 in trips.txt). The whole trip table has 134 bike-prohibited records, but it pools every service window and weekday pattern in calendar.txt (20261030 to 20261231) rather than the trips active on one day, so it would overstate that day's count by 130.

### Evidence
- SRC_26d049dc8687 | trips.txt, service_id in ['T5', 'T5+WD04_1', 'T5+WD07'], bikes_allowed=2 | 4 of 2,746 trips active on 20261104 prohibit bikes; locator values: 20261030
- SRC_26d049dc8687 | trips.txt, all rows, bikes_allowed=2 | 134 of 36,042 trip records prohibit bikes; locator values: 20261030; 20261231
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 1 | Apply weekday/service windows, then calendar-date additions/removals.
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 5 | Trip bike flag 2 prohibits bikes; wheelchair vehicle flag 1 indicates accommodation.

## 1f1d2109-a75a-4ebf-99fa-e502391cf8bd

Of the 34,324,760 cells inside the City of Cape Town boundary that are valid in both editions, 7,803,716 have a different label in the 2021 v200 map than in the 2020 v100 map, which is 22.73% of the jointly valid cells (22.73% by area).

### Evidence
- SRC_64eab3416b2b | cape_town_2020.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2020 V1.0.0 edition: 34,324,760 valid cells inside the boundary; locator values: 22.73; 7,803,716
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 2021 V2.0.0 edition: 7,803,716 of 34,324,760 cells (22.73%) differ from 2020
- SRC_c0bd49744fb1 | ProductNotes.txt, section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, so a change in map...
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## 1f2196ba-fa27-4423-a8ed-6f2d3859bd7b

The 71% figure is in the report, but it comes from early findings on road traffic crashes in Nairobi from 2012 to 2018: 71% of road-traffic-crash deaths there were pedestrians, not in Kenya as a whole. A headline that keeps the place and period right is: "71% of road traffic deaths in Nairobi in 2012-2018 were pedestrians."

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.13 (original p.14, printed p.11) | 71% of RTC deaths are pedestrians (early findings, RTCs in Nairobi 2012-2018)
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.6 (original p.7, printed p.4) | 2018: 54% of crashes involved a pedestrian
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 1f444700-349c-444f-8cc1-b5b3579dab55

Use the single latest cumulative entry, 114,201 trees (2025 solde_net_cumule), which is already the running net of trees planted minus trees removed since 2020. Adding every cumulative entry gives 281,360, which counts earlier years again in each later entry; the annual net entries sum to the same 114,201.

### Evidence
- SRC_6eef62cb8980 | records.csv, annee=2025, solde_net_cumule | 2025 cumulative net = 114201; locator values: 281,360
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of net since 2020
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.modified | catalogue modified 2026-05-12T11:45:02+00:00
- SRC_1a80f3e7097f | SourceGuide.txt, paragraph 1 (flows, stock, negative removals, June 2025 update) | annual counts are flows; cumulative net is a stock; CSV stores removals negative; 2025 data updated June 2025

## 1f485499-dc32-4bff-af25-19fbe1592e36

No. Certificates-2022.geojson has 22 features and certificates-2025.geojson has 42 features, but none of them has a usable geometry (every geometry is null, 0 usable in each file) and no CRS is declared, so the buildings cannot be located on a map from these files. Analysis.md warns not to infer missing geometries from a file extension; coordinates or addresses from another source would be needed.

### Evidence
- SRC_001ef98f058f | certificates-2022.geojson, features[*].geometry (FeatureCollection 'display_energy_certificate_2022.') | 22 features, 0 with geometry, 22 geometry null
- SRC_ed3535b00aaa | certificates-2025.geojson, features[*].geometry (FeatureCollection 'display_energy_certificate_dcc_2025.') | 42 features, 0 with geometry, 42 geometry null
- SRC_965feae5515b | Analysis.md, paragraph 4, sentence 5 | Do not infer missing units, geometries, fuel breakdowns or field definitions merely from…

## 1f683eb8-febb-44a9-a268-f5b235e82075

The actual all-row mean Energy_Use_Intensity over all 812,636 simulation rows is 215.53 kWh/(m2*year). Equal weighting of the 2 Weather_File group means (2030: 213.11 over 403,966 rows; Historical: 217.91 over 408,670 rows) gives 215.51, which is 0.01 lower than the all-row mean, because the groups have unequal row counts. Both figures are averages over simulation rows (parameter configurations), not over real buildings.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, columns Weather_File, Energy_Use_Intensity, lines 2-812,637 | 2030: n=403,966, mean 213.11; Historical: n=408,670, mean 217.91; locator values: 812,636; All-row mean Energy_Use_Intensity (812,636 rows, each row weighted equally) = 215.53 (unrounded 215.52621093854626); … weighting of the 2 group means = (213.11 + 217.91) / 2 = 215.51
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, column Energy_Use_Intensity, all data rows, lines 2-812,637 | all-row mean 215.53 over 812,636 rows; equal-weight of group means 215.51
- SRC_63cc71defad6 | SourceNote.txt, sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus and constructio

## 1f776d8e-f5a9-4305-9eac-40821f7c4ce3

Tree_code 607 has Act_height 15, Height 4 and Age 0. No, Age=0 does not establish that the tree was newly planted this year: Age is an integer code whose meaning the supplied metadata does not document, the record has Act_height 15, and the data is a 2019 inventory rather than a current record.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Tree_code = 607 (_id 1) | FID 0; Tree_code 607; Tree_locn "Back Garden of neighbouring hse"; Common_nam "Cypress spp"; Site_name "Kilcross Estate,Sandyford"; Location "Dundrum-Sandyford"; Act_height 15; Height 4; Act_spread 9; Spread 4; Trunk 4; Age 0
- SRC_2c9766a7c172 | DLR_metadata.json, result.notes | A dataset containing trees in the DLR area in 2019. This dataset is only a partial representation of the actual tree count within DLR and contains fields such as Location, Species, Height, Spread, Trunk and Age. Please note this data is for information purposes only and may not be an exact represen…
- SRC_36c9e32d5795 | Analysis.md, paragraph 4 | Report the recorded numerical statistic without inventing unit conversions or undocumented class-code meanings.
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | They are complete selected historic inventory resources, not an asserted current census of all living trees.

## 201d819f-40ab-4733-a725-23279afe68d2

No. Magenta's WheelchairAccess=true (with StepFreeAccess=true and MobilityImpairedAccess=partial) in NeTEx_20261102.xml is a single station-level flag, not a check of each route. In the supplied equipment-status.csv, 2 of the station's 5 lifts are not working: ASC.PMR 1014 ASA6 (Voies 51 et 53 / terrasse médiane, state KO) and ASC.PMR 1013 ASA5 (Voies 52 et 54 / terrasse médiane, state KO). The geometry cannot close the gap, because all 4 quays (Voie 54, Voie 52, Voie 51, Voie 53) carry exactly the StopPlace centroid as their coordinates ("Les coordonnées du quai sont ceux de la gare") and the XML publishes no path links between lifts and quays, so no source shows a working lift reaching each quay.

### Evidence
- SRC_ab3be2a176cc | NeTEx_20261102.xml, StopPlace FR:75110:LMO:b1fb9e27-f0db-46bf-a753-dd21a7e306e3:LOC AccessibilityAssessment (line 189548) | WheelchairAccess=true, StepFreeAccess=true, MobilityImpairedAccess=partial; locator values: … 1014 ASA6 [Voies 51 et 53 / terrasse médiane] and ASC.PMR 1013 ASA5 [Voies 52 et 54 / terrasse médiane]); 4 of 4 quays carry the station centroid as their coordinates; the XML publishes no path …
- SRC_ab3be2a176cc | NeTEx_20261102.xml, StopPlace FR:75110:LMO:b1fb9e27-f0db-46bf-a753-dd21a7e306e3:LOC equipmentPlaces: LiftEquipment ids d0408557-dc41-4dfb-8d17-7bc52f29bc5c (line 190158), 85874eb0-843e-44d6-b2ae-729cc194a0cb (line 190175), ce27072a-9f61-49d4-b705-6d8201b3579a (line 190192), 003f7009-a023-452e-9eb2-5d8067b93abb (line 190345), 283cbcc0-83e2-406f-b7ff-4906d6f0f92c (line 190362) | 5 lifts among 47 equipment items: ASC.PMR 1011 ASA3, ASC.PMR 1010 ASA2, ASC.PMR 1014 ASA6, ASC.PMR 1013 ASA5, ASC.PMR 1012 ASA4
- SRC_ab3be2a176cc | NeTEx_20261102.xml, element names used anywhere in the file | 0 path-link or access-space element types (PathLink, NavigationPath, AccessSpace, PathJunction) among the file's 44 element types
- SRC_5195dc68e716 | equipment-status.csv, Id_equipement=ce27072a-9f61-49d4-b705-6d8201b3579a (line 2211), Etat de fonctionnement | ASC.PMR 1014 ASA6: KO
- SRC_5195dc68e716 | equipment-status.csv, Id_equipement=003f7009-a023-452e-9eb2-5d8067b93abb (line 1083), Etat de fonctionnement | ASC.PMR 1013 ASA5: KO
- SRC_ab3be2a176cc | NeTEx_20261102.xml, Quay elements of FR:75110:LMO:b1fb9e27-f0db-46bf-a753-dd21a7e306e3:LOC (lines 190375-190456), Centroid and Description | 4 of 4 quay centroids = station centroid (48.87986, 2.35835); Description: Les coordonnées du quai sont ceux de la gare; locator values: ASC.PMR 1013 ASA5 = KO; Voie 51: lifts whose location text names it: ASC.PMR 1014 ASA6 = KO
- SRC_74b554b1291a | status-metadata.json, metas.default.description | OK = fonctionnel, KO = non fonctionnel, Inconnu = état inconnu; state updated every hour, not contractual for availability

## 20547dbd-ac17-4440-babf-6b5023697715

No. coverage.csv marks Outremont (code 15) as not included in the unified file, with 'données non disponibles' as its last delivery, but this package does contain outremont.csv, a separate Outremont export with 7,683 records. The catalogue also lists the resource 'Arbres publics - Outremont' (created 2025-09-26, last modified 2026-07-20), while the coverage table was last modified 2020-05-01, so its flag means Outremont is not in the consolidated file, not that no Outremont file exists.

### Evidence
- SRC_18ad7d6486a3 | outremont.csv, all data rows (ARROND = 15) | 7,683 data rows for Outremont
- SRC_802b7f615d88 | coverage.csv, row Numéro=15 (Outremont) | non; non; SIGMA; non; données non disponibles
- SRC_1da2ffe130b7 | catalogue.json, result.resources[5] | 'Arbres publics - Outremont', last_modified 2026-07-20
- SRC_1da2ffe130b7 | catalogue.json, result.resources[2].last_modified | coverage table last modified 2020-05-01

## 20560b39-7aed-4bee-a217-b49e57ffb3a7

For Thames Valley, the recorded serious-casualty count is 677, the severity-adjusted serious total is 734.04, and the signed change (adjusted minus recorded) is +57.04. The adjusted number should be described as a modelled estimate of serious casualties, the sum of record-level probabilities of being serious as if all police forces used injury-based reporting, not as a recorded count of serious casualties. The guidance adds that uncertainty is greater the larger the share of casualties assessed on the non-injury-based system (NIBRS), which is 58.22% of Thames Valley's casualty records; the record-level adjustment data were published alongside the 2022 annual report, and the Department is aiming to upgrade the adjusted figures to official statistics.

### Evidence
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, police_force=43 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Thames Valley: recorded serious 677, adjusted 734.04, fatal 58, IBRS 1548/3705; locator values: 57.04
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, rows 1712-1714 (casualty casualty_severity) | casualty_severity 1 = Fatal, 2 = Serious
- SRC_c7df263a4ff2 | dft-road-casualty-statistics-severity-adjustment-figure-guidance.txt, paragraph 3 | severity guidance: definition; severity guidance: fatal
- SRC_c7df263a4ff2 | dft-road-casualty-statistics-severity-adjustment-figure-guidance.txt, paragraph 10 | severity guidance: uncertainty; severity guidance: reliable
- SRC_c7df263a4ff2 | dft-road-casualty-statistics-severity-adjustment-figure-guidance.txt, paragraph 2 | severity guidance: context
- SRC_c7df263a4ff2 | dft-road-casualty-statistics-severity-adjustment-figure-guidance.txt, paragraph 16 | severity guidance: status
- SRC_6ff2cf7300da | Analysis.md, paragraph 4 | analysis convention

## 20abdd42-06bf-4526-a214-a71727cffccd

Recorded annual rentals (sum of daily cnt) were 1,243,103 in 2011 and 2,049,576 in 2012, an increase of 806,473 rentals, which is 64.88% growth with 2011 as the baseline.

### Evidence
- SRC_7824dbf4af25 | day.csv, yr=0 (instant 1 to 365), cnt column summed | 2011: 365 daily records, total cnt 1,243,103
- SRC_7824dbf4af25 | day.csv, yr=1 (instant 366 to 731), cnt column summed | 2012: 366 daily records, total cnt 2,049,576

## 23183b3d-bb34-42df-a4d5-d09b9675f65f

No: Built-up cells are 10 m land-cover cells that combine buildings, roads and other constructed surfaces in one class, and the files contain no road centrelines or road class, so they give an area (km²), not a road-network length.

### Evidence
- SRC_c0bd49744fb1 | ProductNotes.txt, section 2 (Classification values) | Built-up includes buildings, roads and other constructed surfaces; urban parks and...

## 235dcbfa-6b38-4c5e-9301-63433546329f

The leg vic:rail:BON_LI2 to 11229 disproves it: it is a lift (pathway_mode 5) to which pathways.txt assigns a traversal time of 60 seconds (1 minute). The full route is vic:rail:BON_EN3 to vic:rail:BON_BR1 walkway 36 s, vic:rail:BON_BR1 to vic:rail:BON_LI2 walkway 66 s, vic:rail:BON_LI2 to 11229 lift 60 s, 162 seconds (2 minutes 42 seconds) in total.

### Evidence
- SRC_4777e72e4288 | pathways.txt, pathway_id 11229_vic:rail:BON_EN3_walkway_0 | 11229 -> vic:rail:BON_EN3 legs total 36 s
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:BON_BR1_vic:rail:BON_EN3_walkway_1, vic:rail:BON_BR1_vic:rail:BON_LI2_walkway_1, vic:rail:BON_LI2_11229_elevator_1 | vic:rail:BON_EN3 -> 11229 legs total 162 s
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:BON_LI2_11229_elevator_1 | vic:rail:BON_LI2 to 11229: pathway_mode 5 (lift), traversal_time 60 s
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native traversal secon
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## 238b8e38-405e-4c37-85ba-0d6ad910cc3f

No. north.csv has 155 distinct Essence_Latin labels, but they are not all biological species: 'SANS REMPLACEMENT' (600 rows), 'A CHOISIR' (195 rows), 'VACANT' (78 rows) are placeholders with a blank Sigle (no species code), not taxa ('SANS REMPLACEMENT' means 'without replacement' (a site with no tree replanted); 'A CHOISIR' means 'to be chosen' (species not yet selected); 'VACANT' means 'vacant' (an empty planting site)). The remaining labels also mix taxonomic levels, with 7 genus-only labels, 9 unidentified 'SP.' labels and 66 cultivar, variety or hybrid labels, so the labels must be cleaned and collapsed to genus + species (roughly 86 names) before counting species.

### Evidence
- SRC_ed743ed98277 | north.csv, column Essence_Latin, distinct values | 155 distinct Essence_Latin labels
- SRC_ed743ed98277 | north.csv, column Essence_Latin = SANS REMPLACEMENT / A CHOISIR / VACANT | SANS REMPLACEMENT 600 rows; A CHOISIR 195 rows; VACANT 78 rows

## 23b0c7c2-3fd8-46a8-970e-af685f9921e2

No, severity adjustment decreases the Hampshire serious-casualty total. For Hampshire, the recorded serious-casualty count is 949, the severity-adjusted serious total is 905.89, and the signed change (adjusted minus recorded) is -43.11.

### Evidence
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, police_force=44 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Hampshire: recorded serious 949, adjusted 905.89, fatal 37, IBRS 1632/4304; locator values: 43.11
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, rows 1712-1714 (casualty casualty_severity) | casualty_severity 1 = Fatal, 2 = Serious
- SRC_c7df263a4ff2 | dft-road-casualty-statistics-severity-adjustment-figure-guidance.txt, paragraph 3 | severity guidance: definition; severity guidance: fatal
- SRC_c7df263a4ff2 | dft-road-casualty-statistics-severity-adjustment-figure-guidance.txt, paragraph 10 | severity guidance: uncertainty; severity guidance: reliable
- SRC_6ff2cf7300da | Analysis.md, paragraph 4 | analysis convention

## 23c0498d-d5fd-438d-a182-75910d3f0cc9

PVGIS 5.3 was released on 22 September 2024 (PDF page 13), and the latest data year included in that release is 2023, because its solar radiation and meteorological datasets were extended up to the year 2023.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence 'PVGIS 5.3 was released on 22 September ...' | PVGIS 5.3 was released on 22 September 2024 [2].
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence '— Update and extension of the temporal ...' | ...ate and extension of the temporal coverage of the solar radiation and meteorologica...
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 23 (printed p. 21), section 6 Summary and Conclusions, sentence 'This included the extension of the temporal ...' | ...on and meteorological datasets up to the year 2023 (the coverage is now 2005 to 202...

## 241eb132-9788-4a3c-b0a4-0e608bed67b1

In section 3.1 Internet Access (PDF page 12), the share of PVGIS visitor traffic from Europe goes from 69% last year to 54% now, a change of -15.00 percentage points, or a relative change of (54 - 69) / 69 = -21.74%. This is the report's traffic measure, the share of PVGIS website visitors by IP origin (Figure 6, PDF page 12), not the share of European citizens using solar.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 12 (printed p. 10), section 3.1 Internet Access, sentence 'A large amount still originate from IPs ...' | Europe share now 54%, last year 69%; locator values: 3.1; Change in percentage points = 54 - 69 = -15.00 percentage points; Relative change = (54 - 69) / 69 x 100 = -21.74%
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 12 (printed p. 10), section 3.1 Internet Access, sentence 'Figure 6 Geographic breakdown of sources of ...' | Figure 6 Geographic breakdown of sources of visitors to the PVGIS website in 2024; locator values: 3.1
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence '2 Unique visitors refer to all views ...' | 2 Unique visitors refer to all views occurring from the same IP address per day, in...; locator values: 3.1

## 24e7193a-c829-4015-bb02-c38a492ab016

For X1 = 0.74, X6 = 2 and X7 = 0.4, the smallest Y2 is 16.08, at X8 = 3 (row 650), with no tie.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 554, 602, 650, 698, 746, columns A:J | X1 = 0.74, X6 = 2, X7 = 0.4: 5 rows; locator values: 16.08
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 554, 650, columns A:J | Y2 min 16.08, max 16.94 in subset
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 25902f49-b821-486a-979e-45bb375fe481

No. The dictionary defines Coord_X and Coord_Y as the x and y of the location's centre point in the Québec MTM zone 8 projection (NAD83), which are projected coordinates in metres, while longitude and latitude are separate fields in WGS 84. Treat Coord_X/Coord_Y as MTM eastings and northings and reproject them, or use the Longitude and Latitude fields, before mapping.

### Evidence
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, Dictionnaire des données, field Coord_X | Coord_X: Coordonnée x du point central de l’emplacement
- SRC_38ac8a9325e9 | dictionary.pdf, page 3, Dictionnaire des données, field Longitude | Longitude: Position géographique longitude (WGS 84)
- SRC_38ac8a9325e9 | dictionary.pdf, page 3, Dictionnaire des données, field Latitude | Latitude: Position géographique latitude (WGS 84)
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, fields Coord_X and Coord_Y, Projection | Projection : Québec Modified Transverse Mercator (NAD83) – Québec MTM Zone 8.

## 25f916dc-8087-4e0f-b415-f3402b9d4598

No: hour.csv has 3 recorded hourly rows with weathersit 4 (26 January 2011 hour 16: 36 rentals; 9 January 2012 hour 18: 164 rentals; 21 January 2012 hour 1: 23 rentals), all with rentals, and their mean cnt is 223 / 3 = 74.33 rentals per hour. As evidence this is limited: only 3 examples are too few for a reliable estimate, they cover recorded hours only (no row in hour.csv has cnt 0, the minimum is 1, and 165 date-hours have no row, so the recorded rows cannot show an hour without rentals), and an association with the weather label does not show what the weather causes.

### Evidence
- SRC_9653e8986c3b | hour.csv, weathersit=4, instant 586, 8855, 9124 | 3 rows, mean cnt 74.33
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field weathersit | 4: Heavy Rain + Ice Pallets + Thunderstorm + Mist, Snow + Fog
- SRC_9653e8986c3b | hour.csv, cnt column, all 17,379 rows | minimum cnt 1, 0 rows with cnt 0
- SRC_9653e8986c3b | hour.csv, dteday and hr columns grouped by date | 165 absent date-hour pairs on 76 dates

## 260fc976-4d30-495c-8875-3cf11eb8f533

189,376 teaching-grid cells have a maximum-grid value but no class-2 value; at 9.29 m² per 10 by 10 US-survey-foot cell that is 175.94 ha (1,759,367.65 m²). No, a blank class-2 cell does not mean the ground elevation is zero: it means no eligible bare-earth (class 2) record fell in that cell (for example, 186,276 of these cells contain water returns), and the grids are not interpolated or gap-filled, so the ground elevation there is unknown (NaN), not 0.

### Evidence
- SRC_ab27302fdbf5 | eligible_max_elevation_ftUS.tif, band 1, all 452 x 452 cells (NaN = no value) | 202,361 cells with a value; locator values: 9.29; 175.94; 189,376; 1,759,367.65; Of those 189,376 cells, 186,276 contain eligible class 9 (water) records; none contains an eligible class-2 record, which is why the class-2 grid is blank there
- SRC_eef2ede17e57 | class2_min_elevation_ftUS.tif, band 1, all 452 x 452 cells (NaN = no value) | 12,985 cells with a value; rest NaN
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 'Teaching grids' | No interpolation or gap-filling is performed.

## 26d00e48-fad6-4314-8386-2196ae87aafa

Yes. Assuming the Total_Building_Area value 107.69 is in square metres, the formula on CSV line 2 gives (13009.29/0.8 × 1.1 + 6813.844 × 1.83)/107.69 = 281.89 kWh/(m2*year), which matches the reported Energy_Use_Intensity of 281.89 (281.8934745101681) to two decimals.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 2, columns HVAC_Efficiency, Total_Building_Area, Total_Heating_Energy, Total_Electricity_Energy, Electricity_Primary_Conversion_Factor, Heating_Primary_Conversion_Factor | values HVAC_Efficiency=0.8, Total_Building_Area=107.69, Total_Heating_Energy=13009.29, Total_Electricity_Energy=6813.844, Electricity_Primary_Conversion_Factor=1.83, Heating_Primary_Conversion_Factor=1.1; locator values: … = 281.8934745101681 → 281.89 (HALF_UP, 2 decimals)
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 2, column Energy_Use_Intensity | Energy_Use_Intensity = 281.8934745101681

## 283d15fb-fb85-4643-8cdf-1453355d1e27

In this current.csv snapshot, 219,419 records are street trees (INV_TYPE R) and 116,876 are off-street trees (INV_TYPE H), for a total of 336,295 records; these are counts of records in the supplied file, not a census of trees on the ground.

### Evidence
- SRC_0de361fa3c73 | current.csv, column INV_TYPE, value counts over 336,295 data rows | R 219,419, H 116,876; locator values: 336,295
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, Dictionnaire des données, field Invent / INV_TYPE | Invent / INV_TYPE: Type d’arbre inventorié : H pour Hors rue R pour arbre de Rue

## 285f7282-a4d8-498b-bc20-9cea80403f10

The reported average FBE claims figure went from 96,541 in 16/17 to 103,378 in 17/18, an absolute increase of 6,837 and a percentage increase of 7.08% relative to 16/17.

### Evidence
- SRC_023c01f251ef | annual-free-basic-electricity-claims.xlsx, sheet Sheet1, cells B10 and B11 | 16/17 = 96,541, 17/18 = 103,378; locator values: 7.08; 6,837

## 289a8f13-c14b-488c-a596-9304a5e0253e

Foxrock-Carrickmines has 2,483 DLR records with a raw mean Act_height of 8.72, while Ballinteer-Marley has 823 records with a raw mean of 9.24. Foxrock-Carrickmines has more records, and Ballinteer-Marley has the higher mean.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Location = "Ballinteer-Marley", Act_height | 823 records; raw mean Act_height 9.24; locator values: Comparison: Foxrock-Carrickmines has more records (2483 vs 823)
- SRC_3670aa7c7878 | DLR.json, Location = "Foxrock-Carrickmines", Act_height | 2483 records; raw mean Act_height 8.72
- SRC_36c9e32d5795 | Analysis.md, paragraph 4 | DLR raw Act_height summaries use every matching numeric value, including zero, unless the question explicitly asks for a positive-only filter.

## 289b4695-f1ec-41fd-85a7-6d55aa8fa619

10 supplied buildings have a BDNB external reference but no BD Topo reference: 9P9Q7A1KN78Z, SBSZGGYHDNFJ, AFNXDGS3A76N, CZ5GSPZNRB2T, WNP8P15PAA4H, V4EHWNB6TMTE, 6EPSJNF96AH7, 5VZKNY7G7FFG, GF5NDPT3BSQ3 and RPJ52H7SWNR2.

### Evidence
- SRC_c49f7085fa41 | Records.json, all objects, ext_ids[].source | 10 buildings with bdnb but no bdtopo ext_id

## 29422909-83f4-4887-9623-716219cde8dc

For July 2026 (Définitive version), corrected consumption of 5,442 GWh minus raw consumption of 5,386 GWh gives +56 GWh, while the separately published correction is +55 GWh, a mismatch of 1 GWh (the computed difference is larger). The source files do not state a reason for the difference.

### Evidence
- SRC_2c622d61f6e8 | records.csv, dataset correction_climatique_grdf, mois_annee=2026-07-01, columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf, version | July 2026: raw 5386, corrected 5442, correction 55 GWh
- SRC_caab194617f5 | correction_climatique_definitions_v2_pdf.pdf, page 5 | definition of the correction column
- SRC_dc100a94ccc0 | SourceGuide.txt, line 4 | Keep the publisher's column names, reference periods and provisional/final version field

## 29606bcf-e0b7-438f-85e9-64ab9c184633

In the crowdsourcing work (X/Twitter, Nairobi, 2012-23), 45,000 of the 870,000 transport-related tweets were crash reports, about 5.17%. Those 45,000 crash reports represented 30,000 distinct crashes, so about 1.50 reports per distinct crash (the three counts are 870,000 tweets, 45,000 crash reports and 30,000 unique crashes).

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.8 (original p.9, printed p.6) to excerpt p.9 (original p.10, printed p.7) | 870,000 tweets; 45,000 crash reports; 30,000 unique crashes; locator values: … reports as share of transport tweets = 45,000 / 870,000 = 5.17% (5.1724%); Reports per distinct crash = 45,000 / 30,000 = 1.50
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 29bf25fc-b81d-4fbc-83c2-fb6a89cc2823

No. The model only holds design flags (285 of 285 spaces marked heated in AR_Ruum.720, plus the 721 room-temperature flag) and custom area labels, with no metered or billed energy, kWh values, heating-system or climate data, or energy rating, so annual heating consumption or an energy-efficiency rating cannot be derived. The source guide also states: "The workbook describes modelling requirements and examples; the IFC is a separate exported model. Neither is a current operational certificate."

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, AR_Ruum.720_Köetav_pind on every IfcSpace | True 285, False 0
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, row 14 (B14, L14) | 720_Köetav-pind: Kas tegemist on köetava pinnaga?
- SRC_cac67f78bb13 | SourceGuide.txt, scope sentence | The workbook describes modelling requirements and examples; the IFC is a separate export

## 29d0ff6c-c085-4545-a9e0-754b60b6c803

54,562 paired valid pixels have a negative DSM-minus-DTM value, which is 0.34% of the tile's 16,000,000 valid pairs. They are kept as negative raw differences (down to -4.67 m), not set to zero, as Analysis.md requires raw height differences to retain negative and extreme values.

### Evidence
- SRC_6341327af7f5 | surface.tif, band 1, full 4000x4000 grid, minus terrain.tif band 1 | 54,562 of 16,000,000 pairs < 0 m; locator values: 4.67
- SRC_4d4d5999b8ba | Analysis.md, paragraph 4 ('Raw height differences retain...') | raw height differences retain negative and extreme values (they are kept, not set to

## 29d5566f-c795-4b6c-a2d5-2097b25ccbea

The daily and hourly files reconcile: day.csv and hour.csv both total 3,292,679 rentals, and there are 0 dates (of 731) where the daily cnt differs from the sum of that date's hourly cnt, even on the dates with absent hours.

### Evidence
- SRC_7824dbf4af25 | day.csv, cnt column, all rows | sum cnt = 3,292,679
- SRC_9653e8986c3b | hour.csv, cnt column, all rows (summed by dteday) | sum cnt = 3,292,679

## 2a717a40-0b32-4bc8-a17c-58d405f5bc64

The argument leaves out the hours just before the curfew: the report finds that curfews cut crashes during curfew hours, but these reductions can be fully offset by an increase in crashes in the hours before the curfew, when people rush to get home, a behavioural response of higher driving speeds that raises crash rates. So fewer crashes during curfew hours does not show that curfews reduced crashes overall; the pre-curfew rise has to be counted too.

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.27 (original p.28, printed p.25) | curfew-hour reductions can be fully offset by more crashes just before curfew; spillover: higher speeds before curfew
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 2a8b8787-8241-471b-8632-719c37740344

No. 27.52 is the stored HighestRoof value (also stored as LowestRoof and BREC_BuildingHeightNN), a roof elevation on the same vertical scale as the stored GroundLevel of 3.39, not the height of Lautatarhankatu 10 above ground. Use the recorded height (measured_height) of 24.13 m, which equals HighestRoof 27.52 minus GroundLevel 3.39.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: measured_height, measured_height_uom, highestroof, lowestroof, groundlevel, brec_buildingheightnn, bbox_min_z, bbox_max_z | measured_height=24.13, highestroof=27.52, groundlevel=3.39
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Source identity, match metadata, reported heights, envelope coordinates and ...

## 2b40448a-dccc-422d-bf6b-6f8a04e1318a

The figure 308 is the collision-level count: 308 pedestrian casualties were in Metropolitan Police collisions involving a bus or coach (casualties joined on collision_index only), while 286 pedestrian casualties are linked to the bus or coach vehicle record itself (joined on collision_index and vehicle_reference). The difference is 22 pedestrians.

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1432 (vehicle vehicle_type) | vehicle_type 11 = Bus or coach (17 or more pass seats)
- SRC_a1c476447c98 | dft-road-casualty-statistics-vehicle-2025.csv, vehicle_type=11, joined to collision police_force | 1,361 bus/coach vehicle records in 1,343 collisions
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, casualty_class, joined on collision_index (+ vehicle_reference for linked) | pedestrians: 308 in bus collisions, 286 linked to bus vehicles
- SRC_6ff2cf7300da | Analysis.md, paragraph 1 | analysis convention

## 2bbd6309-d3ca-4458-b22d-11e2702ad6b4

After trimming spaces, 6,060 of the 16,235 DLR records have nonblank Location text, which is 37.33% of the full export.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Location, trimmed nonblank | 6060 of 16235 records; locator values: 37.33
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | A null-only check differs from a trim-aware missing-text check.

## 2c2bb10d-2a8e-490a-b2f0-585e9705eb39

For MT_162 on the rows labelled 2012-03-25, the mean of all 96 reported values is 164.34 kW, while the mean after dropping the 8 zero values (88 values left) is 179.28 kW, 14.94 kW higher. No, they do not measure the same thing: the first is the average power over the whole date label including zero rows, the second only over intervals with non-zero readings; on this March clock-change day the zeros include the 01:00 to 02:00 hour that the publisher fills with zeros for all points.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-03-25 00:00:00 to 2012-03-25 23:45:00 (lines 43105-43200) | MT_162 2012-03-25: 8 zero rows of 96, mean 164.34 kW, mean excl. zeros 179.28 kW; locator values: … values 179.28 kW; dropping zeros raises the mean by 14.94 kW (9.09%)
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 4, sentence 3 | Every year in March time change day (which has only 23 hours) the values between 1:00 am
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 2ce7e6d7-3a30-4861-9815-656821dacf41

14 parcel links were returned for S9A8TZSDNXME; parcel 59350298AD0274 covers the largest share of its building geometry, 92.09% (bdg_cover_ratio 0.9209).

### Evidence
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=S9A8TZSDNXME].plots | 14 plots; largest 59350298AD0274 ratio 0.9209; locator values: 92.09
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 6 | "bdg_cover_ratio is the share of the building covered by that parcel, not the share of parcel area built on."

## 2d0f79df-75d4-4f3c-9b11-d956696b675e

No: the files hold only system-wide hourly and daily rental counts with calendar and weather fields (the Readme says the data were aggregated on an hourly and daily basis), with no station identifier, station location or bike-availability field. We would still need a station list with coordinates, the number of bikes available at each station at 08:00, the resident's location and walking routes to the stations, and ideally trip records with start and end stations.

### Evidence
- SRC_9653e8986c3b | hour.csv, header row | columns: instant, dteday, season, yr, mnth, hr, holiday, weekday, workingday, weathersit, temp, atemp, hum, windspeed, casual, registered, cnt (no station, location or availability column)
- SRC_7824dbf4af25 | day.csv, header row | columns: instant, dteday, season, yr, mnth, holiday, weekday, workingday, weathersit, temp, atemp, hum, windspeed, casual, registered, cnt (no station, location or availability column)
- SRC_486d9b9703eb | Readme.txt, section Data Set | data aggregated on hourly and daily basis

## 2d348a43-192f-4cd9-9e84-1c18222f6157

The North quay study polygon has a geometric area of 81,306.89 m² in EPSG:27700, while its centre-selected raster support is 1,300,914 pixels x 0.0625 m² = 81,307.13 m² (exactly 81,307.125 m²), a difference of 0.235 m² (the support is larger than the polygon). No, that is not necessarily a projection mistake: both areas are in the same EPSG:27700 metre grid, and Analysis.md treats a geometric polygon area and a centre-selected raster support area as different measurements, because whole boundary pixels are kept or dropped according to their centres.

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700; locator values: 0.0625; 81,306.89; 1,300,914
- SRC_6341327af7f5 | surface.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | selected pixel count; locator values: The support area counts whole 0.25 m pixels whose centres fall in the polygon, so boundary pixels are gained or lost; a small discretisation difference is expected
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study
- SRC_4d4d5999b8ba | Analysis.md, paragraph 3 ('For raster analysis, read...') | a geometric polygon area and centre-selected raster support area are different measur

## 2d756935-26c9-4eca-9350-06fd05f9c543

8 returned tree points lie within 20 m of park tree 00008100_0014f10e (planar distance in the projected CRS, boundary included), counting the centre tree: 8 park and 0 street records.

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0014f10e, gml:pos | centre 00008100_0014f10e E 391969.38 N 5820205.05
- SRC_05a9394d05c7 | anlagenbaeume.gml, gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, gml:pos | 8 of 838 anlagenbaeume points within 20 m of 00008100_0014f10e: 00008100_0014f10e 0.00 m, 00008100_0014f134 5.67 m, 00008100_0014fbed 5.81 m, 00008100_0029ded7 11.22 m, 00008100_0014f147 11.63 m, 00008100_0029ded5 12.19 m, 00008100_0029ded2 18.93 m, 00008100_0029ded8 19.30 m; nearest outside 000081…
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, gml:pos | 0 of 395 strassenbaeume points within 20 m of 00008100_0014f10e; nearest outside 00008100_0014fbf0 41.74 m

## 2e6b0310-f051-44c2-bfc8-6950df0cff75

Across the two layers there are 94 distinct native art_bot labels and 36 distinct gattung labels. No, the art_bot count cannot simply be presented as a count of biological species: art_bot is documented as 'Baumart (Botanisch)' (botanical tree type), and its labels include 25 cultivar or trade-name labels (e.g. Acer platanoides 'Crimson King') and 10 genus-only 'spec.' labels (e.g. Aesculus spec.), plus 1 written with the hybrid mark ' x ' (e.g. Platanus x hispanica 'Tremonia'), so it counts distinct botanical labels, not species.

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, art_bot and gattung | 71 distinct art_bot and 34 distinct gattung labels in this layer; 94 art_bot and 36 gattung across both layers
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, art_bot and gattung | 42 distinct art_bot and 19 distinct gattung labels in this layer; 94 art_bot and 36 gattung across both layers
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0022a475, art_bot | art_bot = Acer platanoides 'Crimson King': one of 25 cultivar or trade-name labels
- SRC_3b4b65dd8e3d | strassenbaeume.gml, wfs:member gml:id=strassenbaeume.00008100_002384be, art_bot | art_bot = Aesculus spec.: one of 10 genus-only 'spec.' labels
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0024b9ae, art_bot | art_bot = Platanus x hispanica 'Tremonia': one of 1 hybrid-marked (' x ') labels
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:element name=art_bot, xsd:documentation | art_bot = Baumart (Botanisch)

## 2f0c8d1a-207d-4fe8-9e5d-9f2ac22471e2

The free-basic-electricity claims workbook supplies 10 records, with period labels 08/09, 09/10, 10/11, 11/12, 12/13, 13/14, 14/15, 15/16, 16/17 and 17/18. Its value column, headed 'Average FBE claims per year', says it contains an average number of FBE claims per year, not a total of claims or a count of households.

### Evidence
- SRC_023c01f251ef | annual-free-basic-electricity-claims.xlsx, sheet Sheet1, cell A2:B11 | 10 records, 08/09 to 17/18
- SRC_023c01f251ef | annual-free-basic-electricity-claims.xlsx, sheet Sheet1, cell B1 | value column header 'Average FBE claims per year'

## 2f7e8409-c799-4e6c-9b61-1cf5204527aa

Write the horizontal coordinate system as NAD83(2011) / Washington North (ftUS) (EPSG:6597), a Lambert Conic Conformal (2SP) projection on the NAD83 (National Spatial Reference System 2011) datum in US survey feet, and the vertical reference separately as NAVD88 height (ftUS) (EPSG:6360) (orthometric heights computed with Geoid 18), in US survey feet. The LAS file stores the two together as one compound WKT that has no single EPSG code of its own, so keep the two codes separate rather than inventing a combined one.

### Evidence
- SRC_43a81f2c544c | Survey.laz, WKT VLR (LASF_Projection 2112), COMPD_CS | NAD83(2011) / Washington North (ftUS) + NAVD88 height (ftUS); locator values: 6360; 6597
- SRC_f7c1c25978c4 | LidarQualityReport.txt, lines 35 and 42, horizontal / vertical CRS sections | NAD83(2011) / Washington North (ftUS) : 1294 / NAVD88 height (ftUS) - Geoid18 (ftUS)
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, spref/horizsys (horizdn, spcszone, plandu) and vertdef/altsys | North American Datum of 1983 2011, SPCS zone 4601, U.S. feet; North American Vertical

## 2fa84d08-411b-43e4-b4ef-73184ab2d52e

4 period labels qualify under the hypothetical screen (percent loss above 7.00% and number of customers (customer accounts) at least 700,000): 2014/2015 (percent loss 7.70%, number of customers 724,477); 2015/2016 (percent loss 10.71%, number of customers 734,005); 2016/2017 (percent loss 7.58%, number of customers 743,331); 2017/2018 (percent loss 7.12%, number of customers 768,064). Excluded because they fail one condition: 1998/1999 (percent loss 7.90%, number of customers 505,501); 1999/2000 (percent loss 7.64%, number of customers 523,176); 2011/2012 (percent loss 5.80%, number of customers 700,040); 2012/2013 (percent loss 5.85%, number of customers 711,095); 2013/2014 (percent loss 6.11%, number of customers 723,593); 2018/2019 (percent loss 6.48%, number of customers 777,143).

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells H2:H42 and K2:K42 | screened columns, all 41 periods; locator values: 7.12; 7.58; 10.71; 724,477; 734,005; 743,331; 768,064; … number of customers 523,176); 2011/2012 (percent loss 5.80%, number of customers 700,040); 2012/2013 (percent loss 5.85%, number of customers 711,095); 2013/2014 (percent loss 6.11%, number of …

## 2fba2039-aa20-487b-96c1-971e34125389

No. Room 3-1 belongs to 1.korrus, whose declared elevation is 0 millimetres, but the IfcSite placement is offset to Z = 14300 millimetres (14.30 m) in model-world coordinates, so that storey lies at world Z = 14.30 m, matching the body's minimum Z of 14.30 m. The file explicitly declares millimetre as its length unit and the metre conversion is consistent, so the offset reflects the site placement, not a unit error.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSite #89 placement IfcCartesianPoint #83 | site placement Z = 14300 mm = 14.30 m
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcBuildingStorey entities, Elevation attribute and IfcRelAggregates | 7 storeys, 5 with aggregated IfcSpace; raw elevations in mm
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcBuildingStorey #7340 '1.korrus', Elevation | Elevation 0 (mm)
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSpace #10599 Name='3-1' (GlobalId 2ca_7fVdg1tnEoP7lRg$Lz), Body representation (IfcFacetedBrep), world coordinates | footprint 25.25 m², Z 14.30-17.30 m

## 300bf545-6758-49eb-a8b1-d8d97a2552ca

Applying the Domestic_Hot_Water_Usage of 0.5 liter/m²/day from the first data record (CSV line 2) to a hypothetical 160.5 m² building gives 80.25 litres per day and, over 365 days, 29,291.25 litres per year. With a water density of 1 kg/L, a heat capacity of 4.186 kJ/(kg·K) and a 35 K temperature rise, the annual useful water-heating energy is 1,192.07 kWh. Dividing by the constant boiler efficiency of 0.8, the annual input energy is 1,490.09 kWh.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 2, column Domestic_Hot_Water_Usage | Domestic_Hot_Water_Usage = 0.5
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A13 and D13 | unit liter/m²/day

## 30262197-7679-4899-8ed2-2d3dc3ec6fd0

The created_at value 2024-02-08T09:57:45.847973+00:00 on CG81TDJ17AXG's BD Topo link (BATIMENT0000000289807053) dates when that external-ID link was created; SourceGuide.txt describes it as the timestamp when each link was created. It is not the building's construction date, and the records contain no construction-date field.

### Evidence
- SRC_c49f7085fa41 | Records.json, [rnb_id=CG81TDJ17AXG].ext_ids[id=BATIMENT0000000289807053].created_at | created_at = 2024-02-08T09:57:45.847973+00:00 (bdtopo link); locator values: 0000000289807053
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 4 | "ext_ids provides external reference identifiers, their source/version and the timestamp when each link was created."

## 302f2280-31c8-4193-8679-c544e862c4e1

61 DCC rows have Species "Suitable Planting Location". Yes, 2 of them also have Condition "Fair (Reduced Vitality/Some Defects)". No, that would not make them confirmed existing trees: the Species value records a suitable planting location rather than a tree, so the condition entry conflicts with the label and needs checking instead of being counted as a tree.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Species = "Suitable Planting Location" | 61 records
- SRC_a9426f7d7b10 | DCC.json, Species = "Suitable Planting Location" AND Condition = "Fair (Reduced Vitality/Some Defects)" | 2 records
- SRC_36c9e32d5795 | Analysis.md, paragraph 2 | The Poor-and-tall screening rule selects Condition exactly "Poor (Low Vitality/Extensive Defects)", Height in "15 to 20m", "20 to 25m" or "Over 25m", and excludes Species exactly "Suitable Planting Location".
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | They are complete selected historic inventory resources, not an asserted current census of all living trees.

## 305d78ae-c44e-4100-9629-82f6e03fa1e8

The stored maximum Act_height is 89, attained by Tree_code 194608 and 205204. No, silently changing it to 8.9 is not justified: no source documents a decimal or unit error, and Analysis.md says to report the recorded statistic without inventing conversions, so the value should be kept as stored and openly flagged as a suspected outlier.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Act_height = 89 (max) | Tree_code 194608, 205204
- SRC_36c9e32d5795 | Analysis.md, paragraph 4 | Report the recorded numerical statistic without inventing unit conversions or undocumented class-code meanings.

## 30a08018-04e6-4e57-9d9f-077ae330da2c

No. Maximum kVA is apparent power, so kVA x 8760 hours gives kVAh rather than kWh unless a power factor is applied, and the data dictionary defines the load factor per billing period against that period's own peak demand, so this file's average of monthly load factors is not an annual factor for the single annual maximum kVA. For 2018/2019, 1,708,346.72 kVA x 8760 x 0.7602 = 11,376.48 million kVAh, which overshoots the reported energy purchased of 11,031.57 GWh by 3.13% (energy sold was 10,316.74 GWh), and the load factor is blank for 1978/1979.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells B42, J42, D42 and F42 | 2018/2019: kVA, load factor, sold, purchased; locator values: 0.7602; 3.13; 10,316.74; 11,031.57; 11,376.48; 1,708,346.72
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Maximum kVA' | definition of 'Maximum kVA'
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Average monthly load factor (%)' | definition of 'Average monthly load factor (%)'

## 30da4003-e8d1-4a2e-80b1-f8321ca8d61e

3 other supplied markers fall inside or on the 400 m limit from CG81TDJ17AXG's marker (straight lines in EPSG:2154): 1ZCBVGT8J9B2 (244.70 m), 9P9Q7A1KN78Z (321.98 m) and F4MYKX9KMHRT (360.38 m).

### Evidence
- SRC_c49f7085fa41 | Records.json, point of all objects; origin [rnb_id=CG81TDJ17AXG].point | 3 markers within 400 m of CG81TDJ17AXG; locator values: 244.70; 321.98; 360.38
- SRC_c49f7085fa41 | Records.json, [rnb_id=1ZCBVGT8J9B2].point.coordinates | marker [3.075320158772178, 50.61944250445309] is 244.70 m from CG81TDJ17AXG's marker in EPSG:2154
- SRC_c49f7085fa41 | Records.json, [rnb_id=9P9Q7A1KN78Z].point.coordinates | marker [3.067388603617151, 50.61916256851829] is 321.98 m from CG81TDJ17AXG's marker in EPSG:2154
- SRC_c49f7085fa41 | Records.json, [rnb_id=F4MYKX9KMHRT].point.coordinates | marker [3.076527476207385, 50.62091043804206] is 360.38 m from CG81TDJ17AXG's marker in EPSG:2154

## 30fe1345-21de-4df6-aa0b-1e739ec1e7db

No: 731 dates x 24 gives 17,544 possible date-hour pairs, but hour.csv has 17,379 rows, so 165 date-hour pairs are absent, on 76 affected dates. There are 0 blank cells in hour.csv (and 0 in day.csv), so the metadata's has_missing_values = 'no' refers to empty cells, not to absent hourly rows.

### Evidence
- SRC_9653e8986c3b | hour.csv, dteday and hr columns grouped by date | 17,544 possible pairs, 17,379 rows: 165 absent, on 76 dates
- SRC_2b60cf6d4341 | publisher_metadata.json, data.has_missing_values | has_missing_values = no
- SRC_9653e8986c3b | hour.csv, all columns, all rows | 0 blank cells
- SRC_7824dbf4af25 | day.csv, all columns, all rows | 0 blank cells

## 3127a6d0-73b5-4748-a1fe-54fabd44bba2

The matched 2024 England and Wales gas sample of 18,942,019 dwellings with a mean of 11,191.4 kWh represents about 211.99 TWh (211,987,445,379 kWh). This estimate covers only that matched, filtered sample, not total domestic gas consumption in England and Wales.

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cells L27, Y27 | 2024 All dwellings: 18,942,019 dwellings, mean 11,191.4 kWh gas; locator values: 211.99; 211,987,445,379
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Cover sheet, cell A20 | The HM Revenue & Customs (HMRC) Council Tax Database (formerly the Valuation Office Agen
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Cover sheet, cell A21 | Permitted annual range: gas 100 kWh to 50,000 kWh; electricity 100 kWh to 25,000 kWh
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## 332b362d-7b4c-4fdc-aa49-3c4874d1e331

The mismatching headers are the workbook's Heating_Usage (ReadMe row 23), which does not exist in the CSV; the CSV instead has Heating_Energy (column Z), which has no ReadMe row. The column order also differs (position 22 is Heating_Usage in the workbook but Total_Heating_Energy in the CSV; position 26 is Total_Heating_Energy in the workbook but Heating_Energy in the CSV), so columns should be matched by name, not by position.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, header line 1 | 31 columns; Heating_Energy present
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, column A (A2:A32) | 31 names; Heating_Usage (A23)
- SRC_63cc71defad6 | SourceNote.txt, sentence 'Preserve name/unit/range discrepancies; do not silently repa...' | Preserve name/unit/range discrepancies; do not silently repair source values.

## 3347be93-12d5-44fa-9a3c-e5ed45d80f83

After removing only the leading 'BK_' from the inventory IDs, 10,234 keys occur only in the register and 6,321 only in the inventory BK_ group (70,908 occur in both). No. They cannot be labelled planted and felled trees: 2,779 of the 10,234 register-only keys have a planting year before 2022 or none, and an inventory-only key may have been removed, renumbered or recoded, since the sources record no felling event. They are unmatched string keys, and the reading guide says to count records, not inferred physical trees.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.baumnummer | 81,142 distinct register baumnummer values; locator values: 6,321; 10,234; 70,908; Of the 10,234 register-only keys, 7,455 have pflanzjahr 2022 or later, but 2,779 are older or have no year; so 'planted' would be wrong for many
- SRC_2af3e1e5670c | inventory.geojson, properties.baumnummer starting 'BK_' (prefix removed) | 77,229 distinct BK_ keys
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Count records, not inferred physical trees. ...' | Count records, not inferred physical trees

## 34e9567c-d99a-4cda-9b6e-e248ff1ac401

15/16 has the largest reported average FBE claims figure, 125,304 ('Average FBE claims per year').

### Evidence
- SRC_023c01f251ef | annual-free-basic-electricity-claims.xlsx, sheet Sheet1, cell B9 | 15/16 = 125,304.00

## 350ff8f9-fcf5-442f-aed9-6e1bc555ec80

No. The calibration study (section 4.2 PV performance modelling, PDF page 18) found that updated coefficients give a mean absolute bias error (MABE) of less than 1% in almost all cases for modern crystalline silicon (cSi) modules, against over 3.5% with the current coefficients; that is a module power-modelling result, not a guarantee for every roof, and thin-film modules still need more data for a reliable model. The updated coefficients had not yet been rolled into the online model in this report: the study was under journal review, and the online PV performance model will be updated only once it is published (PDF page 18).

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 18 (printed p. 16), section 4.2 PV performance modelling, sentence 'The results show that the PVGIS power ...' | ...ean Absolute Bias Error (MABE) of less than 1% in almost all cases, against an MABE...; locator values: 3.5
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 18 (printed p. 16), section 4.2 PV performance modelling, sentence 'For the thin film technologies, the updated ...' | For the thin film technologies, the updated coefficients allow for a more accurate...; locator values: 4.2
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 18 (printed p. 16), section 4.2 PV performance modelling, sentence 'A study was conducted on the re-calibration ...' | ...dule technologies, using power matrix datasets produced by the European Solar test...; locator values: 4.2
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 18 (printed p. 16), section 4.2 PV performance modelling, sentence 'The study was submitted to scientific journal ...' | The study was submitted to scientific journal and is under review.; locator values: 4.2
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 18 (printed p. 16), section 4.2 PV performance modelling, sentence 'Once published, the online PV performance model ...' | Once published, the online PV performance model in PVGIS will be updated.; locator values: 4.2

## 3534cde7-793b-4c07-acdb-959b4c42ee0f

An upper HVAC_Efficiency bound of 4 would exclude 11,081 of the 20,342 currently shortlisted rows (those with HVAC_Efficiency 4.1 to 4.5) and leave 9,261. No, it is not a harmless formatting change: it is a substantive filter that removes source rows and changes counts and rankings, including the current lowest-EUI row on CSV line 6944, and the SourceNote says not to silently repair source values.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, shortlist rows, column HVAC_Efficiency | 11,081 shortlisted rows > 4; locator values: 9,261; It would also remove the current lowest-EUI row (line 6944)
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, filter Wall_Insulation_U-Value <= 0.35, HVAC_Efficiency >= 3.5, Weather_File == Historical, Building_Type == Terraced, Renewable_Energy_Usage == Yes | 20,342 rows meet the shortlist

## 35422437-71cd-43c8-a266-e8395c04828e

For 30 October 2012, hour.csv has 11 hourly rows, with first hour label 13 and last hour label 23; hour labels 0-12 (13 labels) are absent and those unrecorded hours are not filled in.

### Evidence
- SRC_9653e8986c3b | hour.csv, dteday=2012-10-30, instant 15885-15895, hr column | 11 rows; absent hr 0-12
- SRC_7824dbf4af25 | day.csv, dteday=2012-10-30, cnt | daily cnt 1096
- SRC_486d9b9703eb | Readme.txt, section Associated tasks, Event and Anomaly Detection | mentions 2012-10-30 (event search example)

## 35914c48-64ca-42e0-bf62-33ba1f71c6eb

No. objectid 1 is not a valid join: it is nn-1851 (Walnuss-Obstgehölz, Sorte unbekannt) in the register but SE-5521 in the crown drawing, and SE-5521 is register objectid 33334. objectid is just each layer's own feature sequence, so inspect the shared tree number baumnummer instead (200 of the 200 crown-drawing baumnummer values occur in the register).

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.baumnummer=SE-5521 | register objectid 33334 for SE-5521
- SRC_6d18ee871a91 | register.geojson, properties.objectid=1 | objectid 1 is baumnummer nn-1851
- SRC_abecc73b3d4f | crown-drawing-view.geojson, properties.objectid=1 | objectid 1 is baumnummer SE-5521

## 35bf771d-aa1c-4454-8370-ca4f34dd067e

No. Operator A (seremban_a.zip, MYBUS KR TRAVEL) has 11 route IDs, and operator B (seremban_b.zip, MYBUS GOPI TRAVEL) contributes 11 additional route IDs not in A (overlap 0), for 22 distinct route IDs in the package. The SourceGuide notes that Seremban uses two separate operators/endpoints.

### Evidence
- SRC_625739440a7f | seremban_a.zip, routes.txt, route_id column | 11 routes: N50, N505, N508, N51, N513, N52, N54, N56, N57, N60A, N60B
- SRC_e4d02c4824ef | seremban_b.zip, routes.txt, route_id column | 11 routes: N10A, N10B, N11, N30A, N30B, N31, N32, N34, N53, N70, N71
- SRC_fba9b1d4b960 | SourceGuide.md, paragraph 'Seremban' | Seremban uses two separate operators/endpoints

## 36603af3-1907-40d1-8824-3a2326f19b1a

Using the detailed results, national mean travel time is 87.4 minutes under the most pragmatic scenario 7 (walking followed by motorcycle and then vehicle transport) versus 270.4 minutes under the least optimistic scenario 1 (walking only), so it is 183.0 minutes shorter, a 67.68% reduction relative to scenario 1.

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 12, section 'Results' | national mean travel time S7 = 87.4 min; national mean travel time S1 = 270.4 min; locator values: … 1; as a share of scenario 1: 183.0 / 270.4 × 100 = 67.68%
- SRC_4a8d9f329087 | kenya.pdf, page 1, section 'Abstract' | abstract: rounded hours

## 371cf691-d5eb-4a90-b8fa-07efe34c4f3a

Of the 1,169 casualties associated with Metropolitan Police bus or coach vehicle records (matched on collision_index and vehicle_reference), 829 were passengers (casualty_class 2), which is 70.92% of that linked casualty group.

### Evidence
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, casualty_class, joined on collision_index (+ vehicle_reference for linked) | pedestrians: 308 in bus collisions, 286 linked to bus vehicles; locator values: 70.92; 1,169
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1432 (vehicle vehicle_type) | vehicle_type 11 = Bus or coach (17 or more pass seats)
- SRC_a1c476447c98 | dft-road-casualty-statistics-vehicle-2025.csv, vehicle_type=11, joined to collision police_force | 1,361 bus/coach vehicle records in 1,343 collisions
- SRC_6ff2cf7300da | Analysis.md, paragraph 1 | analysis convention

## 377d1f5b-8dfb-4628-b237-c2182daa6d8e

Yes. GRDF changed the reference climate with effect from January 2024: the climate correction now uses Météo-France's updated reference based on the period 1991-2020, replacing the reference temperature for 1986-2015 used up to December 2023. A before-and-after comparison should mention it because climate-corrected figures on either side of January 2024 are calculated against different reference climates, so part of any change in corrected consumption can come from the change of reference rather than from actual consumption.

### Evidence
- SRC_caab194617f5 | correction_climatique_definitions_v2_pdf.pdf, page 3, Définitions, 'Remarque' paragraph | reference climate changed 01/2024: 1986-2015 -> 1991-2020
- SRC_059cdbb8cd36 | DatasetMetadata.json, metas.default.description | A partir de janvier 2024, le calcul de la correction climatique s'appuie sur la nouvelle
- SRC_caab194617f5 | correction_climatique_definitions_v2_pdf.pdf, page 3 | reference climate definition

## 380d7c9a-6313-4924-9a31-3accae777a09

In Records.json, S9A8TZSDNXME's marker (the point field, WGS84) is at longitude 3.106101287774778 and latitude 50.628715222462205. For the building outline use the shape field (the feature geometry in Buildings.geojson), which for S9A8TZSDNXME is a MultiPolygon; the point field is only the marker.

### Evidence
- SRC_c49f7085fa41 | Records.json, [rnb_id=S9A8TZSDNXME].point.coordinates | point [3.106101287774778, 50.628715222462205] (lon, lat WGS84)
- SRC_c49f7085fa41 | Records.json, [rnb_id=S9A8TZSDNXME].shape | shape type MultiPolygon
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 1 | "Field meanings, paraphrased from the official API documentation linked in Collection.json: point locates a building in WGS84; shape is its representative geometry and can be a Point, Polygon or MultiPolygon."

## 380ee610-ae9b-49f3-85ad-a47ccfc21860

No. Section 3.1 Internet Access (PDF page 11) reports 7.4 million unique visitors for 2024, but footnote 2 defines unique visitors as all views occurring from the same IP address per day, including spiders, and the report itself calls this definition debatable, so the figure counts daily IP-address views, not different people. Section 6 Summary and Conclusions also gives a different figure, 6 million unique visitors (PDF page 23).

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'In 2024, PVGIS has had 819 million ...' | 7.4 million unique visitors in 2024
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence '2 Unique visitors refer to all views ...' | 2 Unique visitors refer to all views occurring from the same IP address per day, in...
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'Although this definition might be debatable, it ...' | Although this definition might be debatable, it is interesting to see its trend ove...
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 23 (printed p. 21), section 6 Summary and Conclusions, sentence 'It again registered strong internet traffic, with ...' | Conclusions give a different unique-visitor count

## 38845aa6-21e5-40ac-848b-7713c8fe646f

The publisher metadata attaches the Datenlizenz Deutschland - Zero - Version 2.0 licence to the tree-register service, with the licence link https://www.govdata.de/dl-de/zero-2-0. It is declared in the publisher's catalogue use constraints and the WFS capabilities as the data licence for the tree records, not the licence of a map background or software package.

### Evidence
- SRC_154de5e9512c | publisher_csw.xml, gmd:resourceConstraints/gmd:MD_LegalConstraints (with gmd:useConstraints)/gmd:otherConstraints[2]/gco:CharacterString | {"id":"dl-zero-de/2.0","name":"Datenlizenz Deutschland - Zero - Version 2.0","url":"https://www.govdata.de/dl-de/zero-2-0"}
- SRC_50064e431b16 | capabilities.xml, ows:ServiceIdentification/ows:Fees | Für die Nutzung der Daten ist die Datenlizenz Deutschland - Zero - Version 2.0 anzuwenden. Die Lizenz ist über https://www.govdata.de/dl-de/zero-2-0 abrufbar.
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 4 | Publisher data licence: Datenlizenz Deutschland–Zero–Version2.0, https://www.govdata.de/dl-de/zero-2-0 , as declared in frozen native service/catalogue metadata.

## 39bbd4e0-719c-4cfe-abf0-b5cc4d6d3136

No. The 68.91% figure covers only the critical requirements for access to the stop (CA); none of the 431 stops met all seven critical requirements for the stop itself (CS), and no stop fully met the non-critical requirements. So the percentage cannot be described as the share of fully accessible stops.

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 9, section 'Critical requirements' | 68.91% of the bus stops meet all critical requirements for access to the bus stop (CA…
- SRC_4007ccef1d66 | burgos.pdf, page 10, section 'Critical requirements' | Regarding the critical stop requirements (CS), at the time of the study, none of the …
- SRC_4007ccef1d66 | burgos.pdf, page 16, section 'Discussion' | Non-critical requirements are not fully met at any bus stop.

## 39ebdbbd-e33d-408e-ae18-aa72548e47e5

The two figures are 0.3 percentage points apart (46% versus 45.7%). That is not necessarily a contradiction: 45.7% rounds to 46%, and both statements describe the share of Kenya's road fatalities in the same 8 high-risk counties (out of 47) (2021-23 NPS fatal-crash data), so one is most likely the rounded form of the other.

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.13 (original p.14, printed p.11) | 45.7 percent of fatalities in 8 of 47 counties; locator values: 0.3
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.9 (original p.10, printed p.7) | eight counties = 46 percent of fatalities
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 3bca02ef-98cd-49e4-bc6a-96234942dc84

Collision 199850A310813 has event year 1998 (Devon and Cornwall) and was revised with effective date of change 28/09/2022; local_authority_district changed from 594 (Penwith) to 599 (Isles of Scilly); location_easting_osgr changed from 190800 to 90800; local_authority_ons_district changed from E07000023 (Penwith) to E06000053 (Isles of Scilly). It is a correction to an existing 1998 collision record, not a new 2022 collision, so it should not be counted as a collision in the year of the revision.

### Evidence
- SRC_19af4c6b9290 | dft-road-casualty-statistics-historical-revisions-data.csv, accident_index=199850A310813 (3 rows: variable, previously_published_value, replacement_value, effective_date_of_change) | 3 changes, effective 28/09/2022; locator values: 90800; 190800; 06000053; 07000023
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1826 | effective_date_of_change = date change made

## 3bd94b72-0c92-4770-b2c9-0854e6c1a928

For 29 October 2012 and 30 October 2012 there were 89 casual and 1,029 registered recorded rental events in day.csv. The budget is 89 x 0.50 = 44.50 for casual rentals, plus 1,029 x 0.20 = 205.80 for registered rentals, plus 2 dates with at least one recorded rental x 15 = 30.00, for a total of 280.30 credits.

### Evidence
- SRC_7824dbf4af25 | day.csv, dteday=2012-10-30, instant 669, columns casual, registered, cnt | casual 87, registered 1009, cnt 1096; locator values: Casual: 89 x 0.5 = 44.50; registered: 1,029 x 0.2 = 205.80; fixed: 2 date(s) with at least one recorded rental x 15 = 30.00; Total hypothetical budget = 280.30 credits
- SRC_7824dbf4af25 | day.csv, dteday=2012-10-29, instant 668, columns casual, registered, cnt | casual 2, registered 20, cnt 22

## 3c58d4ae-a490-459d-8e0e-928d990ef5f1

No, the pair North quay study and Eastern blocks study costs 11,504.55 + 12,492.46 = 23,997.01 units, which is 997.01 over the 23,000-unit audit budget.

### Evidence
- SRC_f717c60ec3d8 | AuditCosts.csv, feature_id=95c4250e-0f5e-451e-ae3b-43e00d23d466, hypothetical_audit_cost_units | North quay study cost 11,504.55; locator values: 997.01; 12,492.46; 23,997.01
- SRC_f717c60ec3d8 | AuditCosts.csv, feature_id=34b39390-5589-4174-9cd2-af6fdd4d796e, hypothetical_audit_cost_units | Eastern blocks study cost 12,492.46
- SRC_f717c60ec3d8 | AuditCosts.csv, feature_id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c, hypothetical_audit_cost_units | Inspection corridor cost 6,034.33
- SRC_4d4d5999b8ba | Analysis.md, paragraph 3 ('For raster analysis, read...') | for combined areas union the selection before counting pixels; thresholds are inclusi

## 3ce08d55-47de-48fe-824f-1262dc817b52

No. The 2025 value for Civic Offices (100.91) sits in a column labelled only "kgCO2 indicator", so it is a kilogram-based indicator, not 100.91 tonnes, and neither the file nor the metadata states its denominator, period or definition. Multiplying it by the 40,862 m² floor area would assume an undocumented kgCO2 per m² per year basis; what is missing is a published definition of the indicator (its unit basis, period and calculation method or emission factors), and Analysis.md says not to infer missing units or field definitions.

### Evidence
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Civic Offices (line 2), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Civic Offices 2025: E1, 40,862 m², heat 83.13, elec 201.44
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Civic Offices (line 2), column kgCO2 indicator (column header has no unit basis or period) | Civic Offices 2025: kgCO2 indicator = 100.91
- SRC_965feae5515b | Analysis.md, paragraph 4, sentence 5 | Do not infer missing units, geometries, fuel breakdowns or field definitions merely from…

## 3d73a427-58f6-42ec-acb0-19b0b1f455fe

Under the most pragmatic scenario, 41.6 million people (87.4%, range 84.4–89.2%) lived within one hour of the nearest urban centre and 3.2 million (6.7%) lived more than two hours away. No, they are not complementary: the complement of the 87.4% within one hour is 12.6% outside one hour, so the two groups leave out the 1–2 hour band, about 5.9% of the population (roughly 2.8 million of 47.6 million people).

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 12, section 'Results' | 41.6 M (87.4%) within 1 h, pragmatic; 3.2 M (6.7%) beyond 2 h, pragmatic; locator values: 84.4; 89.2
- SRC_4a8d9f329087 | kenya.pdf, page 3, section 'Population distribution and urbanization' | 2019 population 47.6 million; locator values: 2.8; 5.9; 6.7; 87.4
- SRC_4a8d9f329087 | kenya.pdf, page 16, section 'Discussion' | beyond 1 h = over 6 M (12.6%)

## 3e02362a-1e94-48ae-84a4-c308c3f7a6c2

CG81TDJ17AXG's BD Topo external reference is BATIMENT0000000289807053, with source_version bdtopo_2023_09.

### Evidence
- SRC_c49f7085fa41 | Records.json, [rnb_id=CG81TDJ17AXG].ext_ids[id=BATIMENT0000000289807053] | bdtopo BATIMENT0000000289807053, bdtopo_2023_09

## 3f57d36f-903d-4830-905e-d2e8a38bfb7d

According to the workbook, Occupancy_Level is a number of people, not people per square metre: its unit is 'Person' and it is described as 'The number of people regularly occupying the building, affecting energy usage' (ReadMe row 16). It is a headcount (CSV values 1, 2, 3, 4, 5, 6), so it should not be multiplied by floor area.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, column Occupancy_Level (O), all data rows | 6 distinct values: 1, 2, 3, 4, 5, 6
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A16 and D16 | Occupancy_Level unit 'Person', Input
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells E16 | Occupancy_Level: The number of people regularly occupying the building, affecting ene

## 3f802599-d758-4899-8a21-c2b185a11a3c

Do not label it inaccessible: Lift 1 (vic:rail:BBN_LI1) is a child of Blackburn Railway Station (vic:rail:BBN), so under the reading guide its blank wheelchair_boarding inherits the parent's value instead of meaning no access. The parent record has wheelchair_boarding = 1 (wheelchair boarding possible).

### Evidence
- SRC_9d999a4195e2 | stops.txt, stop_id=vic:rail:BBN, wheelchair_boarding | parent station wheelchair_boarding=1
- SRC_9d999a4195e2 | stops.txt, stop_id=vic:rail:BBN_LI1, location_type, parent_station, wheelchair_boarding | location_type=blank; wheelchair_boarding=blank
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 6 | A child boarding flag 0/blank inherits its parent where specified; parentless 0/blank
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 8 | Empty numeric fields are not zero.

## 3f951fa1-cc97-46b1-8f3f-21b4eaeaec31

The register's owner field eigentuemer ('Eigentümer') records 'Land Berlin' for all 1233 returned trees (838 park + 395 street). This is the label stored in the tree register, not a separate legal ownership determination.

### Evidence
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, eigentuemer | eigentuemer: Land Berlin 395; locator values: Both layers: 'Land Berlin' in 1233 of 1233 returned records
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, eigentuemer | eigentuemer: Land Berlin 838
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:element name=eigentuemer, xsd:documentation | eigentuemer = Eigentümer (owner)

## 3f9efa94-f7dc-4535-a916-a471b9e420dd

No. The arithmetic sum of all 768 Y1 values is 17,131.93, but it cannot be labelled as a city's annual consumption: the rows are Ecotect simulation alternatives of 12 building shapes (each repeated across 4 orientations and 16 glazing area/distribution settings), not bills or an addressed municipal inventory of real buildings. The metadata also gives no unit for Y1 and no time period, so the total has no physical meaning as annual energy.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 2 to 769, columns A:J | 768 Y1 values; locator values: 17,131.93
- SRC_584fe4da9221 | Metadata.json, data.additional_info.summary | Ecotect simulations of 12 shapes, 768 samples
- SRC_584fe4da9221 | Metadata.json, data.variables[name=Y1].units | Y1 units null
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | simulation alternatives, not bills or municipal inventory; variable definitions; no compass legend or unit; simulation alternatives

## 3fb0bfdb-6b77-47a2-a447-648f0f81a17e

The building inventory has 2,980 Building-labelled records, which represent 2,919 distinct original CityGML IDs when source_gml_id is used where present and id otherwise. The difference is 61 records whose normalised ID repeats another record's ID (for example synthesized ids carrying a source_gml_id).

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label Building | 2980 Building-labelled nodes
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label Building, properties_json source_gml_id else id | 2919 distinct normalised CityGML IDs
- SRC_37c01579003b | SourceGuide.md, paragraph 2 | Exact label membership matters: Building, OsmBuilding and OsmFeature are different ...

## 41f0526b-765c-4914-8059-b8c09d1561f6

Spandauer Straße has the most street-tree records in this supplied extract, with 55 of the 395 returned street-tree records. No, this is not a whole-street Berlin inventory total: it counts only records returned in the frozen query window (bbox 391000,5819500,392000,5820500 in EPSG:25833), which the source guide says is not city-wide coverage.

### Evidence
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 2 | The frozen WFS query requested bbox391000,5819500,392000,5820500 in EPSG:25833 with count5000, separately for anlagenbaeume and strassenbaeume.; The declared service scope is street trees and part of the park-tree inventory; the selected window is not city-wide coverage.
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, strname | Spandauer Straße: 55 records

## 41fbafa1-cff8-4e85-bb09-d7b747d76e45

Figure 2 ("Top Eight High-Risk Counties in Kenya, 2021-23", source: 2021-23 data shared by National Police Service with NTSA on national crash fatalities) labels 8 counties: Kakamega, Kericho, Nakuru, Kisumu, Kiambu, Machakos, Nairobi and Makueni. Its colour scale is titled "N Fatal Crashes per 1km Annually", i.e. it measures the number of fatal crashes per kilometre of road per year, running from blue at the low end to red at the high end. The red end is labelled ">5", meaning more than 5 fatal crashes per km per year, the highest-risk road segments.

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.12 (original p.13, printed p.10), Figure 2 | Figure 2. Top Eight High-Risk Counties in Kenya, 2021-23
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.12 (original p.13, printed p.10), Figure 2 map labels (OCR) | 8 labels: Kakamega, Kericho, Nakuru, Kisumu, Kiambu, Machakos, Nairobi, Makueni
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.12 (original p.13, printed p.10), Figure 2 colour legend (OCR) | legend title 'N Fatal Crashes per 1km Annually'; red end labelled >5
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 4278567c-fe61-4757-a2f1-b3c29654fb35

The extract has 100 building records in Records.json, with 100 distinct RNB IDs, so no RNB ID repeats. BuildingDetails.json and Buildings.geojson hold the same set of RNB IDs.

### Evidence
- SRC_c49f7085fa41 | Records.json, all 100 objects, field rnb_id | 100 building objects, 100 distinct rnb_id
- SRC_73c107c36dd2 | BuildingDetails.json, all objects, field rnb_id | 100 objects, 100 distinct RNB IDs, the same set as in Records.json
- SRC_19befa46a111 | Buildings.geojson, features[].id | 100 objects, 100 distinct RNB IDs, the same set as in Records.json

## 4283d79d-c385-4c7d-8837-e5e72a14db36

No. The park GML timestamp 2026-11-04T13:02:07.609+01:00 is 12:02:07.609 UTC and the GeoJSON timestamp 2026-11-04T12:02:07.655Z is 12:02:07.655 UTC, so their actual separation is 0.046 seconds; the apparent one-hour difference is only the time-zone offset notation (+01:00 versus Z).

### Evidence
- SRC_532eef0afda1 | anlagenbaeume.geojson, top-level timeStamp | 2026-11-04T12:02:07.655Z; locator values: park (Anlagenbäume) GML vs GeoJSON: actual separation = 0.046 seconds (not an hour apart; the apparent 1-hour gap is only the +01:00 versus Z (UTC) offset notation)
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:FeatureCollection @timeStamp | 2026-11-04T13:02:07.609+01:00
- SRC_9f709e2c940e | anlagenbaeume.gpkg, gpkg_contents.last_change | 2026-11-04T12:02:07.843Z

## 42b16149-2be3-4d9f-99aa-bd3d340c10b4

Decode outremont.csv as Windows-1252 (cp1252) instead of UTF-8: its first invalid UTF-8 byte is 0xF4 at byte 408 (line 2), which cp1252 reads as 'ô', so accented text such as 'sur le côté droit' is kept intact. The comma is a decimal separator, so the first DHP value '11,00' is 11.00, not 1,100; read the field as text and replace the comma with a dot (or use decimal=','), which gives DHP values from 0 to 146. Keep identifiers such as EMP_NO ('0000001') as strings so leading zeros are not lost.

### Evidence
- SRC_18ad7d6486a3 | outremont.csv, column DHP, first data row (row 2 of the file) | DHP = '11,00'; locator values: 11.00; … on numeric text; keep identifiers such as EMP_NO ('0000001') as strings so leading zeros survive
- SRC_18ad7d6486a3 | outremont.csv, byte offset 408 (file line 2) | byte 0xF4 invalid in UTF-8; cp1252 'ô'
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, Dictionnaire des données, field DHP | DHP: Mesure du Diamètre du tronc d’un arbre à la Hauteur de la Poitrine qui équivaut

## 42ba3d19-558b-47b3-a615-4b305f8b8a34

The sheet-1 notes block says the streets are not paved and the sidewalks are board, so describe the streets as unpaved and the sidewalks as wooden board sidewalks. Neither is paved in this historical snapshot, so calling both paved would contradict the map.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes
- SRC_6bc0da1d4d44 | Analysis.md, sentences 1, 4, 6 | historical snapshot
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 43979b89-70e6-433d-bca3-201f6a7144c9

MT_162 reaches its highest reported load on the rows labelled 2012-01-16 at the file label 2012-01-16 09:30:00, with 622.48 kW (average power over that quarter-hour).

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: highest 622.48 kW at 09:30, 96 rows
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 43f6db7e-701c-4a06-9b90-34becebb1cdd

18 German genus labels (gattung_deutsch) are null across the returned records (8 park + 10 street), but 0 Latin genus fields (gattung) are null. So none of these records is of unknown genus: each still has a Latin genus (Prunus).

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, gattung_deutsch and gattung null | 8 German nulls, 0 Latin
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, gattung_deutsch and gattung null | 10 German nulls, 0 Latin
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Do not silently fill nulls or reinterpret zero measurements as a removal event.
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:element name=gattung_deutsch, xsd:documentation | gattung_deutsch = Gattung (Deutsch), nillable

## 4400acff-f3e4-4a81-a863-b2043ede2c2d

Mapped Tree cover is 13.08% in City of Cape Town (320.0 km² of 2,445.7 km², 2021 v200 map) and 46.46% in the eThekwini extract (949.8 km² of 2,044.2 km², 2021 v200 map), as shares of each valid mapped area including water. This does not prove which whole city is greener, because the eThekwini raster covers only 79.98% of its boundary and Tree cover is a mapped class with at least 10% tree cover, not measured canopy or all greenery.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²; locator values: 13.08; 2,445.7
- SRC_a062e48f5968 | ethekwini_north_2021.tif, band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 10 | Tree cover (10): 12,757,918 cells, 949.79 km²; locator values: 46.46; 2,044.2
- SRC_5150452c4fae | municipalities.geojson, features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²; locator values: 79.98; 2,044.2
- SRC_5150452c4fae | municipalities.geojson, features[properties.shapeName=City of Cape Town] | City of Cape Town boundary polygon, geodesic area 2,445.7 km²
- SRC_1c7414e9a264 | cape_town_2021.tif, raster bounds (transform) | window lon 18.3072 to 19.0054, lat -34.3584 to -33.4712
- SRC_a062e48f5968 | ethekwini_north_2021.tif, raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011; locator values: All eThekwini statistics from ethekwini_north_2021.tif describe only the mapped part (about 80% of the municipality), not the whole municipality
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 3 | The eThekwini case supplies the northern WorldCover tile only.
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## 4440035f-dba6-4aa4-a40a-64da859133b5

No. The simple average of the park (31.50%) and street (44.05%) Tilia percentages is 37.78%, but the pooled share of all returned trees is 438 of 1233 = 35.52%. The pooled figure weights each layer by its number of records (838 park vs 395 street), whereas the simple average gives the smaller layer the same weight as the larger one.

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, gattung | Tilia: 264 of 838 park records by gattung; locator values: 35.52; 1233; … simple unweighted average of the two layer percentages is 37.78%, which is NOT the overall share: it gives the 395-record street layer the same weight as the 838-record park layer
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, gattung | Tilia: 174 of 395 street records by gattung; locator values: … as denominator): park (Anlagenbäume) layer 264 of 838 = 31.50%; street (Straßenbäume) layer 174 of 395 = 44.05%

## 444c12be-3af3-4af7-8323-0e6269ce91ff

BUSHY PARK has the most Poor-and-tall screening records, with 33 qualifying (Street compared after trimming spaces and ignoring letter case). No, the street with the largest overall inventory, GRIFFITH AVENUE (1,005 records), has only 25 Poor-and-tall records and ranks second.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Street normalised = GRIFFITH AVENUE, all records | 1005 records, largest overall inventory
- SRC_a9426f7d7b10 | DCC.json, Condition = "Poor (Low Vitality/Extensive Defects)" AND Height in 15 to 20m, 20 to 25m, Over 25m AND Species != "Suitable Planting Location" | 173 records meet the Poor-and-tall screen
- SRC_a9426f7d7b10 | DCC.json, Poor-and-tall records grouped by normalised Street = BUSHY PARK | 33 qualifying records
- SRC_a9426f7d7b10 | DCC.json, Poor-and-tall records grouped by normalised Street = GRIFFITH AVENUE | 25 qualifying records (rank 2)
- SRC_36c9e32d5795 | Analysis.md, paragraph 2 | This is an organiser-defined inspection screen, not a diagnosis.

## 44e888ea-b127-45f0-809c-af4a7f9ef4e1

Using section 3.1 Internet Access (PDF page 11), requests (hits) went from 1 billion in 2023 to 819 million in 2024, a change of -18.10%, while unique visitors went from 6 million to 7.4 million, a change of +23.33%. They did not move in the same direction: requests fell while unique visitors rose.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'In 2024, PVGIS has had 819 million ...' | 819 million hits, 7.4 million unique visitors; locator values: … in 2023 -> 819 million = (819 - 1,000) / 1,000 x 100 = -18.10% (decrease); … visitors: 6 million -> 7.4 million = (7.4 - 6) / 6 x 100 = 23.33% (increase)
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'The number of hits went down from ...' | previous year (2023): hits 1,000 million, visitors 6 million
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence '2 Unique visitors refer to all views ...' | 2 Unique visitors refer to all views occurring from the same IP address per day, in...

## 4561842e-c691-4087-ac83-b548f8da3c28

The inventory has 77,229 IDs in the BK_ namespace and 72,900 in the TLM3D_ namespace (TLM3D_EB 66,888 and TLM3D_GF 6,012), 150,129 in total. No. They are not interchangeable labels for one source: BK_ records come from the Grün Stadt Zürich tree register (Baumkataster) and TLM3D_ records from swisstopo's swissTLM3D landscape model, with completely separate genauigkeit codings, and the metadata gives the register information more weight because of its capture accuracy.

### Evidence
- SRC_2af3e1e5670c | inventory.geojson, properties.baumnummer prefix (BK_ / TLM3D_) | BK_ 77,229, TLM3D_ 72,900; locator values: 150,129
- SRC_2af3e1e5670c | inventory.geojson, properties.genauigkeit by baumnummer prefix | TLM3D_ rows carry 'TLM3D - ...' genauigkeit values; locator values: 6,012; 66,888
- SRC_9695810b87c3 | inventory-metadata.json, result.sszBemerkungen, sentence 'Auf Grund der Erfassungsgenauigkeit wird den ...' | Register information is given more weight because of its capture accuracy

## 458438b2-6ab8-4519-aee1-fe4db5ecdb88

north.csv has 11,158 rows but only 11,009 distinct Arrond/Invent/No_empl combinations. Yes, a row count would overcount the recorded keys by 149: 129 keys appear more than once, across 278 rows (one key appears 5 times), and 5 rows are exact duplicates of another full row.

### Evidence
- SRC_ed743ed98277 | north.csv, columns Arrond, Invent, No_empl, all 11,158 data rows | 11,158 rows, 11,009 distinct Arrond/Invent/No_empl

## 459ba5de-4725-4d39-81fc-162853319778

The OsmRoad inventory (records with the exact OsmRoad label) has 20,666 records: 5,277 OSM nodes, 15,298 ways and 91 relations.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label OsmRoad, grouped by properties_json.osm_type | 20666 OsmRoad records: way 15298, node 5277, relation 91
- SRC_37c01579003b | SourceGuide.md, paragraph 2 | Exact label membership matters: Building, OsmBuilding and OsmFeature are different ...
- SRC_37c01579003b | SourceGuide.md, paragraph 1 | It is not a new municipal survey.
- SRC_fe6123dfaea6 | Attribution.md, paragraph 6 | Challenge adaptation: the supplied SQLite file is a projection of the Helsinki graph, ...

## 45ef6630-1e6f-44e5-ac09-e047fff788e0

Using the published 2024 England and Wales gas means, 80 'Detached' homes at 15,295.8 kWh and 120 'Purpose built flat' homes at 6,591.3 kWh use 2,014,616.7 kWh (2,014.62 MWh) in total. A 12% reduction would save 241.75 MWh (241,754.0 kWh), worth £16,922.78 at £0.07 per kWh, excluding other charges.

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cells O27, V27 | 2024 gas means: Detached 15,295.8, Purpose built flat 6,591.3; locator values: 2,014.62; 2,014,616.7; A 12% reduction saves 241,754.0 kWh = 241.75 MWh; at £0.07 per kWh that is £16,922.78 (energy charge only)
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## 470ed480-8c9e-4639-94dc-bcf5892ee7f8

Only Wajir qualifies: the upper bound of the one-hour access share under the most pragmatic scenario 7 (walking followed by motorcycle and then vehicle transport) is 37.52% for Garissa; 27.23% for Wajir; 45.67% for Mandera, against the requirement of below 30%. The range is the paper's sensitivity bound from varying every travel speed by ±20%, not a 95% confidence interval.

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 14, Table 3, Scenario 7 column, rows Garissa, Wajir, Mandera | Garissa 35.35 [30.32–37.52]; Wajir 24.21 [21.47–27.23]; Mandera 40.72 [35.72–45.67]
- SRC_4a8d9f329087 | kenya.pdf, page 10, section 'Modelling travel time' | speeds varied ±20% to define upper and lower uncertainty bounds

## 475a06f0-ccc0-47be-9ef4-7febad339fdb

Averaging only recorded hourly rows, the hour label with the highest mean cnt on working days is 17, with a mean of 525.29 rentals over 499 recorded rows, and the hour label with the highest mean cnt on other days is 13, with a mean of 372.73 rentals over 231 recorded rows.

### Evidence
- SRC_9653e8986c3b | hour.csv, workingday=0 and hr=13, cnt column | mean cnt 372.73 over 231 rows
- SRC_9653e8986c3b | hour.csv, workingday=1 and hr=17, cnt column | mean cnt 525.29 over 499 rows

## 47cc824c-55f1-4fae-b4a0-214a1035315b

The mean footprint over the 98 buildings with a polygon is 17,085.10 m² / 98 = 174.34 m²; the denominator is 98, and the 2 Point-only records are excluded rather than counted as zero.

### Evidence
- SRC_19befa46a111 | Buildings.geojson, geometry of all Polygon/MultiPolygon features | 98 polygon footprints, total 17,085.10 m²; locator values: … footprint over the 98 polygon buildings = 17,085.10 / 98 = 174.34 m² (denominator 98; dividing by all 100 would give 170.85 m², which wrongly treats missing outlines as zero)
- SRC_19befa46a111 | Buildings.geojson, feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m² (4,002.485 m² at three decimals)

## 48fc0042-3f5d-4c6b-9990-6f74fc9ad0b2

2,476 of the 2,980 CityGML Building records (83.09%) have at least one OSM enrichment (ENRICHED_BY) link. The join itself has 3,011 links, which is a link count, not a building count, because a building can have several links.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table edges, relationship_type=ENRICHED_BY | 3011 edges, 2476 distinct start Buildings, 2484 distinct end OSM nodes; locator values: 83.09; 2,980
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Use outgoing edge endpoints to follow graph relationships; use distinct endpoints when ...; The schema does not make every join one-to-one.

## 4955ecfb-703f-4b66-bc8c-d620413d0c46

405 stops received the full checklist (431 assessed minus 26 without any identification). The 26 stops without identification were not excluded: only the presence of a line post and/or a shelter was assessed for them, and both were recorded as 'No'.

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 9, section 'Results' | Of these, 26 lacked any form of identification, such as shelters, signage, or informa…; Nevertheless, these stops were not entirely excluded from the analysis; instead, the …; For the remaining 405 stops, all requirements were reviewed.

## 4997f6a7-22f1-4bc1-9977-1587701bafb0

north.csv has 2,320 blank DHP values out of 11,158 records, and 150 present values are at or below zero (all equal to 0).

### Evidence
- SRC_ed743ed98277 | north.csv, column DHP, all 11,158 data rows | DHP: 2,320 blank, 150 zero, 0 negative; locator values: 11,158

## 4a234914-4be4-4e6b-b32d-800b117c82e1

In Table 1 (PDF page 13), the API row has 33 of the 194 emails reported for 2024, about 17.01% of the reported total. No: it is a share of emails sent to the PVGIS functional mailbox, not of all service users, and the report says only a fraction of the 2024 emails were sorted by subject and 19 emails still sit in 'Inbox (pending allocation)'.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 13 (printed p. 11), Table 1, row API and row Total, column 2024 | API = 33, Total = 194 emails in 2024; locator values: 17.01
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 13 (printed p. 11), Table 1, row Inbox (pending allocation), column 2024 | Inbox (pending allocation) = 19
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 13 (printed p. 11), section 3.2 User Queries, sentence 'Table 1 gives a subject breakdown, although ...' | ...ect breakdown, although for 2024 only a fraction of the emails were sorted by subje...
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 13 (printed p. 11), section 3.2 User Queries, sentence 'In 2024 the JRC-PVGIS@ec.europa.eu functional mailbox received ...' | ...e JRC-PVGIS@ec.europa.eu functional mailbox received 194 email requests for assista...

## 4aae90b2-3a8c-46ef-aea4-fdb4f98f2e16

No. The register (Baumkataster) is meant to record the city's street-space trees that Grün Stadt Zürich manages or maintains, supplemented by the fruit-tree inventory, trees of selected public green spaces and private trees; complete coverage of green-space trees is only being implemented step by step. It is therefore a management register of 81,142 records, not a census of every tree: private gardens are covered only selectively (it is limited to city-maintained trees), and woodland is not covered, since even the derived inventory covers the city area excluding forest (Wald).

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.status (value counts) | Grünanlage 47954, Strassenbaum 23257, Obst 7608, Kanton 2312; locator values: 81,142
- SRC_a906ac21f742 | register-metadata.json, result.notes, sentence 'Im Baumkataster werden alle städtischen Bäume ...' | Register scope: all city trees in street space managed or maintained by Grün Stadt Züric
- SRC_a906ac21f742 | register-metadata.json, result.notes, sentence 'Ergänzt wird das Baumkataster durch das ...' | Supplemented by the fruit-tree inventory, trees of selected public green spaces and priv
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Eine flächendeckende Erfassung der Bäume in ...' | Complete coverage of trees in green spaces is planned but only being implemented step by
- SRC_9695810b87c3 | inventory-metadata.json, result.notes, sentence 'Jedoch dient er als Kontroll- und ...' | The register is limited to city-maintained trees; there is no information on trees on pr
- SRC_9695810b87c3 | inventory-metadata.json, result.notes, sentence 'Deshalb soll zur Förderung interdisziplinären und ...' | Even the city-wide inventory covers the city area excluding forest (Wald)

## 4b3ce667-6def-49fa-af78-1792f43e0ad4

Only street tree 00008100_00150580 (Oranienburger Straße) lies outside the inclusive box: at northing 5820500.38479967 it crosses the north edge (northing 5820500) by 0.38 m.

### Evidence
- SRC_3b4b65dd8e3d | strassenbaeume.gml, wfs:member gml:id=strassenbaeume.00008100_00150580, gml:pos | 00008100_00150580: E 391270.01759996, N 5820500.38479967; locator values: 0.38
- SRC_05a9394d05c7 | anlagenbaeume.gml, gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, gml:pos | 838 of 838 points inside the box
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, gml:pos | 394 of 395 points inside the box
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 2 | A strict point-in-rectangle calculation must apply its stated coordinate bounds, rather than treating a query response count as a geometric proof.

## 4b82882b-0564-45c9-9053-d72d7a0fd24c

For flat label 1 with Pset_SpaceCommon.Category 'Residential and Recreation' also required, the AR_Ruum.120_Pindala labels sum to 36.10 m² (1-2 5.10 m², 1-3 5.80 m², 1-1 25.20 m²). The unfiltered flat-label selection would also include 105 (KORIDOR, category Communication & Access, 78.40 m²), giving 114.50 m².

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, AR_Ruum.722_Eluruumi_number = '1' | 4 spaces: 1-2, 1-3, 1-1, 105; locator values: … flat-label selection: sum of valid 120_Pindala labels = 114.50 m² over 4 valid entries; … mmon.Category = 'Residential and Recreation' also required: 1-2, 1-3, 1-1; sum = 5.1 + 5.8 + 25.2 = 36.10 m²
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, AR_Ruum.722_Eluruumi_number on every IfcSpace | 285 IfcSpace; 80 distinct flat labels, 40 '-'
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #58422 AR_Ruum of IfcSpace #58401 '1-2', property 120_Pindala, 722 | 1-2: label '5,1', flat '1', Residential and Recreation
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #58575 AR_Ruum of IfcSpace #58554 '1-3', property 120_Pindala, 722 | 1-3: label '5,8', flat '1', Residential and Recreation
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #76930 AR_Ruum of IfcSpace #76909 '1-1', property 120_Pindala, 722 | 1-1: label '25,2', flat '1', Residential and Recreation
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #79118 AR_Ruum of IfcSpace #79097 '105', property 120_Pindala, 722 | 105: label '78,4', flat '1', Communication & Access

## 4bae11fa-4bef-4534-a5a5-710394f85ef1

With X1 = 0.74, X6 = 2 and X8 = 1, Y1 is 10.36 at X7 = 0.1 (row 74) and 14.52 at X7 = 0.4 (row 554). That is an increase of 4.16, or 40.15% relative to the X7 = 0.1 value.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, row 554, columns A:J | X1 = 0.74, X6 = 2, X8 = 1, X7=0.4: 1 rows; locator values: 14.52; … Y1 from X7 = 0.1 to X7 = 0.4: 10.36 -> 14.52, difference 4.16, percentage change relative to X7 = 0.1: 40.15% (unrounded 40.1544%); … th groups contain the same settings of the other features (X2, X3, X4, X5)
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, row 74, columns A:J | X1 = 0.74, X6 = 2, X8 = 1, X7=0.1: 1 rows; locator values: 10.36
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 4bbadf49-1d40-4132-b402-b7fabe7e0a80

172 Metropolitan Police collisions are dated Sunday (by calendar date) with a recorded time from 00:00 inclusive to 02:00 exclusive. No, they should not be moved into Saturday: the analysis conventions say these questions use the recorded calendar date, not a renamed Saturday-night shift, so they stay on Sunday.

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 72 (collision date) | date format (DD/MM/YYYY)
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, date, time, day_of_week=1, police_force filter | 172 Sunday 00:00-02:00 collisions
- SRC_6ff2cf7300da | Analysis.md, paragraph 3 | analysis convention

## 4c061b01-0e8a-4db6-a47e-5a9b650af020

No. The authors state that the presence of a bus shelter (CS2) is not a legislative requirement, although a shelter that is installed must meet specific requirements. In their own evaluation they nevertheless listed 'Existence of bus shelter' as critical stop requirement CS.2, and 34.11% of stops had a shelter.

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 11, section 'Critical requirements' | The presence of a bus shelter (CS2) at each stop is not a legislative requirement, bu…; If a stop has a bus shelter, it must meet specific requirements.; As of the date of the study, 34.11% of the stops had a bus shelter, and the degree of…
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement CS.2 | CS.2 (critical, stop itself): Existence of bus shelter
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement CS.3 | CS.3 (critical, stop itself): Bus shelter side/ centre, min step access. 0.90 m
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement CS.4 | CS.4 (critical, stop itself): Bus shelter clear width 1.50 m to 25 cm in height and 1

## 4c7b0f6d-6d9e-4cb5-8efd-804d0d50128e

Yes, as a historical map statistic: the 2021 v200 map labels 320.0 km² as Tree cover within the 2020 City of Cape Town boundary (13.08% of the valid mapped area). A defensible label is "Mapped Tree cover class area, ESA WorldCover 2021 v200 (10 m), 2020 City of Cape Town boundary", which does not present it as measured canopy, a tree count or a current survey.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²; locator values: 13.08
- SRC_c0bd49744fb1 | ProductNotes.txt, section 2 (Classification values) | Tree cover includes areas dominated by trees with cover of at least 10%; other surface...
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 2 | These files support historical map-based analyses.
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## 4d72e11f-a726-4ad0-9216-df66b1215c51

In the passenger-feedback pilot, 25 of the 77 minibuses also had telematics devices, a proportion of 32.47% (25/77), so 52 minibuses had feedback collection without those devices. Passenger comments are worth collecting because, as the report notes, the data from these sensors does not provide any context in terms of why the driver may be behaving in certain ways, whereas open-ended comments provide information on why a vehicle may be at risk for unsafe driving—such as tired or distracted drivers—and on passenger preferences beyond safety, such as amenities and quality of service.

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.26 (original p.27, printed p.24) | 77 minibuses with feedback; telematics on 25; The data from these sensors does not provide any context in terms of why the dri; Open-ended comments provide information on why a vehicle may be at risk for unsa; locator values: 32.47
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 4d96b5e9-bd18-4732-b3f0-3df0f60a1324

X6 takes the codes 2, 3, 4 and 5 (192 rows each). No, the supplied catalogue does not say which code means north: Metadata.json describes X6 only as "Orientation" (integer, no units) with no legend for the codes, and the SourceGuide says not to add an unprovided compass legend.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 2 to 769, columns F | X6 codes 2, 3, 4, 5
- SRC_584fe4da9221 | Metadata.json, data.variables[name=X6] | X6: Orientation, Integer, units null
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | no compass legend to be added; variable definitions; no compass legend or unit; simulation alternatives

## 4dbd5921-8a62-4012-ba55-4cf64d8acba2

No, not both. At label 2012-03-25 01:15:00, MT_003 is 1.74 kW, MT_162 is 0.00 kW: MT_162 agrees, but MT_003 does not. Across all 8 clients, 2 are non-zero at that label, so the publisher's statement that the March clock-change hour is zero for all points is not literally true in this file.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, columns MT_003, MT_057, MT_125, MT_162, MT_200, MT_279, MT_347, MT_370, timestamp 2012-03-25 01:15:00 (line 43110) | values at this label: MT_003 1.74, MT_162 0.00 kW
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_003, rows timestamp 2012-03-25 00:00:00 to 2012-03-25 23:45:00 (lines 43105-43200) | MT_003 2012-03-25: 0 zero rows of 96, mean 1.90 kW
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-03-25 00:00:00 to 2012-03-25 23:45:00 (lines 43105-43200) | MT_162 2012-03-25: 8 zero rows of 96, mean 164.34 kW, mean excl. zeros 179.28 kW; locator values: 0.00
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column timestamp, date labels 2011-03-27, 2012-03-25, 2013-03-31, 2014-03-30 | spring clock-change days, 96 rows each; locator values: 0.00
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 4, sentence 3 | Every year in March time change day (which has only 23 hours) the values between 1:00 am
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 4, sentence 1 to sentence 2 | All time labels report to Portuguese hour. However all days present 96 measures (24*4).
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.; locator values: Timestamps are used as literal labels (rows labelled D = D 00:00:00 to D 23:45:00), without shifting

## 4dfaccaa-548c-48cd-8d45-a100c159515b

No: value 50 is the class code for Built-up in the raster legend (TIFF legend tag), so the cell is mapped as Built-up. Class codes identify categories; they are not probabilities or counts of objects, so 50 does not mean a 50% chance of anything.

### Evidence
- SRC_64eab3416b2b | cape_town_2020.tif, TIFF tag legend | 50 = Built-up
- SRC_c0bd49744fb1 | ProductNotes.txt, section 2 (Classification values) | Codes identify classes; they are not probabilities or individual-object counts.; Built-up includes buildings, roads and other constructed surfaces; urban parks and...

## 4e41abc3-3226-41de-b439-fac8b9f02480

Weston Park has 341 DLR records (Site_name field), and the mean of their recorded Act_height values, using every matching record, is 7.54.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Site_name = "Weston Park", Act_height | 341 records; raw mean Act_height 7.54
- SRC_36c9e32d5795 | Analysis.md, paragraph 4 | DLR raw Act_height summaries use every matching numeric value, including zero, unless the question explicitly asks for a positive-only filter.

## 4e70ec57-1f46-4342-a8b6-aca5e515927c

agency.txt names Transport Victoria as the agency of this feed (the source manifest lists the publisher as Department of Transport and Planning, Victoria / Transport Victoria). Its stop times should be read in the agency time zone, Australia/Melbourne, as the reading guide instructs; over the feed's calendar span that zone is at AEDT (UTC+11:00).

### Evidence
- SRC_179f38e05b94 | agency.txt, agency_id=1, agency_name and agency_timezone | agency_name=Transport Victoria; agency_timezone=Australia/Melbourne
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 3 | Use the agency time zone.

## 4e8a831e-db7e-4c5f-ba2a-38c43fff3c52

No. MT_162 used 7,531.02 kWh on the rows labelled 2012-06-18 (Monday) and 6,812.83 kWh on 2013-06-18 (Tuesday), a change of -9.54%, but two single dates cannot show that a retrofit worked. The file contains only quarter-hour power values, with no record of any intervention, weather, occupancy or operating changes, the weekdays differ, and daily energy varies widely (in 2012-06 it ranged from 4,080.33 to 8,715.80 kWh; in 2013-06 it ranged from 1,898.20 to 7,363.73 kWh).

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-06-18 00:00:00 to 2012-06-18 23:45:00 (lines 51265-51360) | MT_162 2012-06-18: 96 rows, sum 30,124.07 kW-values, en…; locator values: … to 2013-06-18: 6,812.83 - 7,531.02 = -718.19 kWh = -9.54% relative to the 2012-06-18 value; Context, MT_162 daily energy across 2012-06 (30 date labels): min 4,080.33, mean 7,034.77, max 8,715.80 kWh; single days vary widely
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2013-06-18 00:00:00 to 2013-06-18 23:45:00 (lines 86305-86400) | MT_162 2013-06-18: 96 rows, sum 27,251.33 kW-values, energy 6,812.83 kWh
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 4e909e0b-34a7-4046-bc25-8e55cf2f88f7

Treating the trunk of tree 00008100_0014f10e as a perfect circle, its recorded circumference (stammumfg = 100 cm) gives a diameter of 100 / π = 31.83 cm.

### Evidence
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:element name=stammumfg, xsd:documentation | stammumfg = Stamm Umfang in cm; locator values: … trunk diameter = circumference / pi = 100 / 3.141593 = 31.83 cm (= 0.32 m; unrounded 31.8310 cm)
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0014f10e, stammumfg | 00008100_0014f10e: stammumfg = 100

## 4f8a6762-e487-4eff-a17e-1439774d3641

The supplied version 3 CSV has 812,636 data rows (812,637 lines including the header on line 1), which is fewer than one million. No, they should not be described as real homes surveyed: each row is a simulated parameter configuration, and the SourceNote says "The study describes physics-based simulations using jEPlus/EnergyPlus and construction templates, not a municipal address census".

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, header line 1 to last line 812,637 | 812,637 lines = header + 812,636 data rows
- SRC_63cc71defad6 | SourceNote.txt, sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus and constructio

## 4f9660d7-f3d2-4c7b-8f29-dcacafd1ca95

5 Miners Cabins are drawn beside the fire-engine house. Their yellow fill means frame construction according to the key; the 1 is the number of stories (one storey) and the X is the key's roof-covering mark. So the X does not mean the cabins are closed: the key defines it as a roof symbol, and a map symbol is not a record of current condition.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, grey=IRON, brown=ADOBE, green=SPECIALS
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, label 'Miners Cabins' at pixels x3619-3967, y7070-7420, and the small yellow outlines beside it | 5 yellow cabin outlines
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, label 'Fire Eng. Ho.' at pixels x3826-3951, y7013-7113 | Fire Eng. Ho.: building fill, storey number, roof mark
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 4fa4902f-c43a-4276-bbbb-ffa11b703f8d

Using the workingday flag and one day.csv row per date, the average daily cnt is 4,584.82 rentals on working days (2,292,410 / 500 dates) and 4,330.17 on other days (1,000,269 / 231 dates).

### Evidence
- SRC_7824dbf4af25 | day.csv, workingday=0, cnt column | 231 dates, sum 1,000,269; locator values: 4,330.17
- SRC_7824dbf4af25 | day.csv, workingday=1, cnt column | 500 dates, sum 2,292,410; locator values: 4,584.82

## 500b8f3b-c95a-498f-ac8a-94fde998e5f8

The stored centre of Lautatarhankatu 10 (center_x 25498468.916, center_y 6675083.217 in EPSG:3879 metres) is at WGS84 longitude 24.972404, latitude 60.188577. The location field's SRID 7203 "cartesian" is Neo4j's generic cartesian point type, not a geographic coordinate system: its numbers are the same EPSG:3879 metres, not degrees, so they must be transformed before use as a pin.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: center_x, center_y, location | stored centre E 25498468.916, N 6675083.217 (EPSG:3879); location srid 7203 cartesian; locator values: 24.972404; 60.188577
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, label Dataset, properties_json.crs | crs = urn:ogc:drf:crs:EPSG::3879
- SRC_cf3491f58108 | SourceProjection.json, coverage.original_properties | Neo4j points are represented by their API JSON objects.
- SRC_37c01579003b | SourceGuide.md, paragraph 4 | Projected coordinates use EPSG:3879 metres; z is in metres.

## 505ad393-7830-46d5-ac76-5d9eb921eafd

Using P = S x PF for 2018/2019, the maximum of 1,708,346.72 kVA times the recorded power factor at system peak of 0.9898 (98.98%) gives 1,690,921.58 kW (about 1,690.92 MW). This is a hypothetical estimate under the question's formula, not a published value.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells B42 and I42 | 2018/2019: max kVA 1,708,346.72, power factor 0.9898; locator values: 98.98; 1,690.92; 1,690,921.58
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Power factor at system peak (%)' | definition of 'Power factor at system peak (%)'

## 509b3d77-2779-4b59-acf8-6651158deb64

The 3,011 ENRICHED_BY rows are 3,011 links (2,712 to OsmBuilding and 299 to OsmPOI), and they connect 2,476 distinct CityGML Building records to 2,484 distinct OSM objects. The three counts differ because one building can link several OSM objects and one OSM object can be linked from several buildings.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table edges, relationship_type=ENRICHED_BY | 3011 edges, 2476 distinct start Buildings, 2484 distinct end OSM nodes; locator values: Links by OSM target label: OsmBuilding = 2712
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Use outgoing edge endpoints to follow graph relationships; use distinct endpoints when ...; The schema does not make every join one-to-one.

## 50c85974-22e1-408e-8d20-0000b21a8a1f

No. The supplied dictionary gives Photovoltaic_Power the unit 'kWh/year' and describes it as 'Energy generated annually by photovoltaic systems installed in the building' (ReadMe row 28), which is an annual energy quantity, whereas kW is a unit of power, so the column name alone does not justify a kW label; the dictionary supports kWh/year.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, column Photovoltaic_Power (AA), all data rows | 65 distinct values: 0 to 1233.25
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A28 and D28 | Photovoltaic_Power unit 'kWh/year', Output
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells E28 | Photovoltaic_Power: Energy generated annually by photovoltaic systems installed in th

## 50e252e0-68ac-4ac1-a4c6-7b3863e53fde

For the first hourly row (1 January 2011 hour 0), the stored normalised temp is 0.24. Under the Readme's convention (divided by 41) that is 0.24 x 41 = 9.84 °C, while under the publisher metadata's convention ((t - t_min) / (t_max - t_min) with t_min = -8 and t_max = 39) it is -8 + 0.24 x (39 - (-8)) = 3.28 °C. The two conventions disagree by 6.56 °C for the same stored value.

### Evidence
- SRC_2b60cf6d4341 | publisher_metadata.json, data.variables[name=temp].description | temp: Normalized temperature in Celsius. The values are derived via (t-t_min)/(t_max-t_min), t_min=-8, t_max=+39 (only in hourly scale); locator values: 0.24; 3.28; The two conventions disagree by 6.56 deg C for the same stored value (Readme 9.84 vs metadata 3.28)
- SRC_9653e8986c3b | hour.csv, instant=1 (first row), temp | temp = 0.24
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field temp | temp: Normalized temperature in Celsius. The values are divided to 41 (max); locator values: 0.24; 9.84
- SRC_2b60cf6d4341 | publisher_metadata.json, data.last_updated | last_updated = Sun Mar 10 2024
- SRC_2b60cf6d4341 | publisher_metadata.json, data.variables[name=temp].units | units = C

## 524c7138-8db1-4a99-9267-a3c34deff6c4

6 N57 departures toward KLIA2 leave Nilai Sentral from 07:00 up to, but not including, 09:00 on Tuesday 3 November 2026: 07:05, 07:25, 07:45, 08:05, 08:25, 08:45.

### Evidence
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id R1705003_T8 to R1705003_T13, stop_id NS_NS departure_time | 6 departures: 07:05, 07:25, 07:45, 08:05, 08:25, 08:45

## 5266a198-becd-4f58-b04d-0b6ed0d281e5

No. coverage.csv gives L'Île-Bizard / Sainte-Geneviève the code 22, while the dictionary PDF lists 'L’Île-Bizard-Sainte-Geneviève' as 24 (p.1), the same code the PDF also gives Lachine. Check the code against the data files (ARROND together with ARROND_NOM) before joining by borough number rather than trusting either document.

### Evidence
- SRC_802b7f615d88 | coverage.csv, row Numéro=22 (L'Île-Bizard / Sainte-Geneviève) | non; non; EXCEL; non; données non disponibles
- SRC_38ac8a9325e9 | dictionary.pdf, page 1, Unité géographique list | L’Île-Bizard-Sainte-Geneviève (24)

## 52e3a554-e897-4d68-872f-0dd978231482

No. The 3D crown width is not a measured canopy width: the 3D processing scales standard trunk and crown parts to the tree's total-height attribute (Hoehe) and derives a matching width from that, and the metadata says this width did not come from measurements. It must not be used for a clearance decision, which needs a field measurement; even the height input is LiDAR with Datenstand 2018.

### Evidence
- SRC_9695810b87c3 | inventory-metadata.json, result.sszBemerkungen, sentence 'Basierend auf dem Attribut "Hoehe", welches ...' | Standard trunk and crown parts are scaled to the total-height attribute Hoehe
- SRC_9695810b87c3 | inventory-metadata.json, result.sszBemerkungen, sentence 'So stimmt das 3D-Objekt in der ...' | The 3D object matches the height attribute and has a fitting width, which did not come f
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 2, sentence 'Model/drawing results are not verified present-day ...' | Model/drawing results are not verified present-day physical measurements

## 52e3ea7a-fc8e-4731-94a8-b68248fc6257

190 Metropolitan Police casualty records are explicitly e-scooter-flagged (escooter_flag = 1, 'Casualty was using an e-scooter'), across 184 distinct collisions, compared with 247 e-scooter-flagged vehicle records. The two totals need not match because a casualty record and a vehicle record are different units: the vehicle flag marks the vehicle as an e-scooter, while the casualty flag marks an injured person who was using one, so an uninjured e-scooter rider has no casualty record and one e-scooter can carry several casualties; the two flags were also introduced at different times (the vehicle flag in 2023, the casualty flag in 2025).

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1678 (vehicle escooter_flag) | vehicle escooter_flag 1 = Vehicle was an e-scooter
- SRC_a1c476447c98 | dft-road-casualty-statistics-vehicle-2025.csv, escooter_flag=1, collision police_force filter | 247 flagged vehicles, 246 collisions
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1815 (casualty escooter_flag) | casualty escooter_flag 1 = Casualty was using an e-scooter
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, escooter_flag=1, collision police_force filter | 190 flagged casualties, 184 collisions
- SRC_4c615a5c9e17 | Publisher.html, Revisions, September 2026 entry | PPT coding improved; e-scooter flag added

## 5368dab4-9404-4eca-84bc-0d772128861a

No. The 2010 total in historic-monthly.csv (5,785,469) carries no unit, no energy carrier (gas or electricity) and no meter or block label; the catalogue (legacy-metadata.json) says the dataset contains gas and electricity readings, with electricity split between blocks. Before converting we would need the unit of the values, which carrier and meter the figures cover, and an emission factor for that carrier and year, none of which the supplied sources give; Analysis.md says not to infer missing units from a file's title.

### Evidence
- SRC_1ca120860499 | historic-monthly.csv, column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469
- SRC_1ca120860499 | historic-monthly.csv, row Totals (line 14), column 2010 | 2010 Totals = 5,785,469
- SRC_b12998e7aab5 | legacy-metadata.json, result.notes | dataset contains gas and electricity readings, electricity split by block
- SRC_1ca120860499 | historic-monthly.csv, header row (line 1) and row labels | only year labels and month names; no unit or carrier
- SRC_965feae5515b | Analysis.md, paragraph 4, sentence 5 | Do not infer missing units, geometries, fuel breakdowns or field definitions merely from…

## 536d820d-99e2-4282-9878-c362e849295d

Assuming a circular crown with a diameter of 6 to 9 m, the crown area ranges from 28.27 m² to 63.62 m² (pi x radius²), and 4,456 DCC records carry the Spread band "6-9m (Diameter)". No, adding those circles would not give measured canopy cover: the circle is an assumption applied to a diameter interval, not observed canopy geometry, and the export has no crown outlines or positions to account for overlap.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Spread = "6-9m (Diameter)" | 4456 records
- SRC_36c9e32d5795 | Analysis.md, paragraph 3 | The circular-crown exercise explicitly assumes a circle and uses the supplied diameter interval; it does not create observed canopy geometry.

## 538aff5b-c39d-4c0a-923b-04ef1a564ba3

Of the 12 register records within 75 m of WD-10651 (anchor included), 4 have a planting year of 2000 or later, which is 33.33% of all selected entries.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.baumnummer=WD-10651 (feature baumkataster_baumstandorte.28267) | anchor lon/lat 8.516043, 47.346903
- SRC_6d18ee871a91 | register.geojson, all features within 75 m of WD-10651 (EPSG:2056) | 12 records within 75 m incl. anchor; locator values: 2000 / 60 = 33.33
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'For hypothetical planar distance/area questions, transform ...' | Euclidean metres in EPSG:2056, radius boundary included
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Hypothetical computations do not certify current ...' | Hypothetical computations do not certify current ground conditions

## 53949fcf-9dc3-4002-95f9-db954b866796

For the Eastern blocks study, the 95th percentile of Z for the 1,648,477 classification-code-2 point records is 9.86 m (9.859 m), and the admissible 95th percentile of the raster DSM-DTM height difference (0 to 30 m) is 11.56 m. No, they are not both heights above ground: point Z is the recorded elevation of each return above the vertical datum (Newlyn datum in the publisher metadata), whereas only DSM minus DTM measures surface height above the terrain, and Analysis.md asks to keep point Z and surface-minus-terrain height distinct.

### Evidence
- SRC_f0fbee606ae6 | survey.laz, point records, fields Z and classification=2, inside Eastern blocks study | 1,648,477 code-2 records; p95 Z 9.859 m
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study polygon geometry, EPSG:27700; locator values: 11.56
- SRC_6341327af7f5 | surface.tif, band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | DSM-DTM values for p95
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | terrain values subtracted for Eastern blocks study
- SRC_4d4d5999b8ba | Analysis.md, paragraph 1 ('This packet uses the...') | preserve source elevations and distinguish point Z from surface-minus-terrain height.

## 53989afc-5210-405f-98ae-3e289be5c5d2

For X1 = 0.98, X7 = 0.4 and X8 = 1, Y1 ranges from 32.26 at X6 = 2 and 3 (rows 530, 531) to 32.53 at X6 = 5 (row 533), a spread of 0.27.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 530, 531, 533, columns A:J | Y1 min 32.26, max 32.53 in subset; locator values: 0.27
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 530, 531, 532, 533, columns A:J | X1 = 0.98, X7 = 0.4, X8 = 1: 4 rows; locator values: 32.26; 32.53
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 539eea94-8859-47f1-9050-8ac8958e1bd1

The Harbour-crossing study selects more classification-code-9 point records: 712,739, against 282,068 for the Northern pocket study (430,671 more). These are counts of point records, not areas, so they should not be converted into square metres.

### Evidence
- SRC_f0fbee606ae6 | survey.laz, point records X/Y on or inside Northern pocket study, classification field | 556,423 records in Northern pocket study; locator values: Code 9 comparison: Harbour-crossing study selects more (712,739 records) than Northern pocket study (282,068); difference = 430,671 records
- SRC_f0fbee606ae6 | survey.laz, point records X/Y on or inside Harbour-crossing study, classification field | 2,486,995 records in Harbour-crossing study
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=e40bb16a-6a8a-45f2-8c7e-9d232ba64f68 (properties.name=Harbour-crossing study) | Harbour-crossing study polygon geometry, EPSG:27700; locator values: 712,739
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=d07483f9-f50c-40ba-a795-fd69b7440af6 (properties.name=Northern pocket study) | Northern pocket study polygon geometry, EPSG:27700; locator values: 282,068
- SRC_4d4d5999b8ba | Analysis.md, paragraph 4 ('Raw height differences retain...') | for point selections include polygon boundaries and exclude hole interiors. Count act

## 54bf8891-5067-4f8a-931c-b2e0af56d50e

35,136 rows carry a 2012 timestamp, 96 for each of its 366 date labels. No, the excess over a 365-day year (365 x 96 = 35,040) is not evidence of duplicates: 2012 is a leap year, so 366 x 96 = 35,136 quarter-hours are expected, and the file has no duplicate timestamps.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column timestamp, rows starting 2012- | 35136 rows with a 2012 timestamp; locator values: 35,040
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 54cc3f4c-8d6f-43db-ba47-dc649495464b

The checklist has 12 critical and 11 non-critical requirements (23 in all). The critical ones split into 5 for access to the stop (CA) and 7 for the stop itself (CS); the non-critical ones split into 2 for access to the stop (NCA) and 9 for the stop itself (NCS).

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 7, section 'Data collection and methodology' | As a result, a total of 12 critical requirements and 11 non-critical requirements wer…; To facilitate the evaluation process, each requirement was assigned a unique identifi…
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3 (Requirements analysed) | ids listed: CA 5, CS 7, NCA 2, NCS 9

## 5681338e-d065-411c-bd8d-819de2da3453

Holding every feature except X6 fixed creates 192 matched groups (each of 4 rows), and every group includes all 4 recorded X6 codes (2, 3, 4 and 5).

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 2 to 769, columns A:J | 192 groups over X1, X2, X3, X4, X5, X7, X8
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 568f28d2-0503-4299-8c04-739e4cbaef2f

Because requirement CS.5 calls for 2 horizontal contrasting stripes 5–10 cm wide, placed at 0.70–0.80 m and 1.40–1.70 m above the floor, whereas the Burgos shelters have five bands that are narrower than required. The authors found that none of the installed shelters met this requirement, so the number of stripes alone does not make them compliant.

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement CS.5 | CS.5 (critical, stop itself): Appropriate and clear identification of transparent or; locator values: 0.70; 1.70
- SRC_4007ccef1d66 | burgos.pdf, page 11, section 'Critical requirements' | None of the installed bus shelters meet the requirement for ‘transparent enclosure si…; The current bus shelters have five horizontal bands of smaller width than required.
- SRC_4007ccef1d66 | burgos.pdf, page 16, section 'Discussion' | While some shelters already include signage, they do not meet the required standard o…

## 585a7a0d-238a-44eb-bd98-155733aa2f78

The record is gisid 00008100_00229f65 (park tree, Monbijou Park, Acer pseudoplatanus; stammumfg 35 cm, pflanzjahr 2007, standalter 19.0), with kronedurch and baumhoehe both stored as 0. No, these fields alone do not establish that the tree was removed: the record is still returned in the register, the schema's 18 elements include no removal or status field, and the source guide says: "Do not silently fill nulls or reinterpret zero measurements as a removal event."

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_00229f65, kronedurch and baumhoehe | 00008100_00229f65: kronedurch=0, baumhoehe=0; locator values: 19.0
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Do not silently fill nulls or reinterpret zero measurements as a removal event.
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:complexType name=anlagenbaeumeType, xsd:sequence, all 18 xsd:element children | 18 elements (gisid, pitid, standortnr, kennzeich, namenr, art_dtsch, art_bot, gattung_deutsch, gattung, art_gruppe, pflanzjahr, standalter, kronedurch, stammumfg, baumhoehe, eigentuemer, bezirk, geom); none is a removal or status field

## 59c283d8-8fbe-47f9-bba2-02dcdbb7ab1d

No. The paper's checklist item NCS.7 reads '0.45 cm seat height clearance from ground +/- 2 cm in the shelter', and a ±2 cm tolerance that is larger than the 0.45 cm value shows the unit is wrong (0.45 m, i.e. 45 cm, would be plausible), but the paper never corrects it. NCS.7 is a non-critical assessment item reported only as compliance (met in the majority of cases, 98.71%), not a construction specification, and the full S1 checklist is not supplied, so the governing regulation should be checked before using the figure.

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 15, section 'Non-critical Requirements' | The seat height requirement (NCS7) is met in the majority of cases (98.71%).
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement NCS.7 | NCS.7 (non-critical, stop itself): 0.45 cm seat height clearance from ground +/- 2 cm in t

## 5a6fdc12-8fa7-4a11-bd5d-f69cbeadfbb0

They are not calendar-year 2024 figures: the gas year 2024 covers mid-May 2024 to mid-May 2025, and the electricity year 2024 covers February 2024 to January 2025.

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Cover sheet, cell A4 | the gas year 2024 refers to the period mid-May 2024 to mid-May 2025.
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Cover sheet, cell A11 | the electricity year 2024 refers to the period February 2024 to January 2025.
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## 5a7896d5-f097-438b-b9ee-7f8fb2775283

No. Downloading the frozen files today does not turn the inventory's positions and heights into 2026 observations: the inventory's datenstand values run from 2021-07-06 to 2022-12-15, and its catalogue was last updated 15.12.2022. The input years to mention are Baumkataster (GSZ tree register) Datenstand 2021, swissTLM3D landscape model (swisstopo) Datenstand 2021 and LiDAR tree heights (Kanton Zürich) Datenstand 2018: positions come from the tree register and swissTLM3D, and heights from the LiDAR data.

### Evidence
- SRC_2af3e1e5670c | inventory.geojson, properties.datenstand | datenstand 2021-07-06 08:50 to 2022-12-15 15:57
- SRC_9695810b87c3 | inventory-metadata.json, result.sszBemerkungen, sentence '- Baumkataster von Grün Stadt Zürich; ...' | Data basis (Datengrundlage) of positions and heights
- SRC_9695810b87c3 | inventory-metadata.json, result.sszBemerkungen, sentence '- Landschaftsmodell swissTLM3D: Bodenbedeckung - Einzelbäume ...' | Tree positions also come from the swissTLM3D landscape model (swisstopo)
- SRC_9695810b87c3 | inventory-metadata.json, result.sszBemerkungen, sentence '- LIDAR-Daten vom Kanton Zürich (https://www.geolion.zh.ch/geodatensatz/show?gdsid=24); ...' | Tree heights come from cantonal LiDAR data
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 2, sentence 'Model/drawing results are not verified present-day ...' | Model/drawing results are not verified present-day physical measurements

## 5affc88c-d748-4a5e-a23c-e02dbaf11868

No. The La Trobe St entrance (vic:rail:FGS_EN2) is marked wheelchair_boarding = 1, but its only pathway records are stairs, so the supplied graph has no route without stairs (modes 1, 5, 6 and 7) to platform 1 (stop 10920); with all modes allowed the route takes 102 seconds (1 minute 42 seconds) and uses stairs. We can conclude only that the modelled pathway graph gives no step-free route from that entrance, which conflicts with its accessible flag; it does not prove the physical entrance is inaccessible, because model routes are not physical-accessibility guarantees.

### Evidence
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:FGS_EN2_vic:rail:FGS_DP2_stairs_1, vic:rail:FGS_DP2_vic:rail:FGS_DP3_stairs_1, vic:rail:FGS_DP3_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN2 -> 10920 legs total 102 s
- SRC_4777e72e4288 | pathways.txt, rows with from_stop_id or to_stop_id=vic:rail:FGS_EN2 | 1 links touch vic:rail:FGS_EN2
- SRC_9d999a4195e2 | stops.txt, stop_id=vic:rail:FGS_EN2, wheelchair_boarding | wheelchair_boarding=1
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native traversal secon
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## 5b0c8179-f6af-4637-8085-4a13eb1d98aa

Yes, among the 10,175 DLR rows with blank Location, 32 still have a nonblank Site_name, while 10,143 have both fields blank, so the two are not always missing together.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Location blank AND Site_name trimmed nonblank | 32 records; locator values: 10,143; 10,175
- SRC_3670aa7c7878 | DLR.json, Location, trimmed nonblank | 6060 of 16235 records; locator values: 10,175
- SRC_3670aa7c7878 | DLR.json, Site_name: IS NULL vs trimmed empty | null 0; blank after trim 10143
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | A null-only check differs from a trim-aware missing-text check.

## 5bb6e3a7-2393-4da6-bcb0-0f28e9015506

The published cumulative net total rose from 43,893 trees in the 2023 entry to 114,201 in the 2025 entry, an increase of 70,308 trees. This reconciles exactly with the intervening annual net entries, 25,782 (2024) and 44,526 (2025), which sum to 70,308.

### Evidence
- SRC_6eef62cb8980 | records.csv, annee=2023, solde_net_cumule | 2023 cumulative net = 43893; locator values: 114,201
- SRC_6eef62cb8980 | records.csv, annee=2025, solde_net_annuel | 2025 annual net = 44526; locator values: 70,308
- SRC_6eef62cb8980 | records.csv, annee=2024, solde_net_annuel | 2024 annual net = 25782
- SRC_6eef62cb8980 | records.csv, annee=2025, solde_net_cumule | 2025 cumulative net = 114201; locator values: 70,308
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of net since 2020
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.modified | catalogue modified 2026-05-12T11:45:02+00:00
- SRC_1a80f3e7097f | SourceGuide.txt, paragraph 1 (flows, stock, negative removals, June 2025 update) | annual counts are flows; cumulative net is a stock; CSV stores removals negative; 2025 data updated June 2025

## 5c2a53c3-11cf-47c5-ac1d-c345cc0d7f1f

Removing exact Common_nam values excludes 118 "Stump", 40 "Vacant tree pit" and 8 "Unknown - Dead" records (166 in total), leaving 16,069 of the 16,235 DLR records. No, the remainder is not a verified living-tree census: Analysis.md says the screen does not certify the remaining records as living trees, the DLR metadata calls the data a partial representation, and it still includes entries such as "Suitable location" (53).

### Evidence
- SRC_3670aa7c7878 | DLR.json, Common_nam in (Stump, Vacant tree pit, Unknown - Dead) | Stump 118; Vacant tree pit 40; Unknown - Dead 8; locator values: 16,069; 16,235
- SRC_36c9e32d5795 | Analysis.md, paragraph 4 | It does not certify the remaining records as living trees.
- SRC_2c9766a7c172 | DLR_metadata.json, result.notes | A dataset containing trees in the DLR area in 2019. This dataset is only a partial representation of the actual tree count within DLR and contains fields such as Location, Species, Height, Spread, Trunk and Age. Please note this data is for information purposes only and may not be an exact represen…
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | They are complete selected historic inventory resources, not an asserted current census of all living trees.

## 5c65005b-1ba0-46f1-b7ac-31b241392bba

No. The Kenya study models travel time to the nearest urban centre on a 1 km grid from roads, land cover, elevation and travel barriers, and it considers physical access only. It contains no street-side, pavement, kerb or step-free route information, so it cannot tell a resident which side of their street has a safe step-free route.

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 18, section 'Limitations' | physical access only; not affordability; centre size/services not distinguished
- SRC_4a8d9f329087 | kenya.pdf, page 17, section 'Limitations' | nearest centre may be bypassed; insecurity not accounted for
- SRC_4a8d9f329087 | kenya.pdf, page 10, section 'Modelling travel time' | analysis at 1 km resolution

## 5d428a4f-e736-430a-8969-024ecdfd7ce9

98 of the 100 supplied buildings (98.00%) have a Polygon or MultiPolygon shape and can be included in a polygon-footprint total; 2 (2.00%) would be left out because their shape is only a Point (AFNXDGS3A76N and RPJ52H7SWNR2).

### Evidence
- SRC_19befa46a111 | Buildings.geojson, geometry.type of every feature | 98 polygon shapes, 2 Point shapes
- SRC_c49f7085fa41 | Records.json, all 100 objects, field rnb_id | 100 building objects, 100 distinct rnb_id
- SRC_19befa46a111 | Buildings.geojson, feature id=AFNXDGS3A76N, geometry | AFNXDGS3A76N shape is a Point
- SRC_19befa46a111 | Buildings.geojson, feature id=RPJ52H7SWNR2, geometry | RPJ52H7SWNR2 shape is a Point
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 1 | "Field meanings, paraphrased from the official API documentation linked in Collection.json: point locates a building in WGS84; shape is its representative geometry and can be a Point, Polygon or MultiPolygon."

## 5d8c502c-b3a1-44f8-b688-79c0a144fa72

For X1 = 0.98, X7 = 0.4 and X8 = 1, the smallest hypothetical score S is 32.66, at X6 = 4 (row 532: Y1 = 32.49, Y2 = 32.83), with no tie. The other settings score X6 = 2: 32.82, X6 = 3: 32.80, X6 = 5: 32.79 (S = 0.5 x Y1 + 0.5 x Y2, a question-defined hypothetical score).

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 530, 531, 532, 533, columns A:J | X1 = 0.98, X7 = 0.4, X8 = 1: 4 rows; locator values: 32.49; 32.83
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 530, 532, columns A:J | S min 32.66, max 32.815 in subset; locator values: 32.49
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 5d9abeb5-baba-4125-8e96-42074f3559f2

No. The catalogue and the data dictionary describe the data as trees owned by the municipality (the public domain): street trees and off-street trees in parks and public places, so trees in people's private gardens are outside its scope. It is not complete even for public trees: the catalogue's territory lists only 14 borough codes, the catalogue notes that park trees are not shown in some boroughs and the dictionary notes that street trees are absent for some boroughs.

### Evidence
- SRC_1da2ffe130b7 | catalogue.json, result.notes | Données sur les arbres appartenant à la municipalité, désignés du « domaine public »
- SRC_1da2ffe130b7 | catalogue.json, result.notes, last sentence | dans certains arrondissements, les arbres de parcs ne sont pas indiqués
- SRC_1da2ffe130b7 | catalogue.json, result.territoire | 14 borough codes
- SRC_38ac8a9325e9 | dictionary.pdf, page 1, Métadonnées | Description * Collection des données des arbres de propriété municipale, appelé « Dom; Territoire concerné Montréal (Arrondissement sous GDV)
- SRC_38ac8a9325e9 | dictionary.pdf, page 3, Métadonnées | Pour certains arrondissements, les arbres de rue ne sont pas présents.
- SRC_38ac8a9325e9 | dictionary.pdf, page 3, field Propriété | Propriété : Propriétaire de l’arbre : Ville Copropriété : Propriété repartie entre la

## 5f4214ba-e320-470b-80e9-f53564d45ba3

In 2025, 727 West Midlands casualties were under 16 (recorded ages 0 to 15). 125 casualties have age missing (age_of_casualty = -1, 'Data missing or out of range'), and 10 are recorded as age 0, which are valid infant ages included in the under-16 count rather than treated as missing.

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=20 (collision_index) | West Midlands (police_force 20): 4,738 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 22 (collision police_force) | police_force 20 = West Midlands
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1699 (casualty age_of_casualty) | age_of_casualty -1 = Data missing or out of range
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, age_of_casualty, joined to collision police_force via collision_index | West Midlands (police_force 20): 727 aged 0-15, 125 age -1, 10 age 0
- SRC_6ff2cf7300da | Analysis.md, paragraph 2 | analysis convention

## 5f8d6e69-a665-4e70-a3cc-e39083992323

Yes, it matters: in the study, passengers who received only a private safety pamphlet did not respond to it, but after the team put up large signs across the transit station announcing that the companies were tracked with GPS devices, passengers who had the pamphlet became more likely to choose the safe bus. The lowest-performing companies also improved their safety, and what fell by 25% was their speeding alerts. The report concludes that the method of dissemination is important, because consumers need to trust the information and believe companies take safety ratings seriously.

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.25 (original p.26, printed p.23) | 25 percent drop in speeding alerts among lowest performing companies; They found that passengers do not respond to the safety information they receive; A few months later, the team erected large signs across the transit station to p; First, consumers who received the safety pamphlet were now more l…
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.26 (original p.27, printed p.24) | These results suggest that providing information to passengers can effectively e
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 5fe569fc-5b53-4f0f-a1e3-0f608a945aea

Excluding the 1,568 register records whose quartier is 'ausserhalb Stadtgebiet' leaves 79,574 of the 81,142 records. No. This does not substitute for a boundary overlay: it is only an attribute filter on how the register codes the quartier field, the supplied files contain no city-boundary polygon to test the points against, and the register catalogue's spatial scope is 'Stadt Zürich und angrenzende Gemeinden' (the city and neighbouring municipalities).

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.quartier='ausserhalb Stadtgebiet' | 1,568 records labelled ausserhalb Stadtgebiet; locator values: 79,574; 81,142
- SRC_a906ac21f742 | register-metadata.json, result.spatialRelationship | spatial scope: Stadt Zürich und angrenzende Gemeinden

## 5fece190-b44d-415c-9c65-c9e5fdfa723d

20,342 simulation rows meet the shortlist (Wall_Insulation_U-Value ≤ 0.35, HVAC_Efficiency ≥ 3.5, Weather_File = Historical, Building_Type = Terraced, Renewable_Energy_Usage = Yes); these are parameter configurations, not unique real buildings.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, filter Wall_Insulation_U-Value <= 0.35, HVAC_Efficiency >= 3.5, Weather_File == Historical, Building_Type == Terraced, Renewable_Energy_Usage == Yes | 20,342 rows meet the shortlist

## 605fad4c-9bcf-491d-90f4-204eea7804c1

The 10/11 figure is 64,385.72 to two decimals (stored as 64385.722222222226 and displayed as 64,386 by the '#,##0' number format). No, that does not make it invalid: the column is headed 'Average FBE claims per year', so it is an average and fractional values are expected, and it is an averaged claims figure, not a count of unique households in the first place.

### Evidence
- SRC_023c01f251ef | annual-free-basic-electricity-claims.xlsx, sheet Sheet1, cell B4 | 10/11 stored 64385.722222222226, format #,##0

## 629669a8-0e9e-4f32-a081-3751a4c9eae7

Our hour.csv actually contains 17,379 hourly records, against 17,389 in the catalogue, so the counts are 10 records apart (the catalogue figure is higher). The supplied Readme's own figure, 17,379 hourly records, matches the file.

### Evidence
- SRC_9653e8986c3b | hour.csv, data rows, instant 1 to 17379 | 17379 data rows
- SRC_2b60cf6d4341 | publisher_metadata.json, data.num_instances | num_instances = 17389
- SRC_486d9b9703eb | Readme.txt, section Files | hour.csv: Records: 17379 hours

## 62cce95b-4bf8-4c8d-bce4-4310a6faabd2

No. The combined reported power of MT_125, MT_162 and MT_200 on the rows labelled 2012-01-16 exceeds 1,600.00 kW at one label; the largest excess is 5.64 kW at label 2012-01-16 18:45:00, where the combined power is 1,605.64 kW.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, columns MT_125, MT_162, MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | combined MT_125+MT_162+MT_200 on 2012-01-16: peak 1,605.64 kW at 18:45; locator values: … on 2012-01-16 (first 18:45, last 18:45); largest excess 5.64 kW at label 2012-01-16 18:45:00 (combined 1,605.64 kW); … kW = sum over labels of max(0, combined - cap) / 4 = 5.64 / 4 = 1.41 kWh (no rebound)
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_125, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_125 2012-01-16: 96 rows, sum 3,416.54 kW-values, energy 854.14 kWh
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10 kWh
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_200 2012-01-16: 96 rows, sum 74,732.38 kW-values, energy 18,683.09 kWh
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 62f14f1c-a218-4ad5-8fd2-356fc21de4e6

The top-down (horizontally projected) area of building 0503100000004563's LoD 2.2 roof faces is 69.1 m², against 85.1 m² of sloped 3D roof surface. Using the top-down area would miss 16.1 m², i.e. 18.9% of the roof surface (put the other way, the sloped surface is 23.3% larger than the top-down area).

### Evidence
- SRC_535ab8cab643 | 3dbag_page_a.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid, RoofSurface faces 21-24, decoded with metadata.transform | 3D roof area 85.1 m²; locator values: 16.1 % of 69.1 = 23.3; … (horizontally projected) area of the same roof faces = 69.1 m² (unrounded 69.059); Using it would miss 16.1 m², i.e. 18.9% of the 85.1 m² sloped roof surface ((3D - projected) / 3D)
- SRC_535ab8cab643 | 3dbag_page_a.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid, RoofSurface faces 21-24, horizontal (x, y) projection of the decoded rings | top-down roof area 69.1 m² (unrounded 69.059)

## 63004a12-c16e-4a51-843a-b913e418c071

By share of population outside one hour under the most pragmatic scenario 7 (walking followed by motorcycle and then vehicle transport), the order is Wajir (75.79%), Garissa (64.65%), then Mandera (59.28%). Each figure is 100 minus the county's Table 3 share within one hour (24.21% for Wajir, 35.35% for Garissa, 40.72% for Mandera).

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 14, Table 3, Scenario 7 column, rows Garissa, Wajir, Mandera | Garissa 35.35 [30.32–37.52]; Wajir 24.21 [21.47–27.23]; Mandera 40.72 [35.72–45.67]; locator values: 59.28; 64.65; 75.79
- SRC_4a8d9f329087 | kenya.pdf, page 10, section 'Modelling travel time' | speeds varied ±20% to define upper and lower uncertainty bounds

## 634441d4-dbab-4d2a-8af7-fddc9ca9966d

Yes: cnt equals casual plus registered on all 731 rows of day.csv and all 17,379 rows of hour.csv, with 0 mismatches in either file.

### Evidence
- SRC_9653e8986c3b | hour.csv, columns casual, registered, cnt, all rows | 0 of 17379 rows where cnt != casual+registered
- SRC_7824dbf4af25 | day.csv, columns casual, registered, cnt, all rows | 0 of 731 rows where cnt != casual+registered
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field cnt | cnt: count of total rental bikes including both casual and registered

## 65723dc8-1570-43a3-9105-d0fe5fdb0400

No. 33.6% is the 'Yes' share in Table 5 ('Feeling of green spaces depleting in neighbourhood/community'), 643 of all 1,914 respondents, whereas 83.8% is the 'Yes' share in Table 3 ('Green spaces lost/losing its greenness'), 503 of the 600 respondents who answered 'Yes' to 'Availability of green spaces in community/neigbourhood'. They answer different survey questions over different denominators, so they are not two estimates of the same rate.

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 11, Table 5, block 'Feeling of green spaces depleting in neighbourhood/community' | Feeling of green spaces depleting in neighbourhood/community (n = 1914): Yes 643, No 1271
- SRC_f2859e17ab7b | accra.pdf, page 8, Table 3, block 'Green spaces lost/losing its greenness' | Green spaces lost/losing its greenness (n = 600): Yes 503, No 97
- SRC_f2859e17ab7b | accra.pdf, page 8, Table 3, block 'Availability of green spaces in community/neigbourhood' | Availability of green spaces in community/neigbourhood (n = 1914): Yes 600
- SRC_f2859e17ab7b | accra.pdf, page 6, section 'Results' | text describing 33.6%; text describing 83.8%

## 6590af32-fc29-4938-af66-f2357003950b

Filling the interior hole of 2NFE43TWFY9K would overstate its footprint by 37.49 m² (37.485 m² at three decimals): 362.885 m² with the hole filled minus 325.400 m² with the hole excluded (EPSG:2154).

### Evidence
- SRC_19befa46a111 | Buildings.geojson, feature id=2NFE43TWFY9K, geometry (MultiPolygon) | 2NFE43TWFY9K footprint in EPSG:2154 = 325.40 m²; locator values: 37.485; 362.885
- SRC_19befa46a111 | Buildings.geojson, feature id=2NFE43TWFY9K, geometry.coordinates[0][1] (interior ring) | hole area in EPSG:2154 = 37.49 m² (37.485 m² at three decimals)
- SRC_19befa46a111 | Buildings.geojson, feature id=2NFE43TWFY9K, geometry.coordinates, exterior rings only | outline with the hole filled = 362.885 m² in EPSG:2154

## 65aae79b-da56-4e5b-a238-6044443bc8ce

No, the inputs are not already comparable: DCC Height holds text bands whose midpoints would have to be imputed, and the open-ended top band "Over 25m" has no midpoint, while DLR Height is an undocumented integer class code with no documented meaning (DLR's numeric height field is Act_height, and the guide gives no code list for Height, Spread, Trunk or Age). The two inventories also differ in council, period (DCC Date Range 2024, DLR "Trees DLR 2019") and partial coverage, so a single combined mean would mix incompatible definitions.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Height (value counts) | text bands incl. open-ended top band; nulls
- SRC_3670aa7c7878 | DLR.json, Height vs Act_height by code | Height is integer code 0-5; Act_height numeric
- SRC_9478c20ac637 | DCC_metadata.json, result['Date Range'] | Date Range 2024
- SRC_2c9766a7c172 | DLR_metadata.json, result.title / notes | Trees DLR 2019
- SRC_36c9e32d5795 | Analysis.md, paragraph 3 | This is a conservative band-bound calculation, not midpoint imputation or an observed mean.

## 65c108a6-5076-4888-b8cb-e7a16890e87d

The destination row, arrival_time 27:49:00 at stop 11214, Flinders Street Station, on service day Saturday 7 November 2026, corresponds to 16:49:00 UTC on Saturday 7 November 2026. That is 03:49:00 local Australia/Melbourne time (AEDT, UTC+11:00) on Sunday 8 November 2026.

### Evidence
- SRC_d06cdc5bef2e | stop_times.txt, trip_id=02-BEG--74-T2-3084, stop_sequence=1, departure_time | first stop 11120 departs 26:38:00
- SRC_d06cdc5bef2e | stop_times.txt, trip_id=02-BEG--74-T2-3084, stop_sequence=27, arrival_time | stop 11214 arrives 27:49:00
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 2 | Hours beyond 24 extend the same service day.
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 3 | Use the agency time zone.

## 6644b254-578e-45bc-958b-82afa3a42abb

Using 60% of the 148.7 m² coordinate-derived roof surface gives 89.23 m² of panel, and at 200 Wp per m² that is a hypothetical peak capacity of 17.85 kWp (17,845.9 Wp). This is a peak-capacity screen under the stated assumptions, not a generation forecast.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_b9470154-bb15-4253-bdb2-85f01a22d195_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 2: stored area=74.4, roofpitch=50.0; 3D 74.36, plan 57.00 m2, tilt 39.95 deg; locator values: … from 3D coordinates (2 surfaces, LoD2, holes excluded) = 148.7158 m2, reported to 0.1 m2 = 148.7 m2; Sum of the rounded stored area fields = 148.8 m2 (for comparison only)
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0; 3D 74.36, plan 57.00 m2, tilt 39.95 deg
- SRC_37c01579003b | SourceGuide.md, paragraph 4 | A ring pos_list contains whitespace-separated x y z coordinates with srs_dimension=3.; Keep surface type and LoD explicit to avoid counting the same building through several ...; Keep original stored field values even if a requested calculation uses a different ...

## 6676a336-d798-47ae-bf5b-9df552cb4831

Swan Leisure (ID 448, current rating C3) is the only 2025 entry in certificates-2025.csv with an empty Previous Rating cell. No, that establishes neither a first certificate nor a new building: a blank cell only shows the value is missing, and the files carry no data dictionary and no construction or first-certification dates, and absence from certificates-2023.csv only means it was not listed there.

### Evidence
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Swan Leisure (line 24), column Previous Rating (empty) | Swan Leisure: Previous Rating blank

## 6705ba92-037d-46a7-9974-448a3958be9e

Across the complete point file of 24,049,593 records, 9,270,522 records have code 2 (38.55% of 24,049,593) and 5,169,935 records have code 9 (21.50% of 24,049,593). Code 2 is 38.55% of all point records.

### Evidence
- SRC_f0fbee606ae6 | survey.laz, point records, classification field (all records) | 24,049,593 records; codes [1, 2, 7, 9, 21]; locator values: 21.50; 38.55; 5,169,935; 9,270,522
- SRC_4d4d5999b8ba | Analysis.md, paragraph 4 ('Raw height differences retain...') | do not infer a semantic label for an unexplained classification code; count actual po

## 675135cc-0a6d-49b4-8774-c33cdc0cc064

0 of the 812,636 rows have a Simple_Building_Energy_Rating that disagrees with the first letter of Building_Energy_Rating, so all rows agree. No, agreement does not prove these are official certificates for real addresses: it only shows that two fields of the simulation table are internally consistent (the ReadMe lists Building_Energy_Rating as an Input), the CSV has no address or certificate field, and the SourceNote describes physics-based simulations, not a municipal address census.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, columns Simple_Building_Energy_Rating (A) and Building_Energy_Rating (J), all data rows | 0 rows where the simple rating differs from the first letter; locator values: 812,636
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells B2 and E2 | Simple_Building_Energy_Rating: Output; This indicates the overall energy effic
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells B11 and E11 | Building_Energy_Rating: Input; A categorical assessment of the building's ene
- SRC_63cc71defad6 | SourceNote.txt, sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus and constructio

## 67693a5a-f893-4859-a3ce-fe3fae33cb5a

No. The IFC's IfcProject.Phase is 'Eelprojekt' (preliminary design, the EP stage in the workbook's phase columns), and the file was exported on 2021-12-01, so it is a design-stage model, not an as-built record of the current layout. The source guide also states: "The workbook describes modelling requirements and examples; the IFC is a separate exported model. Neither is a current operational certificate."

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcProject #68 'Maleva tänav 18 korterelamu', attribute Phase | Phase = 'Eelprojekt'
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, header FILE_NAME, timestamp field | export timestamp 2021-12-01T15:35:54
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, row 7 (G7:K7) | phase columns ES, EP, PP, TP, TJ
- SRC_cac67f78bb13 | SourceGuide.txt, scope sentence | The workbook describes modelling requirements and examples; the IFC is a separate export

## 69b883f7-9a9a-41ce-a1d3-b7ba86f6619f

Validating the 200 crown-drawing polygons in EPSG:2056, only tree WD-13735 (objectid 69) fails, with a ring self-intersection. No. Do not quietly drop it: the reading guide says not to repair invalid geometries or silently drop them, so report the defect and either stop or state explicitly that this row is excluded from any area.

### Evidence
- SRC_abecc73b3d4f | crown-drawing-view.geojson, feature baumkataster_kronendurchmesser.69 (baumnummer=WD-13735, objectid=69) | invalid polygon: Ring Self-intersection[2680698.55499141 1247600.92006605]; locator values: 13735
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Do not repair invalid geometries or ...' | Do not repair invalid geometries or silently drop them

## 69df102e-4242-4f81-b38a-0916e9bd8076

Dropping every record that is withheld or class 7 or 18 removes 2,178,672 records and leaves 4,194,400 of the 6,373,072 in Survey.laz. Adding the separate counts (withheld 2,178,672; class 7 20,748; class 18 2,143,054) gives 4,342,474, which does not work: the withheld flag and the classification are separate fields, so the groups overlap (every record of those classes also carries the withheld flag), and 2,163,802 records would be counted twice; the removal must count the union once.

### Evidence
- SRC_43a81f2c544c | Survey.laz, point records, withheld flag and classification field | withheld 2,178,672; class 7 20,748; class 18 2,143,054; union 2,178,672…; locator values: 6,373,072; Adding them gives 4,342,474, which overstates the removal by 2,163,802 because those class records also carry the withheld flag and would be counted twice; the correct removal is the union, 2,178,672
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 'USGS minimum classification definitions' | Point flags and classifications are separate fields.
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 'Teaching grids' | Teaching grids: exclude records with the withheld flag or classification7 or18.
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, lidar/lasinfo/laswheld | Withheld (ignore) points are identified in these files using the standard LAS Withhel

## 6a0c9fc4-2aab-4589-914a-8797c2a32c4f

For the 22 buildings common to all 3 files, the simple average electricity intensity rose from 165.42 kWh/m²/yr in 2023 to 173.41 in 2025 (+4.83%), while the floor-area-weighted average fell from 193.30 to 191.04 kWh/m²/yr (-1.17%). No, they do not tell the same story: the simple mean gives each building one weight, whereas the weighted mean is dominated by the largest floor areas, so the claim depends on which average is used.

### Evidence
- SRC_cbb06cd08102 | certificates-2025.csv, columns Total m² and Electricity kWh/m²/yr (common cohort, 22 rows) | 2025: simple 173.41, weighted 191.04 kWh/m²/yr; locator values: … 7.99 kWh/m²/yr (+4.83%); weighted mean -2.26 kWh/m²/yr (-1.17%)
- SRC_132890ec7ad3 | certificates-2023.csv, columns Total m² and Electricity kWh/m²/yr (common cohort, 22 rows) | 2023: simple 165.42, weighted 193.30 kWh/m²/yr
- SRC_965feae5515b | Analysis.md, paragraph 1, sentence 2 | Building names are exact unique strings within each supplied certificate snapshot.
- SRC_965feae5515b | Analysis.md, paragraph 2, sentence 3 | A floor-area-weighted electricity mean is sum(area × electricity intensity)/sum(area); a…

## 6a3f0926-6fb3-4d59-98be-db5c8bad264e

The supplied Stamm geometry of BK_WD-10651 runs from Z = 426.9168 to Z = 431.4168, a vertical extent of max(Z) - min(Z) = 4.50 m. The whole-tree height attribute hoehe_baum_total is 20.00 m, so the Stamm part spans 15.50 m less (22.50% of the tree height): it is only one scaled part of the 3D model, so its extent is not the tree height.

### Evidence
- SRC_3f651df50a11 | tree-parts-view.geojson, feature bauminventar_3d.2 (baumnummer=BK_WD-10651, baumteil=Stamm) | Z 426.917 to 431.417; span 4.50 m; hoehe_baum_total 20.0; locator values: 15.50; 22.50
- SRC_2af3e1e5670c | inventory.geojson, properties.baumnummer=BK_WD-10651 | hoehe 20.0 m
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Height extents are max(Z) minus min(Z) ...' | Height extents are max(Z)-min(Z) within the named 3D part, not automatically whole-tree
- SRC_9695810b87c3 | inventory-metadata.json, result.sszBemerkungen, sentence 'Basierend auf dem Attribut "Hoehe", welches ...' | Standard parts are scaled to the total-height attribute Hoehe

## 6a453029-bb63-428b-99a3-d53c19ba7cd7

The average recorded building height (measured_height) is 13.59 m across the 2,972 Building records that have a value. 8 of the 2,980 records have no recorded height and were left out rather than counted as zero.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label Building, properties_json.measured_height | 2972 values, mean 13.59 m, 8 missing; locator values: 2,980
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Missing properties are not zero or negative observations.; Source identity, match metadata, reported heights, envelope coordinates and ...

## 6b837e1a-d1a3-40d4-a8db-b4bdbcec7547

No. The station-level wheelchair_boarding of 0 for Heyington Railway Station gives no information, and each child stop's own explicit value takes precedence. Platform 1 (stop 12263) has wheelchair_boarding = 2 (no wheelchair boarding); platform 2 (stop 12264) has wheelchair_boarding = 2 (no wheelchair boarding); and the replacement-bus stop 26194 has wheelchair_boarding = 1 (wheelchair boarding possible).

### Evidence
- SRC_9d999a4195e2 | stops.txt, stop_id=12263, location_type, parent_station, wheelchair_boarding | location_type=blank; wheelchair_boarding=2; locator values: 12263
- SRC_9d999a4195e2 | stops.txt, stop_id=12264, location_type, parent_station, wheelchair_boarding | location_type=blank; wheelchair_boarding=2; locator values: 12264
- SRC_9d999a4195e2 | stops.txt, stop_id=26194, location_type, parent_station, wheelchair_boarding | location_type=blank; wheelchair_boarding=1; locator values: 26194
- SRC_9d999a4195e2 | stops.txt, stop_id=vic:rail:HEY, wheelchair_boarding | parent station wheelchair_boarding=0
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 6 | A child boarding flag 0/blank inherits its parent where specified; parentless 0/blank
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 8 | Empty numeric fields are not zero.

## 6bacba06-7493-4abb-820a-e94f7a3b28a2

No. For CSV line 3, Interior_Lighting_Energy 319.98 + Interior_Equipment_Energy 2,335.50 − Photovoltaic_Power 1,233.25 = 1,422.23 kWh/year, which is 61.65 kWh/year below the reported Total_Electricity_Energy of 1,483.88 (1483.884). The gap cannot be assigned to a particular missing component: the ReadMe documents only lighting, equipment and photovoltaic generation as electricity-related outputs and defines no other electrical end use, so the supplied sources do not say what the difference is.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 3, columns Interior_Lighting_Energy, Interior_Equipment_Energy, Photovoltaic_Power, Total_Electricity_Energy | Interior_Lighting_Energy=319.98, Interior_Equipment_Energy…; locator values: 1,422.23; Calculated minus reported = -61.65; reported minus calculated = 61.65 (does not reproduce the total); Same check on all 812,636 data rows: |calculated − reported| ≤ 0.01 in 322,927 rows; largest absolute gap 61.67
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A25 and E25 | Interior_Lighting_Energy: Annual energy usage for interior lighting.
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A26 and E26 | Interior_Equipment_Energy: Annual energy consumed by equipment inside the buildi
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A28 and E28 | Photovoltaic_Power: Energy generated annually by photovoltaic systems installed
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A29 and E29 | Total_Electricity_Energy: The total electrical energy consumed by the building a

## 6bcde794-45f9-4050-8bb0-b3a950921e42

11.99% of all 6,061 West Midlands casualties in 2025 were under 16 (727 of 6,061), and 12.25% of the 5,936 casualties with a known age (727 of 5,936, excluding the 125 with age missing).

### Evidence
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, age_of_casualty, joined to collision police_force via collision_index | West Midlands (police_force 20): 727 aged 0-15, 125 age -1, 10 age 0; locator values: 11.99; 5,936; 6,061
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=20 (collision_index) | West Midlands (police_force 20): 4,738 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 22 (collision police_force) | police_force 20 = West Midlands
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1699 (casualty age_of_casualty) | age_of_casualty -1 = Data missing or out of range; locator values: 6,061
- SRC_6ff2cf7300da | Analysis.md, paragraph 2 | analysis convention

## 6bf68aff-e5be-4b75-8cb5-a0c24fbbcff0

Yes, you can still reach KLIA2 by 08:45. The delayed 07:30 N50 would reach Nilai Sentral at 08:18 instead of 08:15, so under the 8-minute transfer rule it would miss the 08:25 N57 and could only connect to the 08:45 N57, arriving KLIA2 at 09:05. Instead use the 07:30 N52 from Terminal One (T1_T1), arriving Nilai Sentral at 08:15, then the 08:25 N57 from Nilai Sentral (NS_NS), arriving KLIA2 at 08:45.

### Evidence
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705007_T4, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 07:30 TERMINAL ONE, arr 08:15 NILAI SENTRAL
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705003_T13, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 08:45 NILAI SENTRAL, arr 09:05 KLIA2
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705016_T2, stop_sequence 1 (T1_T1) to 46 (NS_57R) | N52 dep 07:30 TERMINAL ONE, arr 08:15 NILAI SENTRAL
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705003_T12, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 08:25 NILAI SENTRAL, arr 08:45 KLIA2

## 6c3d4728-148b-44cc-b895-0fb0468bddec

Under the hypothetical score αY1 + (1 − α)Y2, row 26 (Y1 = 6.07, Y2 = 10.9) and row 28 (Y1 = 6.01, Y2 = 10.94) tie at α = 0.40, where both scores equal 8.97. For α below 0.40, row 26 is preferred (it has the lower Y2), and for α above 0.40, row 28 is preferred (it has the lower Y1).

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, cells A28:J28 | row 28 values; locator values: 6.01; 10.9; Tie at alpha = 0.40 (unrounded 0.4), common score 8.97; For alpha below the tie (0 <= alpha < 0.4; both scores equal at the tie itself): row 26 has the lower score (at alpha=0: row 26 10.90 vs row 28 10.94; at alpha=1: 6.07 vs 6.01)
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, cells A26:J26 | row 26 values; locator values: 6.07; 10.9
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 6c65faf4-e945-43fd-a168-074c8d017147

No, these pages are not a complete building inventory for the queried area. 3dbag_page_a.json (bbox 85000,446700,85100,446800) reports numberMatched 60 but holds only 2 features and has a next-page link; 3dbag_page_b.json (bbox 85000,446800,85100,446900) reports numberMatched 58 but holds only 3 features and has a next-page link. Only 4 distinct buildings are present, and the SourceGuide states that the files are partial extracts.

### Evidence
- SRC_535ab8cab643 | 3dbag_page_a.json, links (rel=self, rel=next) | query bbox 85000,446700,85100,446800; next page link present
- SRC_a3f4365c0e45 | 3dbag_page_b.json, links (rel=self, rel=next) | query bbox 85000,446800,85100,446900; next page link present
- SRC_535ab8cab643 | 3dbag_page_a.json, numberMatched, numberReturned and features array | numberMatched 60, numberReturned 3, 2 features
- SRC_a3f4365c0e45 | 3dbag_page_b.json, numberMatched, numberReturned and features array | numberMatched 58, numberReturned 6, 3 features
- SRC_fba9b1d4b960 | SourceGuide.md, paragraph '3DBAG' | page counters are not a substitute for inspecting the feature array; files are partial extracts

## 6ccf53c8-5cb9-44c0-b94c-8e1462c1a0c9

Arizona Brewery's fill is mixed rather than one material: its building parts are yellow (frame) and brown (adobe) according to the key, so it should be described as a combined category. It stands on the south side of Allen Street, east of Fifth Street and west of Sixth Street.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, grey=IRON, brown=ADOBE, green=SPECIALS
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, label 'Arizona Brewery' at pixels x4284-4418, y5380-5731 | Arizona Brewery: building fill, storey number, roof mark
- SRC_6bc0da1d4d44 | Analysis.md, sentence 14 | preserve combined categories
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 6d57ac5d-6dba-43e9-a83a-57a659773b9f

In the DCC export, 30 records have Age "Ancient (Ruin)" and 120 records have Age "Over Mature (In natural decline)", kept as separate categories. No, they cannot be averaged into an age in years: the Age field holds descriptive life-stage categories (such as "Ancient (Ruin)" and "Over Mature (In natural decline)"), not numbers of years, and the export has no age-in-years field.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Age = "Ancient (Ruin)" | 30 records
- SRC_a9426f7d7b10 | DCC.json, Age = "Over Mature (In natural decline)" | 120 records

## 6dce37d5-973b-45be-be55-2d7c79508b27

Not necessarily: 11.4 TB x 12 months = 136.8 TB, which rounds to 137 TB, and 137 TB / 12 = 11.42 TB, which displays as 11.4 TB, so the 0.2 TB gap is just rounding of the displayed monthly average (PDF page 12). The graph is not a sound basis for claiming that monthly demand grew, because the report says the way the data volume is measured has varied over the period and the graph only gives a broad idea rather than supporting conclusions about variations over time (PDF page 12).

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 12 (printed p. 10), section 3.1 Internet Access, sentence 'In 2024, 11.4 TB of data were ...' | 11.4 TB average monthly, 137 TB total for the year; locator values: The 0.2 TB gap is rounding of the displayed monthly average, so the two figures are NOT necessarily a contradiction
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 12 (printed p. 10), section 3.1 Internet Access, sentence 'Please note that the way this is ...' | Please note that the way this is measured has varied along the period considered, a...

## 6e23617a-ea38-4504-aa24-f13f77b73ef9

No. The workbook's heated-area requirement is named '720_Köetav-pind' (AR_Ruum sheet, cell B14), while the model exports AR_Ruum.720_Köetav_pind; they differ by a hyphen versus an underscore, so exact property-name matching would fail to join them. Handle it by normalising separators and case and joining on the AR_Ruum property set plus the numeric code (720), then checking the boolean data type and reviewing the mapping.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, AR_Ruum.720_Köetav_pind on every IfcSpace | True 285, False 0
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, row 14 (B14, L14) | 720_Köetav-pind: Kas tegemist on köetava pinnaga?
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, cell B14 | requirement name 720_Köetav-pind
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 720_Köetav_pind | model property name AR_Ruum.720_Köetav_pind

## 6f153d11-7949-472b-8630-67ae37cf72d2

H and R are the inventory-type code, not a height category: in the dictionary, H means hors rue (an off-street tree, in parks and public places) and R means arbre de rue (a street tree). current.csv has 219,419 R (street) and 116,876 H (off-street) records. In current.csv, every R row has a street name and every H row a park name, which confirms the street versus off-street meaning. north.csv has 8,573 R (street) and 2,585 H (off-street) records.

### Evidence
- SRC_0de361fa3c73 | current.csv, column INV_TYPE, value counts over 336,295 data rows | R 219,419, H 116,876
- SRC_ed743ed98277 | north.csv, column Invent, value counts over 11,158 data rows | R 8,573, H 2,585
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, Dictionnaire des données, field Invent / INV_TYPE | Invent / INV_TYPE: Type d’arbre inventorié : H pour Hors rue R pour arbre de Rue
- SRC_0de361fa3c73 | current.csv, columns INV_TYPE, Rue, NOM_PARC | all 219,419 R rows have Rue; all 116,876 H rows have NOM_PARC

## 701a5247-54c4-49ad-9203-373c79467ea9

No. Table 2 (PDF page 15) marks the spatial resolution of both solar-radiation datasets as unchanged from PVGIS 5.2.1 to PVGIS 5.3: the satellite grid (CMSAF SARAH-2 to CMSAF SARAH-3) stays at 5 km, and the reanalysis grid (ECMWF ERA5) stays at 31 km, both with 1 h temporal resolution. What changed is the time frame (now 2005-2023) and the sea coverage (now 25 km coastal zone), so the newer release does not give a finer solar-radiation grid. The 9 km figure in Table 2 belongs to ERA5-Land & ERA5 for temperature and wind variables, not to solar radiation.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 15 (printed p. 13), Table 2, row Solar radiation (satellite) | CMSAF SARAH-2 5 km -> CMSAF SARAH-3 5 km (unchanged)
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 15 (printed p. 13), Table 2, row Solar radiation (reanalysis) | ECMWF ERA5 31 km -> ECMWF ERA5 31 km (unchanged)
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 15 (printed p. 13), Table 2, row T2m, wind speed, wind direction, RH, SLP | Land: ERA5-Land & ERA5 9 km

## 70257725-5800-42d0-a7bd-4333572bee3e

No: 'Under mortality rate' (under-five mortality, indicator 3.2.1) uses 2014 data; 'Electricity connectivity' (indicator 7.1.1) uses 2019 data (Table 2). The non-significant correlation was under-five mortality (p = 0.0834); the other indicators were all significant at p < 0.05.

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 11, Table 2, SDG 3 indicator 3.2.1 | Under mortality rate: data year 2014; locator values: 3.2
- SRC_4a8d9f329087 | kenya.pdf, page 11, Table 2, SDG 7 indicator 7.1.1 | Electricity connectivity: data year 2019; locator values: 7.1
- SRC_4a8d9f329087 | kenya.pdf, page 13, section 'Results' | all correlations significant except under-five mortality; locator values: 0.0834
- SRC_4a8d9f329087 | kenya.pdf, page 11, section 'County level metrics and correlation with SDGs indicators' | indicator data from different years

## 70af7ec3-d8d2-4410-93b9-03db53278e24

In this key, buildings coloured green are 'specials', a building category on a fire-insurance map, not vegetation or open space. So no: counting green-filled buildings would not measure green space, and the map has no park, tree or canopy information from which park or tree-cover totals could be derived.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, KEY (lower left), colour lines 'BLDGS COLORED ... ARE ...' | colour code: yellow=FRAME, red=BRICK, blue=STONE, grey=IRON, brown=ADOBE, green=SPECIALS
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, KEY, symbol boxes (no. of stories, roof marks) and KEY text lines | storey number and roof symbols
- SRC_6bc0da1d4d44 | Analysis.md, sentence 4 | symbol is not a vegetation measurement
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 70c29c7b-c86a-4f17-994a-4c9296016a36

The DCC export has 15,962 rows and 15,824 distinct ID values; 22 ID values occur more than once, so an ID-only deduplication would discard 138 rows.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, ID (all records) | 15962 rows, 15824 distinct IDs, 22 repeated
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | Preserve literal IDs, JSON nulls and source categories.; They are complete selected historic inventory resources, not an asserted current census of all living trees.

## 70c7007e-b1f6-4bc1-8f1b-d194678c3797

For X1 = 0.74, X7 = 0 and X8 = 0, the smallest Y1 is 6.01, at X6 = 4 (row 28). The smallest Y2 is 10.9, at X6 = 2 (row 26).

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 26, 27, 28, 29, columns A:J | X1 = 0.74, X7 = 0, X8 = 0: 4 rows; locator values: 6.01; 10.9
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 26, 28, columns A:J | Y1 min 6.01, max 6.07 in subset; locator values: 10.9
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 26, 27, columns A:J | Y2 min 10.9, max 11.19 in subset
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 714cbc1b-8f9f-40ac-bf99-5ec7b136a61f

OSM relation 76186 is tagged access=yes (alongside natural=wood and hoitoluokitus_viheralue=C1). No, that does not establish legal protection: an access tag only records OSM access permission, and the record carries no protection-designation tag (such as protect_class or boundary=protected_area), so protected status cannot be concluded from this record.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=osm:relation/76186, properties_json (osm_* and other_tags) | tags natural=wood, access=yes, hoitoluokitus_viheralue=C1, type=multipolygon
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Missing properties are not zero or negative observations.
- SRC_37c01579003b | SourceGuide.md, paragraph 1 | It is not a new municipal survey.

## 720e41c9-ca3e-467d-995b-0e0fb77546a6

In 2023, residential gas use in Ile-de-France was 10,676.2 kWh per delivery point (10.68 MWh), from 24,748,592.78 MWh of consumption divided by 2,318,107 delivery points. This is consumption per GRDF gas delivery point (connection), not per resident; the table holds no population figures.

### Evidence
- SRC_d760112284e3 | records.csv, dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2023, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2023 Résidentiel: 24,748,592.780 MWh, 2,318,107 points; locator values: 10.68; 10,676.2
- SRC_f96336b9f842 | DatasetMetadata.json, fields nombre_points_de_livraison, consommation_annuelle_en_mwh; metas.default.description | Consommation annuelle de gaz par région et code NAF (depuis 2018)
- SRC_dc100a94ccc0 | SourceGuide.txt, line 2 | The annual regional/NAF tables and monthly climate-correction tables have different unit

## 7278acdc-d691-4adc-88fc-7019be3bd9a4

No. north.csv supplies no usable coordinates: its X/Y fields are blank in all 11,158 records and it has no latitude/longitude fields, and the catalogue states that geographic positioning (XY or lat/long) is not available for this borough file. None of the listed sources contains bus-stop locations either, so a nearest-stop assignment cannot be computed from these files.

### Evidence
- SRC_ed743ed98277 | north.csv, columns X/Y | complete X/Y pairs 0; locator values: 11,158
- SRC_1da2ffe130b7 | catalogue.json, result.methodologie, field `Coord_X` | Coord_X: (coordonnée spatiale) Coordonnée X NAD 83 MTM8.
- SRC_1da2ffe130b7 | catalogue.json, result.methodologie, field `Longitude` | Longitude: (coordonnée spatiale) Longitude WGS84.
- SRC_1da2ffe130b7 | catalogue.json, result.methodologie, field `Latitude` | Latitude: (coordonnée spatiale) Latitude WGS84.
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, fields Coord_X and Coord_Y, Projection | Projection : Québec Modified Transverse Mercator (NAD83) – Québec MTM Zone 8.
- SRC_1da2ffe130b7 | catalogue.json, result.resources[4].description | est à noter que le positionnement géographique (XY ou lat/long) n'est pas disponible.

## 7320ef84-d64d-4174-aff6-c85f158d5ea0

Applying the Domestic_Hot_Water_Usage of 0.5 liter/m²/day from the first data record (CSV line 2) to a hypothetical 160.5 m² building gives 80.25 litres per day and, over 365 days, 29,291.25 litres per year.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 2, column Domestic_Hot_Water_Usage | Domestic_Hot_Water_Usage = 0.5
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A13 and D13 | unit liter/m²/day

## 73266d38-1194-4260-9a05-5cd77e0cde03

current.csv has 140 blank DHP values out of 336,295 records, and 383 present values are at or below zero (all equal to 0). Kept separate, that is 140 missing measurements versus 383 recorded zero or negative diameters, not one bucket of 523.

### Evidence
- SRC_0de361fa3c73 | current.csv, column DHP, all 336,295 data rows | DHP: 140 blank, 383 zero, 0 negative; locator values: 336,295

## 7357a6a2-b1cc-407e-a4ab-381869d4bd2e

Yes, a trim-aware check finds missing Site_name text: an SQL-style null check finds 0 nulls, but 10,143 Site_name values are blank after trimming spaces (space-only strings).

### Evidence
- SRC_3670aa7c7878 | DLR.json, Site_name: IS NULL vs trimmed empty | null 0; blank after trim 10143
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | A null-only check differs from a trim-aware missing-text check.

## 73c301d2-20f9-4828-9f3a-56aafd6f5a8f

No. INV_TYPE is blank in all 7,683 outremont.csv records, so counting it gives no street (R) versus off-street (H) split for this file, even though the dictionary defines it as the inventory type (H = hors rue, R = arbre de rue). The street addresses are not a substitute: 1,552 of the 7,682 filled Rue values name a park ('PARC ...'), so a street name does not prove a street tree.

### Evidence
- SRC_18ad7d6486a3 | outremont.csv, column INV_TYPE, all 7,683 data rows | INV_TYPE blank in every row; locator values: 7,683; outremont.csv: the Rue column is filled in 7,682 rows, but 1,552 of those name a park (value starts with 'PARC'), so a street name is not proof of a street tree; any split from Rue would be an unoffic …
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, Dictionnaire des données, field Invent / INV_TYPE | Invent / INV_TYPE: Type d’arbre inventorié : H pour Hors rue R pour arbre de Rue
- SRC_18ad7d6486a3 | outremont.csv, column Rue, values starting with PARC | 1,552 of 7,682 filled Rue values name a park

## 748e2730-e33b-400b-8134-546047cdf1b8

Under the most pragmatic scenario 7 (walking followed by motorcycle and then vehicle transport), 75.79% of Wajir's population is outside the one-hour zone (100 minus the 24.21% within one hour in Table 3), with an uncertainty range of 72.77–78.53% derived from the table's bounds of 21.47–27.23%. The range is the paper's sensitivity bound from varying every travel speed by ±20%, not a 95% confidence interval.

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 14, Table 3, Scenario 7 column, rows Wajir | Wajir 24.21 [21.47–27.23]; locator values: 72.77; 75.79; 78.53
- SRC_4a8d9f329087 | kenya.pdf, page 10, section 'Modelling travel time' | speeds varied ±20% to define upper and lower uncertainty bounds

## 74b88ae4-e699-4ec5-8365-c2f57953b96b

Yes. In this current.csv snapshot every INV_TYPE/EMP_NO combination occurs exactly once: 336,295 records give 336,295 distinct INV_TYPE/EMP_NO values, with 0 duplicated keys. That is an observed property of this file, not a guarantee for future versions.

### Evidence
- SRC_0de361fa3c73 | current.csv, columns INV_TYPE, EMP_NO, all 336,295 data rows | 336,295 rows, 336,295 distinct INV_TYPE/EMP_NO

## 7502cb43-2364-4b9b-93e7-a0709d9acf8a

The published 2025 cumulative net entry is 114,201 trees, which is 114.2% of the 100,000 benchmark, 14,201 trees above it.

### Evidence
- SRC_6eef62cb8980 | records.csv, annee=2025, solde_net_cumule | 2025 cumulative net = 114201; locator values: 114.2; 14,201
- SRC_6eef62cb8980 | records.csv, annee=2025, plantes_annuel and abattus_annuel and solde_net_annuel and solde_net_cumule | 2025: planted 44635, removed -109, net 44526, cumulative 114201
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of net since 2020
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.modified | catalogue modified 2026-05-12T11:45:02+00:00
- SRC_1a80f3e7097f | SourceGuide.txt, paragraph 1 (flows, stock, negative removals, June 2025 update) | annual counts are flows; cumulative net is a stock; CSV stores removals negative; 2025 data updated June 2025

## 75a152e3-5bb3-4cb1-af98-e702161c6cfb

MT_162 used 7,531.02 kWh on the rows labelled 2012-06-18 and 6,812.83 kWh on the rows labelled 2013-06-18 (sum of kW values / 4), a change of -718.19 kWh, or -9.54% relative to the 2012-06-18 value.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2013-06-18 00:00:00 to 2013-06-18 23:45:00 (lines 86305-86400) | MT_162 2013-06-18: 96 rows, sum 27,251.33 kW-values, energy 6,812.83 kWh; locator values: … to 2013-06-18: 6,812.83 - 7,531.02 = -718.19 kWh = -9.54% relative to the 2012-06-18 value
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-06-18 00:00:00 to 2012-06-18 23:45:00 (lines 51265-51360) | MT_162 2012-06-18: 96 rows, sum 30,124.07 kW-values, energy 7,531.02 kWh
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 76114296-9a50-4c3f-b5b6-508671a9a4d3

The straight-line (2D) distance between the stored centres of OSM relation 14189463 (bicycle parking) and Lautatarhankatu 10 in EPSG:3879 is 539.3 m. No, it should not be quoted as a walking distance: it is a geometric distance between two centre points, the projection contains no walking route, and a real walking route along streets and paths would normally be longer.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=osm:relation/14189463, properties_json center_x, center_y | centre E 25498657.802, N 6674578.071; locator values: 539.3
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=osm:relation/14189463, properties_json (osm_* and other_tags) | tags amenity=bicycle_parking, bicycle_parking=stands, capacity=20, covered=no, fee=no
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json center_x, center_y | Lautatarhankatu 10 centre E 25498468.916, N 6675083.217

## 76163b71-e58f-4f82-9914-9d10989d2637

Matching FBE 17/18 to utility period 2017/2018, the average FBE claims figure of 103,378 divided by 768,064 customer accounts is 13.46%. That is not a proven coverage rate among eligible households, because the numerator is an average of claims per year rather than a count of distinct eligible households, the denominator is all municipal customer accounts of every type rather than eligible indigent households (the catalogue limits eligibility to indigent households consuming less than 150 kWh per month), and the files contain no count of eligible households.

### Evidence
- SRC_023c01f251ef | annual-free-basic-electricity-claims.xlsx, sheet Sheet1, cell B11 | FBE 17/18 = 103,378; locator values: 13.46; 768,064
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cell K41 | 2017/2018 customers = 768,064
- SRC_e7bcea2ef31f | CatalogueRecord.json, resources[4].description (Annual Free Basic Electricity Claims (2008/2009 - 2017/2018)) | catalogue resource 'Annual Free Basic Electricity Claims (2008/2009 - 2017/2018)'
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Number of customers' | definition of 'Number of customers'

## 76b2cf40-48e9-43a5-96e8-b289e6e33f61

No: Collection.json records city_complete = false and random_sample = false (continuation_available = true), and its selection method is "Consecutive native API cursor prefix:20pages of5objects; acquisition deliberately stopped before completing the city". It supports only a label such as "the first 100 RNB buildings returned for Lille (INSEE 59350), acquired 2026-11-04", not "all buildings in Lille" and not a representative sample of the city.

### Evidence
- SRC_4d411f4ccabb | Collection.json, selection_method | Consecutive native API cursor prefix:20pages of5objects; acquisition deliberately stoppe; locator values: 59350
- SRC_4d411f4ccabb | Collection.json, city_complete, random_sample, continuation_available | city_complete=False, random_sample=False

## 76e8dde8-8a64-45b2-aa67-27a887be01d0

Both the Readme and the publisher metadata say hum values are divided by 100, so the stored hum of 0.81 in the first hourly row (1 January 2011 hour 0) corresponds to 0.81 x 100 = 81% relative humidity.

### Evidence
- SRC_9653e8986c3b | hour.csv, instant=1 (first row), hum | hum = 0.81
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field hum | hum: Normalized humidity. The values are divided to 100 (max)
- SRC_2b60cf6d4341 | publisher_metadata.json, data.variables[name=hum].description | hum: Normalized humidity. The values are divided to 100 (max)
- SRC_2b60cf6d4341 | publisher_metadata.json, data.variables[name=hum].units | units = null

## 770b31bf-26e9-4f8b-8b77-bf5b3b5044a0

17 supplied buildings have more than one address link, so there would be 17 building visits. At €120.00 per building plus €40.00 for each of their 41 address links, the budget is 17 x €120.00 + 41 x €40.00 = €2,040.00 + €1,640.00 = €3,680.00.

### Evidence
- SRC_c49f7085fa41 | Records.json, all objects, addresses[] | 17 buildings with address links > 1, 41 address links; locator values: Budget = 17 buildings x €120.00 + 41 address links x €40.00 = €2,040.00 + €1,640.00 = €3,680.00 (hypothetical rates from the question)

## 77a19e2e-ec71-477e-bee0-8e2794b762e4

No: 25 December 2012 is a Tuesday (weekday code 2), but it is flagged as a holiday, so its supplied flags are holiday = 1, weekday code = 2 and workingday = 0; it is not a working day in this dataset. The Readme defines workingday as: 'if day is neither weekend nor holiday is 1, otherwise is 0'.

### Evidence
- SRC_7824dbf4af25 | day.csv, dteday=2012-12-25, columns holiday, weekday, workingday | holiday=1, weekday=2, workingday=0
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field workingday | workingday: if day is neither weekend nor holiday is 1, otherwise is 0.
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field holiday | holiday: weather day is holiday or not (extracted from http://dchr.dc.gov/page/holiday-schedule)

## 78088205-9547-4e76-acae-a70afc6e0b5a

No, its inclusion does not establish council ownership or current public access: record 607's own location text reads "Back Garden of neighbouring hse", the export has no ownership or access field, and the DLR metadata describes the dataset as only a partial representation for information purposes, not a current census.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Tree_code = 607 (_id 1) | FID 0; Tree_code 607; Tree_locn "Back Garden of neighbouring hse"; Common_nam "Cypress spp"; Site_name "Kilcross Estate,Sandyford"; Location "Dundrum-Sandyford"; Act_height 15; Height 4; Act_spread 9; Spread 4; Trunk 4; Age 0
- SRC_3670aa7c7878 | DLR.json, record keys (all records) | fields: _id, FID, Tree_code, Tree_locn, Common_nam, Site_name, Location, Act_height, Height, Act_spread, Spread, Trunk, Age; no ownership or access field
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | They are complete selected historic inventory resources, not an asserted current census of all living trees.
- SRC_2c9766a7c172 | DLR_metadata.json, result.notes | A dataset containing trees in the DLR area in 2019. This dataset is only a partial representation of the actual tree count within DLR and contains fields such as Location, Species, Height, Spread, Trunk and Age. Please note this data is for information purposes only and may not be an exact represen…

## 78c765f9-ce5a-4215-9be0-178278627d02

No, only 16 of the 24 possible (X7, X8) pairs occur (4 X7 values x 6 X8 values). X7 = 0 occurs only with X8 = 0; X7 = 0.1, 0.25 and 0.4 each occur only with X8 = 1, 2, 3, 4 and 5. X8 (Glazing Area Distribution) code 0 occurs only when X7 = 0 (48 rows).

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 2 to 769, columns G:H | 16 distinct (X7,X8) pairs; locator values: Co-occurrence: X7=0: X8 in {0 (48 rows)}; X7=0.1: X8 in {1 (48 rows), 2 (48 rows), 3 (48 rows), 4 (48 rows), 5 (48 rows)}
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 79b9a1c9-14ff-460c-bfb8-e3b4666b3f32

Use January 2022 for the household interviews and 13 August 2020 (Landsat 8) for the latest NDVI image. 2023 is only the article's publication year (published June 23, 2023), not an observation date.

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 4, section 'Study population, sampling and data collection' | household data collected January 2022
- SRC_f2859e17ab7b | accra.pdf, page 5, section 'Generation of Normalized Difference Vegetation Index (NDVI) maps' | NDVI images 2000/02/12, 2015/01/01, 2020/08/13
- SRC_f2859e17ab7b | accra.pdf, page 1, citation box | Published June 23, 2023

## 79c5834d-c34e-49e9-a797-2cf411182019

No, the horizontal body footprints of 3-1 and 3-3 do not touch; their shortest planar separation is 0.12 m. No, that geometric distance does not establish a usable walking route: it is a straight-line gap between room footprints (typically wall thickness), and the space geometry contains no doors, openings or space boundaries that show a connection between the rooms.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSpace #18843 Name='3-3' (GlobalId 0DZrYnGRYctwGbrsm$W9WM), Body representation (IfcFacetedBrep), world coordinates | footprint 5.83 m², Z 14.30-17.30 m; locator values: … (intersection area 0.00 m²); shortest planar separation = 0.12 m (unrounded 0.1200 m)
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #18864 AR_Ruum of IfcSpace #18843 '3-3', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-3: area label '5,8', flat '3'
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSpace #10599 Name='3-1' (GlobalId 2ca_7fVdg1tnEoP7lRg$Lz), Body representation (IfcFacetedBrep), world coordinates | footprint 25.25 m², Z 14.30-17.30 m

## 7b96f9b6-3662-4fad-8181-8023c7ba8517

18 of the 1,122 Poor DCC records have no Height band (Height is null). No, the tall-height screen should not treat them as measured zero-height trees: Analysis.md says a record with unknown height does not satisfy a known height-band criterion and is not a measured zero, so they are simply excluded from that criterion.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Condition = "Poor (Low Vitality/Extensive Defects)" AND Height is null | 18 records; locator values: 1,122
- SRC_a9426f7d7b10 | DCC.json, Height is null | 1029 of 15962 records have no Height value
- SRC_36c9e32d5795 | Analysis.md, paragraph 2 | A record with unknown height does not satisfy a known height-band criterion; it is not a measured zero.

## 7c4fff15-32d3-44a6-aa13-6659f186e5b4

No. 6.92 is the adjusted odds ratio (95% CI 3.13–15.26) for Female versus Male household heads in Table 6 (green space use); it compares odds, not probabilities. The crude odds ratio was 5.91 (95% CI 2.83–12.35) and the adjusted odds ratio was 6.92 (95% CI 3.13–15.26); the adjusted model controls for population density of district, income level of district, and neighbourhood greenness, among the 600 household heads in that analysis.

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 12, Table 6, row Gender: Female | Female: crude OR 5.91, adjusted OR 6.92; locator values: 2.83; 12.35; 15.26
- SRC_f2859e17ab7b | accra.pdf, page 9, section 'Results' | text reports the odds ratio; locator values: 3.13; 15.26
- SRC_f2859e17ab7b | accra.pdf, page 1, section 'Abstract' | odds ratios from logistic regression

## 7d20894b-e4bc-45eb-8b95-4b6bb4d262f4

Among the 2 rows with Y2 ≤ 11, the smallest Y1 is 6.01, at worksheet row 28 (Y1 = 6.01, Y2 = 10.94).

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 26, 28, columns A:J | Y2 <= 11: 2 rows; Y1 min 6.01, max 6.07 in subset
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 7d5799b2-65da-41ce-87fc-b23eebe85767

Capping the combined reported power of MT_125, MT_162 and MT_200 at 1,250.00 kW on the rows labelled 2012-01-16 removes 2,888.41 kWh, with no rebound. The cap binds at 61 of 96 quarter-hour labels (08:30 to 23:30); the excess power sums to 11,553.65 kW, divided by 4 for kWh, and the largest excess is 355.64 kW at label 2012-01-16 18:45:00.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, columns MT_125, MT_162, MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | combined MT_125+MT_162+MT_200 on 2012-0…; locator values: … on 2012-01-16 (first 08:30, last 23:30); largest excess 355.64 kW at label 2012-01-16 18:45:00 (combined 1,605.64 kW); Energy removed by capping at 1,250.00 kW = sum over labels of max(0, combined - cap) / 4 = 11,553.65 / 4 = 2,888.41 kWh (no rebound)
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_125, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_125 2012-01-16: 96 rows, sum 3,416.54 kW-values, energy 854.14 kWh
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10 kWh
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_200 2012-01-16: 96 rows, sum 74,732.38 kW-values, energy 18,683.09 kWh
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 7dd4a2f7-5084-4ff9-afb1-2e9d9c00ca98

No. history.csv has 375,064 distinct RAD_TYPE/RAD_EMP_NO pairs and current.csv has 336,295 rows, a difference of 38,769, but that net figure mixes 47,611 history pairs absent from current.csv with 8,842 current rows that have no history. The files also cover different boroughs: the catalogue lists LaSalle, Saint-Laurent for the history file, which current.csv does not contain; current.csv includes Lachine, which the history list omits. EMP_NO numbers a tree location (emplacement) and neither file records removals, so a missing pair can reflect scope, renumbering or replanting; subtracting the counts is not a valid estimate of trees removed.

### Evidence
- SRC_0de361fa3c73 | current.csv, columns INV_TYPE and EMP_NO | 336,295 rows; locator values: 38,769; Pair-level comparison: 327,453 pairs are in both files; 47,611 history pairs are absent from current.csv and 8,842 current rows have no history pair, so the difference of counts nets two different gro …
- SRC_6df6aac073d6 | history.csv, columns RAD_TYPE and RAD_EMP_NO | 375,064 distinct pairs in 811,555 rows
- SRC_1da2ffe130b7 | catalogue.json, result.resources[1].description | history covers 14 boroughs, incl. LaSalle, Saint-Laurent
- SRC_0de361fa3c73 | current.csv, column ARROND_NOM, distinct values | 13 boroughs, incl. Lachine
- SRC_1da2ffe130b7 | catalogue.json, result.methodologie, field `EMP_NO` | EMP_NO: (numérique) Numérotation correspondant à l'identification unique de l’emplacemen

## 7ebfcde9-f954-44b1-bcc0-6890102a40c3

With its recorded crown diameter of 7 m (radius 3.5 m), the circular crown disc of tree 00008100_0014f10e has an area of π × 3.5² = 38.48 m².

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0014f10e, kronedurch and gml:pos | 00008100_0014f10e: kronedurch 7.0 m, point; locator values: 3.5; 38.48
- SRC_05a9394d05c7 | anlagenbaeume.gml, gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres)
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Question-defined circles and survey rules are explicit hypothetical calculations, not actual canopy polygons, measured shade or municipal policy.

## 7ed885b2-f4f4-43b6-a461-9d6b6dfa71d7

The lowest recorded daily demand (cnt) was on 29 October 2012 (Monday), with 22 rentals in total (2 casual, 20 registered). hour.csv has 1 hourly row for that date (hour label 0). No, the 23 missing hourly rows are not proof that the service was closed: the files contain no service-status or closure column, the other 23 hour labels of that date simply have no row, and no row in hour.csv has cnt 0 (the minimum is 1), so an absent row cannot distinguish closure, zero rentals or an unrecorded hour.

### Evidence
- SRC_7824dbf4af25 | day.csv, dteday=2012-10-29, columns casual, registered, cnt | cnt 22, casual 2, registered 20
- SRC_9653e8986c3b | hour.csv, dteday=2012-10-29, instant 15884, hr and cnt columns | 1 hourly row, hr 0, cnt 22; hr 1-23 have no row
- SRC_7824dbf4af25 | day.csv, header row | columns: instant, dteday, season, yr, mnth, holiday, weekday, workingday, weathersit, temp, atemp, hum, windspeed, casual, registered, cnt (no service-status or closure column)
- SRC_9653e8986c3b | hour.csv, header row | columns: instant, dteday, season, yr, mnth, hr, holiday, weekday, workingday, weathersit, temp, atemp, hum, windspeed, casual, registered, cnt (no service-status or closure column)
- SRC_9653e8986c3b | hour.csv, cnt column, all 17,379 rows | minimum cnt 1, 0 rows with cnt 0

## 7fe12ae7-c3af-47b2-ba34-1cb522e66608

No, they did not move in the same direction from 2014/2015 to 2015/2016: energy sold fell while energy purchased rose. Energy sold fell by 1.99% from 10,186,830,978.35 kWh in 2014/2015 to 9,984,286,923.12 kWh in 2015/2016 (a change of -1.99% with 2014/2015 as the base); the spreadsheet stores this growth as the fraction -0.01988293078146309 in cell E39. Energy purchased rose by 1.32% from 11,036,257,466.64 kWh in 2014/2015 to 11,182,249,956.78 kWh in 2015/2016 (a change of 1.32% with 2014/2015 as the base); the spreadsheet stores this growth as the fraction 0.013228441849447216 in cell G39. The reported loss share rose from 7.70% in 2014/2015 to 10.71% in 2015/2016, a change of 3.01 percentage points.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells D38, D39 and E39 | energy sold 2014/2015 10,186,830,978.35, 2015/2016 9,984,286,923.12; locator values: 0.01988293078146309; 1.99
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells F38, F39 and G39 | energy purchased 2014/2015 11,036,257,466.64, 2015/2016 11,182,249,956.78; locator values: 0.013228441849447216; 1.32
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells H38 and H39 | percent loss 2014/2015 7.70%, 2015/2016 10.71%; locator values: 3.01

## 8037ac50-eaff-491a-836e-afcfa37e7507

19 buildings go in the no-address queue (empty addresses list), and 17 buildings go in the missing-ban_id queue (they have at least one address, but at least one address link has no ban_id); the two queues do not overlap.

### Evidence
- SRC_c49f7085fa41 | Records.json, all objects, addresses = [] | 19 buildings with an empty addresses list
- SRC_c49f7085fa41 | Records.json, all objects, addresses[].ban_id = null | 17 addressed buildings missing a ban_id
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 3 | "addresses contains known links, with id, optional ban_id, source, street fields, postal code and commune INSEE code."

## 812a8e8e-ff16-44fe-a8a8-072933dac94e

Neither: for building 0503100000004561 the ridge-height field (b3_h_nok) is null and the ridge-line count (b3_n_nok) is 0, meaning no ridge line was detected, which is missing information, not a zero roof height. The building still has 2 LoD 2.2 roof faces totalling 99.0 m² and published roof heights b3_h_dak_70p = 9.51 m (70th percentile) and b3_h_dak_max = 9.79 m NAP (maximum), with ground level b3_h_maaiveld = -0.23 m NAP, so keep the roof and use those heights instead of recording 0.

### Evidence
- SRC_a3f4365c0e45 | 3dbag_page_b.json, features[0] (Building NL.IMBAG.Pand.0503100000004561), child BuildingPart LoD 2.2 Solid, RoofSurface faces | 2 roof faces, 99.0 m² roof area; locator values: b3_h_nok is null with b3_n_nok = 0 ridge lines: no ridge was detected, which is missing information, not a zero height; Recommended: neither record 0 nor drop the roof; keep the LoD 2.2 roof and use the roof height fields (b3_h_dak_70p = 9.51 m, b3_h_dak_max = 9.79 m NAP)
- SRC_a3f4365c0e45 | 3dbag_page_b.json, features[0] (Building NL.IMBAG.Pand.0503100000004561), attributes b3_h_nok, b3_n_nok, b3_dak_type, b3_h_dak_50p, b3_h_dak_70p, b3_h_dak_max, b3_h_dak_min, b3_h_maaiveld, b3_opp_dak_plat, b3_opp_dak_schuin | b3_h_nok = null, b3_n_nok = 0, b3_dak_type = slanted, b3_h_dak_50p = 9.474, b3_h_dak_70p = 9.511, b3_h_dak_max = 9.794, b3_h_dak_min = 8.048, b3_h_maaiveld = -0.231, b3_opp_dak_plat = 74.8, b3_opp_dak_schuin = 13.44

## 81ab7dfe-339e-41de-b284-13003750fb76

No, not like for like. Using every listed row, the heating-plus-electricity proxy went from 37,573,009.07 kWh/yr (22 rows, 2023) to 46,053,632.59 kWh/yr (42 rows, 2025), +22.57%; using only the 22 buildings present in all 3 files it went from 37,573,009.07 to 35,653,481.57 kWh/yr, -5.11%. The difference arises because the 2025 file lists 20 buildings absent from the 2023 file, adding 10,400,151.03 kWh/yr, so the all-rows comparison mixes in newly listed buildings, while the common cohort is the like-for-like comparison.

### Evidence
- SRC_cbb06cd08102 | certificates-2025.csv, Total m² x heating/electricity columns (common cohort, 22 rows) | 2025 common cohort: heating-plus-electricity proxy 35,653,481.57 kWh/yr; locator values: … -> 35,653,481.57 kWh/yr, change -1,919,527.51 kWh/yr (-5.11%); Why they differ: the all-rows totals compare 22 rows in 2023 with 42 rows in 2025; the 20 2025 rows not in the 2023 file add 10,400,151.03 kWh/yr
- SRC_cbb06cd08102 | certificates-2025.csv, Total m² x heating/electricity columns (all listed rows, 42 rows) | 2025 all listed rows: heating-plus-electricity proxy 46,053,632.59 kWh/yr; locator values: … -> 46,053,632.59 kWh/yr, change 8,480,623.52 kWh/yr (+22.57%)
- SRC_132890ec7ad3 | certificates-2023.csv, Total m² x heating/electricity columns (all listed rows, 22 rows) | 2023 all listed rows: heating-plus-electricity proxy 37,573,009.07 kWh/yr
- SRC_132890ec7ad3 | certificates-2023.csv, Total m² x heating/electricity columns (common cohort, 22 rows) | 2023 common cohort: heating-plus-electricity proxy 37,573,009.07 kWh/yr
- SRC_965feae5515b | Analysis.md, paragraph 1, sentence 2 | Building names are exact unique strings within each supplied certificate snapshot.
- SRC_965feae5515b | Analysis.md, paragraph 2, sentence 1 | For an annualised energy proxy, multiply the listed floor area in m² by the listed…
- SRC_965feae5515b | Analysis.md, paragraph 2, sentence 4 | Percentage change uses the earlier stated period as denominator.

## 823836bf-9f47-41d5-8f07-5331ee0e3a6c

The records at the maximum Act_height (89; Tree_code 194608 and 205204) have blank Location and Site_name; the only location text is Tree_locn "21" (Tree_code 194608) and "between 5/7" (Tree_code 205204). No, they cannot be placed reliably on a map from this export alone: it has no coordinates and the remaining Tree_locn text is only a short fragment with no street or site name.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Act_height = 89 (max) | Tree_code 194608, 205204
- SRC_446335db0716 | SourceGuide.md, paragraph 4 | The selected exports contain tabular records;no coordinates have been invented.
- SRC_3670aa7c7878 | DLR.json, Tree_code = 194608 (_id 12601) | Tree_locn "21"; Site_name " "; Location " "; Act_height 89; locator values: 194608
- SRC_3670aa7c7878 | DLR.json, Tree_code = 205204 (_id 13416) | Tree_locn "between 5/7"; Site_name " "; Location " "; Act_height 89; locator values: 205204
- SRC_3670aa7c7878 | DLR.json, record keys (all records) | fields: _id, FID, Tree_code, Tree_locn, Common_nam, Site_name, Location, Act_height, Height, Act_spread, Spread, Trunk, Age; no coordinate field

## 828abd00-8f62-4644-9e4c-eae906cee74c

The 96 rows labelled 2012-01-16 represent 9,392.10 kWh for MT_162. The power column sums to 37,568.40 kW values; because each value is kW over 15 minutes, the publisher's convention divides by 4 to get kWh.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: 96 rows, sum 37,568.40 kW-values, energy 9,392.10 kWh
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 82d74f9a-8a44-44ee-8e9f-c20bd3adec1d

No. The open, uncoloured ground only shows that no building was mapped there on this July 1886 fire-insurance map, and the analysis notes say a mapped symbol or use is not current condition, ownership or legal access. Pioneer Livery is indexed to sheet 2 of that historical survey, so a present-day route would need current mapping and access rights, not this sheet.

### Evidence
- SRC_6bc0da1d4d44 | Analysis.md, sentences 1, 4, 6 | historical map; not current condition or access; locator values: 1886
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, label 'Pioneer Livery' at pixels x1772-2015, y5985-6104 | Pioneer Livery location
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, INDEX, entry 'Pioneer Livery' | Pioneer Livery: sheet 2
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 839480ab-e2cb-40e9-bd84-6cd484eebee9

145 respondents selected 'Not suitable for children to play' (Table 3, 'Reasons for not using green spaces'). Yes, all 145 would fit in a 150-person pilot, with 5 places to spare. They represent 26.70% of the 543 respondents who answered 'No' to 'Use of green spaces in community/neighbourhood'.

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 9, Table 3, block 'Reasons for not using green spaces' | Reasons for not using green spaces (n = 543): Not suitable for children to play 145; locator values: 26.70
- SRC_f2859e17ab7b | accra.pdf, page 8, Table 3, block 'Use of green spaces in community/neighbourhood' | Use of green spaces in community/neighbourhood (n = 600): No 543

## 83d428f2-313f-4787-83e2-9b6d1a57e477

No, the arithmetic is not consistent: the paper prints 79 (29%) against a total of 307, but 79 / 307 = 25.73%. 29% of 307 would be about 89, and the paper does not explain the difference, so the printed percentage should not be quoted without the counts.

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 1, section 'Abstract' | total 307; locator values: 25.73
- SRC_4a8d9f329087 | kenya.pdf, page 12, section 'Results' | printed 79 (29%)

## 842e0d30-d1b2-46f9-ac00-73268ad39981

After removing only the leading 'BK_' from the inventory IDs, 70,908 keys occur in both the inventory BK_ group (77,229 keys) and the register baumnummer values (81,142 keys).

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.baumnummer | 81,142 distinct register baumnummer values; locator values: 70,908
- SRC_2af3e1e5670c | inventory.geojson, properties.baumnummer starting 'BK_' (prefix removed) | 77,229 distinct BK_ keys
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Count records, not inferred physical trees. ...' | Count records, not inferred physical trees

## 8457add5-d359-438e-b95f-4ddbec5bcfcb

For 2009/2010, the published loss percentage is 5.00% (cell H33 stores 0.05), while 100 x (purchased - sold) / purchased = 100 x (11,495,870,884 - 10,924,656,709) / 11,495,870,884 gives 4.97%. They differ by 0.03 percentage points, so the published source figure of 5.00% is retained as the reported loss.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells F33, D33 and H33 | 2009/2010: purchased, sold, published loss 5.00%; locator values: 0.05; 10,924,656,709; 11,495,870,884
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Percent loss (%)' | definition of 'Percent loss (%)'

## 84a433c1-06b2-4a0e-ad6b-ef618e766cfd

The two coordinate-derived roof planes each tilt about 40.0° above horizontal (39.95° and 39.95°, from the 3D plane normals). No, the stored roofpitch value (50.0) should not be copied as the tilt: it does not equal the computed angle above horizontal, and it instead matches 90° minus that angle, so it appears to be measured from vertical.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0; 3D 74.36, plan 57.00 m2, tilt 39.95 deg
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_b9470154-bb15-4253-bdb2-85f01a22d195_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 2: stored area=74.4, roofpitch=50.0; 3D 74.36, plan 57.00 m2, tilt 39.95 deg
- SRC_37c01579003b | SourceGuide.md, paragraph 4 | A ring pos_list contains whitespace-separated x y z coordinates with srs_dimension=3.; Keep surface type and LoD explicit to avoid counting the same building through several ...; Keep original stored field values even if a requested calculation uses a different ...

## 851c36d1-e79e-4a51-953c-18d52af14a5e

No. For High-income (Income level of district, Table 8, green space development at home, reference Low-income), the crude odds ratio is 0.27 (95% CI 0.18–0.41), clearly below 1, while the adjusted odds ratio is 0.97 (95% CI 0.63–1.50), whose interval includes 1, so the association is no longer statistically clear after adjustment. The adjusted model controls for availability of green spaces in neighbourhood, income level of district, and neighbourhood greenness.

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 14, Table 8, row Income level of district: High-income | High-income: crude OR 0.27, adjusted OR 0.97; locator values: 1.50

## 85253c5b-7f85-43e1-ad73-49c3dbb06691

Flat label 1 in AR_Ruum.722_Eluruumi_number selects 4 spaces: 1-2 (ESIK), 1-3 (TUALETTRUUM), 1-1 (ELUTUBA+KÖÖK) and 105 (KORIDOR). 105 carries flat label 1 but its name lacks the '1-' prefix, so a room-name-prefix filter would miss it.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, AR_Ruum.722_Eluruumi_number on every IfcSpace | 285 IfcSpace; 80 distinct flat labels, 40 '-'
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, AR_Ruum.722_Eluruumi_number = '1' | 4 spaces: 1-2, 1-3, 1-1, 105
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #58422 AR_Ruum of IfcSpace #58401 '1-2', property 120_Pindala, 722 | 1-2: label '5,1', flat '1', Residential and Recreation
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #58575 AR_Ruum of IfcSpace #58554 '1-3', property 120_Pindala, 722 | 1-3: label '5,8', flat '1', Residential and Recreation
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #76930 AR_Ruum of IfcSpace #76909 '1-1', property 120_Pindala, 722 | 1-1: label '25,2', flat '1', Residential and Recreation
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #79118 AR_Ruum of IfcSpace #79097 '105', property 120_Pindala, 722 | 105: label '78,4', flat '1', Communication & Access

## 8532ae9f-788c-4392-8df5-bfaaaf09d393

Using CG81TDJ17AXG's projected EPSG:2154 footprint of 4,002.49 m² (4,002.485 m² at three decimals), 60% usable gives 2,401.49 m², so the capacity is 2,401.49 m² x 0.2 kWp/m² = 480.30 kWp and the annual generation is 480.30 kWp x 900 kWh/kWp = 432,268.38 kWh per year. This is only the question's illustrative rule on the 2D footprint; the package contains no roof data.

### Evidence
- SRC_19befa46a111 | Buildings.geojson, feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m² (4,002.485 m² at three decimals); locator values: 480.30; 2,401.49; 432,268.38
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 4, sentence 4 | "No height, measured roof surface, occupancy or metered energy consumption is added."

## 8720ea1f-8abd-498a-b47b-a82daad8ab58

Under a hypothetical 10% electricity cut, Civic Offices offers the largest annualised reduction in certificates-2025.csv: 40,862 m² x 201.44 kWh/m²/yr = 8,231,241.28 kWh/yr, so 10% is 823,124.13 kWh/yr. No, it is not the highest-intensity building: Markievicz Leisure Centre has the highest electricity intensity at 484.43 kWh/m²/yr, but its 1,421 m² floor area gives a 10% reduction of only 68,837.50 kWh/yr.

### Evidence
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Markievicz Leisure Centre (line 19), Electricity kWh/m²/yr | Markievicz Leisure Centre: electricity 484.43 kWh/m²/yr (highest); locator values: 1,421; 68,837.50; 823,124.13; Top 3 by annualised electricity proxy: Civic Offices 8,231,241.28 kWh/yr
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Civic Offices (line 2), Total m² and Electricity kWh/m²/yr | Civic Offices: 40,862 m² x 201.44; locator values: 823,124.13; 8,231,241.28
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Tara Street Fire Station (line 3), Total m² and Electricity kWh/m²/yr | Tara Street Fire Station: 5,571 m² x 290.15
- SRC_cbb06cd08102 | certificates-2025.csv, Building=O'Brien Institute (line 6), Total m² and Electricity kWh/m²/yr | O'Brien Institute: 3,666 m² x 263.7
- SRC_965feae5515b | Analysis.md, paragraph 1, sentence 2 | Building names are exact unique strings within each supplied certificate snapshot.
- SRC_965feae5515b | Analysis.md, paragraph 2, sentence 1 | For an annualised energy proxy, multiply the listed floor area in m² by the listed…

## 884b9cbd-a0aa-4273-800b-620f2895cbd8

For the first data record (CSV line 2), Heating_Energy 9,548.84 + Water_Systems_Energy 3,460.44 = 13,009.28 kWh/year, which is 0.01 kWh/year below the reported Total_Heating_Energy of 13,009.29.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 2, columns Heating_Energy, Water_Systems_Energy, Total_Heating_Energy | Heating_Energy=9548.84, Water_Systems_Energy=3460.44, Total_Heating_En…; locator values: Calculated minus reported = -0.01; reported minus calculated = 0.01 (reproduces the total within 0.01); … check on all 812,636 data rows: |calculated − reported| ≤ 0.01 in 812,636 rows; largest absolute gap 0.01
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A24 and E24 | Water_Systems_Energy: Energy consumption related to water systems, including hea
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A27 and E27 | Total_Heating_Energy: The total annual energy usage for heating incudle heating

## 8868f281-b628-4dd9-86cb-9d4c90c3d449

No: metadata.json gives boundaryYearRepresented = 2020; the 2023 build date (Dec 12, 2023) is when the geoBoundaries release was built, not the year the boundaries represent, and DERIVATION.json describes them as 2020 boundaries. They are ADM2 units, which the metadata labels 'District municipality', and the supplied subset contains City of Cape Town and eThekwini.

### Evidence
- SRC_8d80d2687aeb | metadata.json, boundaryYearRepresented, buildDate, sourceDataUpdateDate | year represented 2020; build Dec 12, 2023
- SRC_8d80d2687aeb | metadata.json, boundaryType, boundaryCanonical | ADM2 = District municipality
- SRC_07b71d116ce1 | DERIVATION.json, boundary_source | geoBoundaries gbOpen ZAF ADM2, 2020 boundaries, native source OCHA ROSEA / South...

## 8902580b-6dfc-4166-a9a0-51590c7e7d57

No. The paper models only physical travel time to the nearest urban centre and states that good physical access does not guarantee affordability or economic and social access to urban services. It also notes that people may bypass the nearest centre when services there are unavailable or inferior, and it does not distinguish urban centres by size or by the services they offer.

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 18, section 'Limitations' | physical access only; not affordability; centre size/services not distinguished
- SRC_4a8d9f329087 | kenya.pdf, page 17, section 'Limitations' | nearest centre may be bypassed

## 891eeaf0-e4e6-47ce-9ae4-947adaac1d09

6,321,269 of the 6,373,072 point records in this tile (Survey.laz) are marked as first returns (return number 1), which is 99.19% of all records. This is a statistic about laser return records, not a count of objects on the ground, because many returns can come from one object and one object can produce several first returns.

### Evidence
- SRC_43a81f2c544c | Survey.laz, point records, return number and number of returns fields | first returns 6,321,269; last returns 6,321,209; first returns are 99.19% of 6,373,072 records
- SRC_43a81f2c544c | Survey.laz, public header block, number of point records and points by return | 6,373,072 records; 6,321,269 with return number 1

## 89bdc4d2-0e98-4a9e-bc64-aa16d7519be7

DCC has 518 distinct non-null Species labels, and 152 rows have no Species label (null). DLR has 181 distinct non-null Common_nam labels (one of them is a blank, space-only label, so 180 are nonblank). No, DCC's larger label count is not enough to rank the two areas' biodiversity: the exports use different naming schemes, many labels are genus-level, mixed, unknown or non-tree entries rather than species, the DLR metadata describes its dataset as only a partial representation, and a label count ignores abundance.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Species (distinct non-null values) | 518 distinct labels; 152 null
- SRC_a9426f7d7b10 | DCC.json, Species labels ending in sp or sp. (genus only), or naming Unknown or a non-tree entry | 40 labels, e.g. Prunus sp.; Ulmus sp.; Populus sp.; Unknown Broadleaf; Suitable Planting Location; Betula sp.
- SRC_3670aa7c7878 | DLR.json, Common_nam (distinct non-null values) | 181 distinct non-null strings
- SRC_3670aa7c7878 | DLR.json, Common_nam labels naming a genus group (spp), Mixed, Unknown, Stump, Vacant or Suitable location | 35 labels, e.g. Lime spp; Cherry spp; Maple spp; Oak spp; Birch spp; Ash spp
- SRC_2c9766a7c172 | DLR_metadata.json, result.notes | A dataset containing trees in the DLR area in 2019. This dataset is only a partial representation of the actual tree count within DLR and contains fields such as Location, Species, Height, Spread, Trunk and Age. Please note this data is for information purposes only and may not be an exact represen…

## 8ae7968d-cec5-477f-87c0-df83c84cfe2b

No, the rounded sort does not select the same 36th record: full-precision sorting puts CSV line 459140 (Energy_Use_Intensity 13.672237716462025) at position 36, while the rounded sort picks CSV line 351531 (13.674370350901556). Both values round to 13.67, so rounding creates a tie and the line-number tie-break picks the lower line 351531, whereas full precision ranks line 459140 first because 13.672237716462025 is smaller than 13.674370350901556.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, filter Wall_Insulation_U-Value <= 0.35, HVAC_Efficiency >= 3.5, Weather_File == Historical, Building_Type == Terraced, Renewable_Energy_Usage == Yes | 20,342 rows meet the shortlist; locator values: … sort selects CSV line 459140 (Energy_Use_Intensity 13.672237716462025); rounded-then-line sort selects CSV line 351531 (13.674370350901556, rounded 13.67); Both round to 13.67, so rounding creates a tie; the line-number tie-break then picks the lower line 351531, while full precision ranks line 459140 first because 13.672237716462025 < 13.674370350901556
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 351531, column Energy_Use_Intensity | Energy_Use_Intensity = 13.674370350901556 (rounds to 13.67); locator values: 351531
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 459140, column Energy_Use_Intensity | Energy_Use_Intensity = 13.672237716462025 (rounds to 13.67); locator values: 459140

## 8b1ec48a-4683-4133-a2f2-8bf94bae743f

No. The default horizon calculation uses the SRMT-3 DEM elevation data at 90 m x 90 m resolution and only accounts for shadows from nearby hills or mountains (section 4.3 Horizon shading profiles, PDF page 18). To include the buildings next door, you must insert the corresponding horizon data manually for each case you want to evaluate; adding buildings to the default horizon profiles is still a development project (PDF page 5).

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 18 (printed p. 16), section 4.3 Horizon shading profiles, sentence 'Currently, PVGIS uses the Digital Elevation Model ...' | ...Digital Elevation Model (DEM) database “SRMT-3 DEM” with a spatial resolution of 90...; locator values: 4.3
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 18 (printed p. 16), section 4.3 Horizon shading profiles, sentence 'Based in this data it calculates the ...' | ...take into consideration surrounding buildings, he/she needs to insert manually the...; locator values: 4.3
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 18 (printed p. 16), section 4.3 Horizon shading profiles, sentence 'This approach considers the impact of both ...' | ...pact of both terrain and built structures on shading profiles, with a focus on opti...; locator values: 4.3
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 5 (printed p. 3), section Abstract, sentence 'Development projects in progress include a) the ...' | ...IS in the future; b) the incorporation of buildings and other objects in the defaul...

## 8be76725-66fe-4a0e-9121-96860e4a156d

No, putting 45,000 distinct crashes in the combined summary would be misleading. The 15,000 are digitised police reports of injury and fatal crashes from 14 Nairobi police stations (2012-23), while the 30,000 are distinct crashes identified from crowdsourced tweets (X/Twitter, Nairobi, 2012-23), so the same crash can appear in both sources and the report describes no de-duplication between them. 45,000 is also the report's count of crash-report tweets, not of distinct crashes, so give the two counts separately with their own labels instead.

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.8 (original p.9, printed p.6) to excerpt p.9 (original p.10, printed p.7) | 870,000 tweets; 45,000 crash reports; 30,000 unique crashes
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.8 (original p.9, printed p.6) | 15,000 paper police reports from 14 stations
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## 8bf7bd6f-9118-4127-ba3c-be4948a914bd

September 2012 had the most recorded rentals in 2012, with a total of 218,573 (sum of daily cnt).

### Evidence
- SRC_7824dbf4af25 | day.csv, cnt summed over dteday 2012-09-01 to 2012-09-30 | 2012-09 total cnt 218,573

## 8d0b8fd5-3660-413c-92f7-bf422c3d7907

For Thames Valley, use 792.04: the severity-adjusted serious total of 734.04 (sum of the non-fatal casualties' serious-adjustment probabilities) plus 58 recorded fatal casualties. No, the zero serious-adjustment values on the fatal rows do not mean there were no fatalities: the severity adjustment guidance says fatal casualties are excluded because they are not given an adjustment probability.

### Evidence
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, police_force=43 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Thames Valley: recorded serious 677, adjusted 734.04, fatal 58, IBRS 1548/3705; locator values: 792.04
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, rows 1712-1714 (casualty casualty_severity) | casualty_severity 1 = Fatal, 2 = Serious
- SRC_c7df263a4ff2 | dft-road-casualty-statistics-severity-adjustment-figure-guidance.txt, paragraph 3 | severity guidance: definition; severity guidance: fatal
- SRC_c7df263a4ff2 | dft-road-casualty-statistics-severity-adjustment-figure-guidance.txt, paragraph 10 | severity guidance: uncertainty; severity guidance: reliable
- SRC_6ff2cf7300da | Analysis.md, paragraph 4 | analysis convention

## 8d75f85c-6583-401a-b04f-20548606683f

No. Between 2022 and 2023 in Ile-de-France, with 2022 as the baseline, total residential gas consumption fell by 5.54% (from 26,200,821.77 to 24,748,592.78 MWh), while consumption per delivery point fell by 3.98% (from 11,119.3 to 10,676.2 kWh). The two rates differ because the number of delivery points also changed: it fell by 1.62% (from 2,356,345 to 2,318,107).

### Evidence
- SRC_d760112284e3 | records.csv, dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2023, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2023 Résidentiel: 24,748,592.780 MWh, 2,318,107 points; locator values: 10,676.2; … baseline): total consumption -5.54%; delivery points -1.62%; consumption per delivery point -3.98% (11,119.3 -> 10,676.2 kWh)
- SRC_d760112284e3 | records.csv, dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2022, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2022 Résidentiel: 26,200,821.770 MWh, 2,356,345 points; locator values: 11,119.3
- SRC_f96336b9f842 | DatasetMetadata.json, fields nombre_points_de_livraison, consommation_annuelle_en_mwh; metas.default.description | Consommation annuelle de gaz par région et code NAF (depuis 2018)
- SRC_dc100a94ccc0 | SourceGuide.txt, line 2 | The annual regional/NAF tables and monthly climate-correction tables have different unit

## 8d950ba0-a72d-42cf-8802-b14d47ff390e

There are 419,634 class-2 (bare earth ground) records in Survey.laz, with elevations from 5.94 US survey feet (1.81 m) to 31.59 US survey feet (9.63 m), given as NAVD88 height (ftUS) elevations above the North American Vertical Datum 1988 in US survey feet.

### Evidence
- SRC_43a81f2c544c | Survey.laz, point records, classification = 2, Z field | class 2: 419,634 records (0 withheld); Z 5.94 to 31.59 ftUS; locator values: 9.63
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, lidar/lasinfo/lasclass (clascode 2) | class 2 = Bare earth ground

## 8da04745-8126-44dc-9f65-b1ffbe501415

52 Metropolitan Police collisions are recorded on Sunday 30 March 2025. No, you cannot convert every recorded time to UTC simply by subtracting one hour: the time field is a local HH:MM clock time with no time-zone or offset information, and the analysis conventions say a time-zone policy must be established before any UTC conversion rather than inventing offsets or transition rules.

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 72 (collision date) | date format (DD/MM/YYYY)
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, date=30/03/2025, police_force filter | 52 collisions
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 80 (collision time) | time format (HH:MM), no zone
- SRC_6ff2cf7300da | Analysis.md, paragraph 3 | analysis convention

## 8dfeceb1-c59c-4825-bebd-c71d072dad8c

The survey.laz header declares 24,049,593 point records (LAS 1.2, point format 1). No, the header itself gives no embedded coordinate reference system (its only variable-length record is the LASzip compression record), and Analysis.md says EPSG:27700 is assigned from the supplied download provenance rather than read from the header.

### Evidence
- SRC_f0fbee606ae6 | survey.laz, LAS header: number of point records; VLR list | 24,049,593 point records declared; locator values: 1.2
- SRC_4d4d5999b8ba | Analysis.md, paragraph 1 ('This packet uses the...') | the LAZ header does not embed a CRS; for this exercise its supplied EPSG:27700 downlo

## 90267fa9-7b1f-4c84-b5d3-37986bb3fd53

Yes. Tree 00008100_0022a4bf has no German genus label (gattung_deutsch is null), but its native record still identifies the Latin genus (gattung) as Prunus (art_bot Prunus domestica).

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, gattung_deutsch and gattung null | 8 German nulls, 0 Latin
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, gattung_deutsch and gattung null | 10 German nulls, 0 Latin
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0022a4bf, gattung_deutsch absent, gattung and art_bot | 00008100_0022a4bf: gattung_deutsch null, gattung=Prunus
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Do not silently fill nulls or reinterpret zero measurements as a removal event.
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:element name=gattung_deutsch, xsd:documentation | gattung_deutsch = Gattung (Deutsch), nillable

## 917d20c9-3708-4254-b7d0-399679c22ee0

Keeping every record that is a first or a last return, each counted once, leaves 6,369,670 of the 6,373,072 records in Survey.laz. Simply adding the 6,321,269 first returns and 6,321,209 last returns gives 12,642,478, which is wrong because the 6,272,808 single-return records (return 1 of 1) are both first and last and would be counted twice: 6,321,269 + 6,321,209 - 6,272,808 = 6,369,670.

### Evidence
- SRC_43a81f2c544c | Survey.laz, point records, return number and number of returns fields | first returns 6,321,269; last returns 6,321,209; both (return 1 of 1) 6,272,808; first or last 6,369,670; locator values: 6,373,072; 12,642,478
- SRC_43a81f2c544c | Survey.laz, public header block, number of point records and points by return | 6,373,072 records; 6,321,269 with return number 1

## 91aa028e-88bf-42ff-ac8c-37b7b44f2b43

history.csv has 811,555 measurement rows and 375,064 distinct RAD_TYPE/RAD_EMP_NO pairs. No, the first number is not a tree count: the file is a history of DHP measurements, with about 2.16 measurements per pair (up to 30) and 4,877 rows that exactly duplicate another row, and the dictionary describes EMP_NO as the number of the tree's location (emplacement), so even the pair count is a count of recorded locations rather than individual trees.

### Evidence
- SRC_6df6aac073d6 | history.csv, columns RAD_TYPE, RAD_EMP_NO, all 811,555 data rows | 811,555 rows, 375,064 distinct RAD_TYPE/RAD_EMP_NO; locator values: history.csv: on average 2.16 measurements per RAD_TYPE/RAD_EMP_NO pair (maximum 30); 4,877 rows are exact duplicates of another full row
- SRC_1da2ffe130b7 | catalogue.json, result.resources[1].description | Inventaire de l'évolution de la croissance (Diamètre -Hauteur-Poitrine) des arbres pu
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, Dictionnaire des données, field EMP_NO | EMP_NO: Numérotation correspondant à l’emplacement de l’arbre dans la base de données. E

## 91da2fe8-0d17-47f2-b7de-e9abf8e419a7

Use July 1886: that is the edition date lettered in the sheet-1 title and the sheet-2 date stamp (consistent with the year lettering), and the supplied analysis and source guide give the same month and year. The copyright line records copyright registration, not the month the map edition is dated, so it should not replace the edition date in the briefing.

### Evidence
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, oval stamp upper right | JULY 1886
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, title block date line under the scale line | edition date; locator values: 1886
- SRC_6bc0da1d4d44 | Analysis.md, sentence 1 | map edition month and year; locator values: 1886
- SRC_8a48d73d425b | SourceGuide.md, sentence 1 | map edition month and year; locator values: 1886
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 9215659b-3154-43a2-9be4-9ad6c0f675b0

The tile (Survey.laz) contains 6,373,072 point records. That is not a number of buildings: each record is one laser return, so a single building, tree or water surface produces many records and one pulse can produce several, and the total includes 2,178,672 withheld records. The metadata class list has no building class. The reading guide states that the data are not a current building or tree inventory.

### Evidence
- SRC_43a81f2c544c | Survey.laz, public header block, number of point records | 6,373,072 point records
- SRC_43a81f2c544c | Survey.laz, point records, classification field and withheld flag | records per ASPRS class code
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 1 | This is not a current building or tree inventory.
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 'USGS minimum classification definitions' | These are classification codes, not object identifiers.
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, lidar/lasinfo/lasclass (clascode, clasitem) | class list: 1, 2, 7, 9, 17, 18, 20

## 92a82540-a8ca-427f-980b-517453b015f4

Applying the inclusive box (391000 ≤ easting ≤ 392000, 5819500 ≤ northing ≤ 5820500), 838 park and 394 street records remain (1232 in total), and 1 record is removed (gisid 00008100_00150580).

### Evidence
- SRC_3b4b65dd8e3d | strassenbaeume.gml, wfs:member gml:id=strassenbaeume.00008100_00150580, gml:pos | 00008100_00150580: E 391270.01759996, N 5820500.38479967
- SRC_05a9394d05c7 | anlagenbaeume.gml, gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres); locator values: 1232
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, gml:pos | 838 of 838 points inside the box
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, gml:pos | 394 of 395 points inside the box
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 2 | A strict point-in-rectangle calculation must apply its stated coordinate bounds, rather than treating a query response count as a geometric proof.

## 9310d50e-6908-47a0-91ec-bb2cd3223b6f

Yes, a DLR record not labelled Stump can have Act_height=0. 359 DLR records have Act_height 0 in total, and 264 of them are not Stump (for example "Suitable location" 50 and "Vacant tree pit" 39).

### Evidence
- SRC_3670aa7c7878 | DLR.json, Act_height = 0 | 359 records; 264 not Common_nam Stump

## 932968c4-46a9-496e-bce8-7f3bf19ccabe

Based on what is recorded, OSM relation 14189463 meets the capacity need, with a recorded capacity of 20 for 12 people, meets the free-of-charge requirement (fee=no), but fails the covered requirement (covered=no). The capacity is the mapped number of spaces, not live availability. Fee=no records that no fee is charged, not that spaces will be available.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=osm:relation/14189463, properties_json (osm_* and other_tags) | tags amenity=bicycle_parking, bicycle_parking=stands, capacity=20, covered=no, fee=no
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Missing properties are not zero or negative observations.; OSM fee=no describes no fee, not live availability.
- SRC_37c01579003b | SourceGuide.md, paragraph 1 | It is not a new municipal survey.

## 93b6b84e-860b-4431-9f28-7d22767d6cde

2.98% of the whole sample (57 of 1,914 respondents) answered 'Yes' to 'Use of green spaces in community/neighbourhood'. The 9.5% in Table 3 uses a smaller denominator: 57 of the 600 respondents who answered 'Yes' to 'Availability of green spaces in community/neigbourhood'.

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 8, Table 3, block 'Use of green spaces in community/neighbourhood' | Use of green spaces in community/neighbourhood (n = 600): Yes 57, No 543; locator values: … (Table 3, n = 1914); relative to all 1914: Yes 57 / 1914 = 2.98%
- SRC_f2859e17ab7b | accra.pdf, page 8, Table 3, block 'Availability of green spaces in community/neigbourhood' | Availability of green spaces in community/neigbourhood (n = 1914): Yes 600
- SRC_f2859e17ab7b | accra.pdf, page 6, section 'Results' | text describing 9.5%

## 9485d254-000a-4ec5-8325-e8f7e217cadc

MT_162 has 8 zero rows on the rows labelled 2012-03-25 (01:00, 01:15, 01:30, 01:45, 02:00, 02:15, 02:30, 02:45). No, they are not all confined to 01:00 up to but not including 02:00: 4 fall in that window and 4 more are at 02:00, 02:15, 02:30 and 02:45.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-03-25 00:00:00 to 2012-03-25 23:45:00 (lines 43105-43200) | MT_162 2012-03-25: 8 zero rows of 96, mean 164.34 kW, mean excl. zeros 179.28 kW
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 4, sentence 3 | Every year in March time change day (which has only 23 hours) the values between 1:00 am
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## 94e61108-ddd9-4456-9755-0c573da75e97

Ignoring letter case (after trimming spaces), FAIRVIEW PARK has 865 DCC records in total, split between "Fairview Park" (451) and "FAIRVIEW PARK" (414).

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Street, case-insensitive trimmed match = FAIRVIEW PARK | 865 records ("Fairview Park" 451; "FAIRVIEW PARK" 414)
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | Ignore English letter case when a question asks for street normalisation; do not merge abbreviations, punctuation or other spelling variants.

## 94fee40c-16b7-419f-afdc-e8f1713ce410

No. On 2.korrus, 59 of 60 spaces have valid decimal-comma AR_Ruum.120_Pindala labels, giving a valid-entry subtotal of 840.40 m². A complete total is prevented by 23-2 (MAGAMISTUBA) with '18-5', which is not a valid decimal-comma value and cannot be used without repairing source data.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcBuildingStorey #109228 '2.korrus' aggregated IfcSpace, AR_Ruum.120_Pindala | 60 spaces, 59 valid labels, sum 840.40 m²
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #166579 AR_Ruum of IfcSpace #166558 '23-2', property 120_Pindala | 23-2 label '18-5'

## 953f38f1-f263-4aec-a6e7-38cc9885f292

Choose bushy park and fairview park: their hypothetical costs total 440 + 110 = 550 credits, within the 550-credit cap, and they cover 33 + 17 = 50 Poor-and-tall records, the maximum of any feasible pair. The costs are organiser assumptions, not real council prices. The next-best feasible pair is griffith avenue + herbert park: 530 credits, covering 45 Poor-and-tall records.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Condition = "Poor (Low Vitality/Extensive Defects)" AND Height in 15 to 20m, 20 to 25m, Over 25m AND Species != "Suitable Planting Location" | 173 records meet the Poor-and-tall screen
- SRC_5f982faa8874 | InspectionCosts.csv, columns street, hypothetical_cost_credits (all rows) | bushy park 440; griffith avenue 280; herbert park 250; fairview park 110; ringsend park 170; st annes park 80
- SRC_a9426f7d7b10 | DCC.json, Poor-and-tall records, Street normalised in (BUSHY PARK, FAIRVIEW PARK) | 33 + 17 = 50 records
- SRC_36c9e32d5795 | Analysis.md, paragraph 5 | The six costs are organiser assumptions, not real council prices, distances or travel times.; St Annes Park and Saint Annes Park are not automatically aliases.
- SRC_36c9e32d5795 | Analysis.md, paragraph 2 | This is an organiser-defined inspection screen, not a diagnosis.

## 95a0bbc8-35d7-48f3-91d7-66bf3044bd78

No: the 2024 England and Wales gas floor-area table has no separate value for '201 - 250 m²'; the cells show [no data]. Note 1 of the workbook explains: Properties with a floor area over 200 square metres were split into '201 to 250' and 'Over 250'. Due to small sample sizes these two categories have been combined from 2011. The 'Over 200 m²' mean of 23,589.8 kWh (487,937 dwellings) covers every dwelling above 200 m² with no upper limit, so it does not answer the narrower '201 - 250 m²' question.

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_1, cells F27, Q27, AB27, G27, R27, AC27 | 2024 Over 200 count 487,937, mean 23,589.8, median 22,449.1; 201 - 250 count [no data], mean [no data], median [no data]
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Notes, cell B4 | Note 1: Properties with a floor area over 200 square metres were split into '201 to 250' and 'Over 250'. Due to small sample sizes these t
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## 95e3380b-89e4-4558-ba91-095524bb6688

Dates in the file are day/month/year, so 03/04/2025 means Thursday 3 April 2025 and 04/03/2025 means Tuesday 4 March 2025; the file records 64 Metropolitan Police collisions on Thursday 3 April 2025 and 65 Metropolitan Police collisions on Tuesday 4 March 2025.

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 72 (collision date) | date format (DD/MM/YYYY)
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, date=03/04/2025, police_force filter | 64 collisions
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, date=04/03/2025, police_force filter | 65 collisions
- SRC_6ff2cf7300da | Analysis.md, paragraph 3 | analysis convention

## 9609bdcb-3de5-43bc-ba0f-a52dd0d695e5

With all lift links also excluded there is no route at all from the Williams St entrance (vic:rail:FGS_EN1) to platform 1 (stop 10920): the 330-second route without stairs depends on 2 lift legs (vic:rail:FGS_LII to vic:rail:FGS_DP1, 60 s; vic:rail:FGS_CN1 to 10920, 120 s). No, that result alone cannot establish that the real station is closed: it only reflects the supplied static pathway records under the modelling rule, and the reading guide says model routes are not physical-accessibility or real-time guarantees.

### Evidence
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:FGS_EN1_vic:rail:FGS_DP1_escalator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN1 -> 10920 legs total 90 s
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:FGS_EN1_26168_walkway_1, vic:rail:FGS_LII_26168_walkway_1, vic:rail:FGS_LII_vic:rail:FGS_DP1_elevator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_elevator_1 | vic:rail:FGS_EN1 -> 10920 legs total 330 s
- SRC_4777e72e4288 | pathways.txt, rows with from_stop_id or to_stop_id=vic:rail:FGS_EN1 | 2 links touch vic:rail:FGS_EN1
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native traversal secon
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## 968e0e92-15e1-461d-a408-121e6adfb525

At the map's stated scale of 50 feet to an inch, 1.6 inches on the original printed sheet is 80 feet, which is 24.384 m (1 ft = 0.3048 m). No: 1.6 inches measured on a resized screen image gives no such guarantee, because the image can be shown at any size, so the 50-feet-per-inch scale holds only on the original printed map.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, title block, scale line under the company name | scale 50 ft to an inch; locator values: 1.6 in x 50 ft/in = 80.0 ft = 24.384 m (1 ft = 0.3048 m exactly; 24.38 m rounded)
- SRC_6bc0da1d4d44 | Analysis.md, sentences 8, 9, 15 | scale exercise assumes original printed map; locator values: 0.3048
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 96b19d08-10d6-405c-8ff5-de30bf6d6aff

The sheet-1 water note says the supply came from the Huachuca Water Co's works, with a reservoir 26 miles away and 1,800 ft above Allen Street, that water was conveyed in 7-inch pipes to the town limits, and that there were 35 or 55 hydrants (the first digit of the hand-lettered count is ambiguous in the scan). No: the same note says the City Water Works Co's pipes are for family use only, so that pipe is not part of the stated fire-service provision.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes; locator values: 1,800
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 97eb78f5-c53a-46de-bea9-15f7ebcc5de1

No, the North quay study and Inspection corridor areas cannot simply be added: the naive sum of their raw DSM-DTM >= 6 m areas is 19,654.38 m² + 3,752.50 m² = 23,406.88 m² (exactly 23,406.875 m²), but the correct union, counting each overlapping pixel once, is 20,871.13 m² (exactly 20,871.125 m²), so 2,535.75 m² (40,572 pixels) would be double counted.

### Evidence
- SRC_6341327af7f5 | surface.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | union selection: 333,938 px >= 6 m; locator values: 2,535.75; 20,871.125; 23,406.875; 40,572
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700; locator values: 3,752.50; 19,654.38
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c (properties.name=Inspection corridor) | Inspection corridor polygon geometry, EPSG:27700
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study
- SRC_6341327af7f5 | surface.tif, band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | union selection: 333,938 px >= 6 m
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | terrain values subtracted for Inspection corridor
- SRC_4d4d5999b8ba | Analysis.md, paragraph 3 ('For raster analysis, read...') | for combined areas union the selection before counting pixels.

## 983581ce-6200-466e-8b75-f9f80e440eec

The closest entrance to platform 9 (stop 22188) at Southern Cross Railway Station in a straight line is vic:rail:SSS_sEN4 ("Spencer St"), 119.62 m away by WGS84 ellipsoidal distance, among the 13 entrance/exit records of vic:rail:SSS. Cite the stop_id vic:rail:SSS_sEN4, because 7 entrances share the name "Spencer St".

### Evidence
- SRC_9d999a4195e2 | stops.txt, stop_id=vic:rail:SSS_sEN4 and stop_id=22188, stop_lat/stop_lon | vic:rail:SSS_sEN4 Spencer St is 119.62 m from 22188
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 5 | Use WGS84 geodesic point distances for radius/nearest queries.

## 98596035-9ecf-481c-abc4-b404ca895601

No: none of the supplied files contains population or resident figures; the boundary features carry only shapeGroup, shapeID, shapeISO, shapeName and shapeType, and the rasters hold land-cover class codes, so this cannot be calculated from the attached files. Only the area itself can be given: mapped Tree cover is 320.0 km² within the City of Cape Town boundary in the 2021 v200 map.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²
- SRC_5150452c4fae | municipalities.geojson, feature properties | fields: shapeGroup, shapeID, shapeISO, shapeName, shapeType
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## 997501b5-df7f-4ded-811c-25db89dd17f0

Pioneer Livery and Occidental Hotel are in the same block, not on opposite sides of Allen Street: both lie in the same block (its number could not be read reliably from this scan) on sheet 2. That block is bounded by Allen Street to the north, Tough-nut Street to the south, Fourth Street to the west and Fifth Street to the east.

### Evidence
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, label 'Pioneer Livery' at pixels x1772-2015, y5985-6104 | Pioneer Livery location
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, label 'Occidental Hotel' at pixels x1182-1766, y5061-5179 | Occidental Hotel location
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, INDEX, entry 'Pioneer Livery' | Pioneer Livery: sheet 2
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, INDEX, entry 'Occidental Hotel' | Occidental Hotel: sheet 2
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## 99786b9c-586f-4219-b7c1-658988f021e9

No, we cannot promise a wheelchair-accessible bus from these files: neither seremban_a.zip nor seremban_b.zip has a wheelchair_accessible column in trips.txt or wheelchair_boarding in stops.txt. Accessibility for that journey is therefore unknown, neither confirmed nor ruled out.

### Evidence
- SRC_625739440a7f | seremban_a.zip, trips.txt and stops.txt header rows | trips.txt: route_id, service_id, trip_id, shape_id, direction_id; stops.txt: stop_id, stop_code, stop_name, stop_lat, stop_lon, parent_station
- SRC_e4d02c4824ef | seremban_b.zip, trips.txt and stops.txt header rows | trips.txt: route_id, service_id, trip_id, shape_id, direction_id; stops.txt: stop_id, stop_code, stop_name, stop_lat, stop_lon, parent_station
- SRC_fba9b1d4b960 | SourceGuide.md, paragraph 'Seremban' | historical scheduled snapshots, not real-time

## 99ca2ec3-9369-4cc9-9fd7-24b5dcb0263e

DCC has 518 distinct non-null Species labels, and 152 rows have no Species label (null). No, that is not necessarily a count of biological species: 40 of the labels are genus-only, unknown or non-tree entries such as "Prunus sp.", "Ulmus sp." and "Populus sp.".

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Species (distinct non-null values) | 518 distinct labels; 152 null
- SRC_a9426f7d7b10 | DCC.json, Species labels ending in sp or sp. (genus only), or naming Unknown or a non-tree entry | 40 labels, e.g. Prunus sp.; Ulmus sp.; Populus sp.; Unknown Broadleaf; Suitable Planting Location; Betula sp.

## 9a1a2f89-cc16-4d4b-9c7b-57bc40c3389b

In the Inspection corridor, 60,040 of the 206,874 selected pixels of 0.0625 m² each (12,929.63 m² of selected raster support) have a raw DSM-DTM height difference >= 6 m, which is 3,752.50 m² (exactly 3,752.5 m²) and 29.02% of the selected support. No, that is not enough to tell a bus operator the route is obstructed: the DSM records the top surface, so a height difference does not show whether there is clearance underneath or whether the raised surface is in the carriageway, raw values include outliers, and the corridor is organiser-authored hypothetical geometry, not an official road alignment.

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c (properties.name=Inspection corridor) | Inspection corridor polygon geometry, EPSG:27700; locator values: 0.0625; 29.02; 3,752.5; 12,929.63; 60,040; 206,874
- SRC_6341327af7f5 | surface.tif, band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | Inspection corridor: 60,040 of 206,874 selected pixels >= 6 m
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | terrain values subtracted for Inspection corridor
- SRC_4d4d5999b8ba | Analysis.md, paragraph 3 ('For raster analysis, read...') | pixels are selected when their centre is on or inside the polygon, hole interiors exc
- SRC_4d4d5999b8ba | Analysis.md, paragraph 2 ('StudyAreas is organiser-authored hypothetical...') | StudyAreas is organiser-authored hypothetical geometry, not official parcels, roads o

## 9a2e8722-f2f3-477d-ac3d-ad207032b261

For space 3-1, the standard Pset_SpaceCommon.Category is 'Residential and Recreation', while the custom AR_Ruum.115_Kategooria field is 'elutuba/köök'. No, an importer should not merge them as identical: they hold different values (a broad standard category versus a room-type label), even though the requirements workbook maps 115_Kategooria to Pset_SpaceCommon.Category, so both should be kept separately.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #10604 Pset_SpaceCommon and #10620 AR_Ruum of IfcSpace #10599 | Category 'Residential and Recreation'; 115_Kategooria 'elutuba/köök'
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, row 11 (C11, D11, L11) | 115_Kategooria -> Pset_SpaceCommon.Category

## 9a369e5e-aaa3-422c-85a5-5b45d3012909

From the 3D ring coordinates, the two LoD2 roof surfaces (RoofSurface) measure 74.36 m² and 74.36 m², a combined roof surface area of 148.7 m² (148.7158 m² before rounding). Adding the rounded stored area fields instead would give 148.8 m².

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_b9470154-bb15-4253-bdb2-85f01a22d195_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 2: stored area=74.4, roofpitch=50.0; 3D 74.36, plan 57.00 m2, tilt 39.95 deg; locator values: … from 3D coordinates (2 surfaces, LoD2, holes excluded) = 148.7158 m2, reported to 0.1 m2 = 148.7 m2; Sum of the rounded stored area fields = 148.8 m2 (for comparison only)
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0; 3D 74.36, plan 57.00 m2, tilt 39.95 deg
- SRC_37c01579003b | SourceGuide.md, paragraph 4 | A ring pos_list contains whitespace-separated x y z coordinates with srs_dimension=3.; Keep surface type and LoD explicit to avoid counting the same building through several ...; Keep original stored field values even if a requested calculation uses a different ...

## 9b9f36d6-51bc-4a56-bc64-d3510a82df7f

The historical revisions CSV contains 824 change rows and 127 distinct collision IDs (accident_index values as stored); however, 667 rows store the ID in spreadsheet scientific notation, and rebuilding those IDs from accident_year and accident_ref_no gives 608 distinct collisions. No, neither number should be added to the 2025 collision total: the rows are corrections to records already published for earlier years (accident years 1994 to 2024), not newly reported collisions, and one collision can have several change rows.

### Evidence
- SRC_19af4c6b9290 | dft-road-casualty-statistics-historical-revisions-data.csv, all data rows (accident_index, accident_year, effective_date_of_change) | 824 change rows, 127 distinct accident_index
- SRC_19af4c6b9290 | dft-road-casualty-statistics-historical-revisions-data.csv, accident_index, accident_year, accident_ref_no | 667 rows with ID like 2.0175E+12; 608 rebuilt distinct IDs
- SRC_4c615a5c9e17 | Publisher.html, Changes and revisions section | revisions apply to previous years' data

## 9c31aaef-bf3c-46e3-b77f-b9fd8b88ff36

2007/2008 has the highest recorded energy sold in this file, 11,163,191,491.69 kWh = 11,163.19 GWh.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells D31 and A31 | energy sold 2007/2008 = 11,163,191,491.69 kWh; locator values: 11,163.19

## 9c6c053b-075a-4f49-ae45-eda77edb0423

In worksheet row 2, X4 is 21.43% of X2 (110.25 / 514.5). X3 + X4 = 294 + 110.25 = 404.25, which is 110.25 below X2 = 514.5 in the native values.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, cells A2:J2 | row 2 values; locator values: 110.25; 514.5; Row 2: X4 / X2 = 110.25 / 514.5 = 21.43% (unrounded 21.4286%); Row 2: X3 + X4 = 294 + 110.25 = 404.25
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## 9d24effd-5648-43b0-8ac9-cf3e70b2b0af

451 DLR entries have Age code 0, compared with 617 DCC records labelled "Newly Planted (Within 5 years)". No, they cannot be counted as the same age group: DLR Age is an integer code whose meaning the supplied metadata does not document, unlike DCC's explicit text label, and 34 of the DLR Age-0 records have Act_height of 10 or more.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Age = 0 | 451 records
- SRC_a9426f7d7b10 | DCC.json, Age = "Newly Planted (Within 5 years)" | 617 records
- SRC_2c9766a7c172 | DLR_metadata.json, result.notes | A dataset containing trees in the DLR area in 2019. This dataset is only a partial representation of the actual tree count within DLR and contains fields such as Location, Species, Height, Spread, Trunk and Age. Please note this data is for information purposes only and may not be an exact represen…
- SRC_36c9e32d5795 | Analysis.md, paragraph 4 | Report the recorded numerical statistic without inventing unit conversions or undocumented class-code meanings.

## 9d7d21f4-f480-4335-a3ec-4b48d26e390e

On Saturday 26 December 2026, calendar_dates.txt removes service T2_2 (exception_type 2), so after exceptions only service UI remains, giving 1,992 active trip IDs. Using the ordinary Saturday flags and ignoring exceptions would select services T2_2 and UI, giving 3,984 trip IDs, which is 1,992 more than the 1,992 trip IDs actually active.

### Evidence
- SRC_26d049dc8687 | trips.txt, service_id in ['UI'] | 1,992 trips active on 20261226; locator values: 3,984
- SRC_a499bf6a5ce6 | calendar_dates.txt, service_id=T2_2, date=20261226 | exception_type=2
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 1 | Apply weekday/service windows, then calendar-date additions/removals.

## 9e697cb0-cace-4829-b87d-542a67a77dcf

In the 2024 entry, 25,966 trees were planted and 184 were removed (stored as -184; the minus sign only marks removals), a net addition of 25,782 trees.

### Evidence
- SRC_6eef62cb8980 | records.csv, annee=2024, plantes_annuel and abattus_annuel and solde_net_annuel and solde_net_cumule | 2024: planted 25966, removed -184, net 25782, cumulative 69675
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.description | annual planted/removed; net annual = difference; cumulative = sum of net since 2020
- SRC_82ce8e61c4e0 | DatasetMetadata.json, dataset_item.metas.default.modified | catalogue modified 2026-05-12T11:45:02+00:00
- SRC_1a80f3e7097f | SourceGuide.txt, paragraph 1 (flows, stock, negative removals, June 2025 update) | annual counts are flows; cumulative net is a stock; CSV stores removals negative; 2025 data updated June 2025

## 9ee9edec-5d11-4273-be24-1beda194895a

The 2024 England and Wales electricity sample has 23,484,625 dwellings and the gas sample 18,942,019, so the electricity sample is 4,542,606 dwellings larger. No, that difference does not tell us how many homes have no gas: both are matched and filtered samples rather than counts of all homes, and each fuel has its own meter matching, permitted consumption range (100 kWh to 50,000 kWh for gas, 100 kWh to 25,000 kWh for electricity) and exclusions of imputed or incomplete records.

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cell L27 | 2024 gas sample, all dwellings: 18,942,019; locator values: 4,542,606
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Cover sheet, cell A21 | Permitted annual range: gas 100 kWh to 50,000 kWh; electricity 100 kWh to 25,000 kWh
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_6, cell L27 | 2024 electricity sample, all dwellings: 23,484,625
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Cover sheet, cell A20 | The HM Revenue & Customs (HMRC) Council Tax Database (formerly the Valuation Office Agen
- SRC_68eec9486ea6 | SourceGuide.txt, line 5 | Means, medians, sample counts and population totals are different quantities.
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## a1058c3d-3747-4ccb-b196-c8de3f3419b1

No: the mapped Tree cover area within the City of Cape Town boundary is 249.6 km² in the 2020 v100 map and 320.0 km² in the 2021 v200 map (a difference of 70.4 km²), but ProductNotes states that different classification algorithms were used for the two editions, so a change in map labels can reflect either the landscape or the method. The gap between the two map totals therefore does not show an actual gain of 70.4 km² of Tree cover in one year.

### Evidence
- SRC_64eab3416b2b | cape_town_2020.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10) in 2020: 3,505,179 cells, 249.59 km²; locator values: 70.4; 320.0
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10) in 2021: 4,492,815 cells, 320.00 km²
- SRC_c0bd49744fb1 | ProductNotes.txt, section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, so a change in map...
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## a106b266-075d-4e01-a9f0-9565d5c81f99

Measured from above, the two roof faces have a plan (horizontal) area of 114.0 m², which understates their combined sloping surface area of 148.7 m² by 34.7 m², or 23.3% of the sloping area.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_b9470154-bb15-4253-bdb2-85f01a22d195_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 2: stored area=74.4, roofpitch=50.0; 3D 74.36, plan 57.00 m2, tilt 39.95 deg; locator values: … from 3D coordinates (2 surfaces, LoD2, holes excluded) = 148.7158 m2, reported to 0.1 m2 = 148.7 m2; Sum of the rounded stored area fields = 148.8 m2 (for comparison only)
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, BoundarySurface original_id=BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf_14a39745-29a8-491e-b9ae-26fffb77e02f_2, ring pos_list via HAS_POLYGON/HAS_EXTERIOR_RING | RoofSurface 1: stored area=74.4, roofpitch=50.0; 3D 74.36, plan 57.00 m2, tilt 39.95 deg
- SRC_37c01579003b | SourceGuide.md, paragraph 4 | A ring pos_list contains whitespace-separated x y z coordinates with srs_dimension=3.; Keep surface type and LoD explicit to avoid counting the same building through several ...; Keep original stored field values even if a requested calculation uses a different ...

## a19321b2-0f6a-427a-99cd-83f2b4da5554

The two documents use the same season codes but different labels: the Readme gives season as 'season (1:springer, 2:summer, 3:fall, 4:winter)', while the publisher metadata gives '1:winter, 2:spring, 3:summer, 4:fall', so code 1 is 'springer' (that is, spring) in the Readme and 'winter' in the publisher metadata. In day.csv, code 1 runs from 21 December to 20 March, which matches the publisher metadata's 'winter' label.

### Evidence
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field season | season: season (1:springer, 2:summer, 3:fall, 4:winter)
- SRC_2b60cf6d4341 | publisher_metadata.json, data.variables[name=season].description | season: 1:winter, 2:spring, 3:summer, 4:fall
- SRC_7824dbf4af25 | day.csv, season and dteday columns | season code changes: 2011-03-21 -> 2; 2011-06-21 -> 3; 2011-09-23 -> 4; 2011-12-21 -> 1; 2012-03-21 -> 2; 2012-06-21 -> 3; 2012-09-23 -> 4; 2012-12-21 -> 1

## a2173b58-9992-4aeb-ac54-c0550ac0a2fe

WD-6294 has the largest supplied crown footprint, with a planar area of 139.83 m² in EPSG:2056 (SE-5521 41.64 m², WO-5718 73.93 m²).

### Evidence
- SRC_abecc73b3d4f | crown-drawing-view.geojson, feature baumkataster_kronendurchmesser.1 (baumnummer=SE-5521) | planar area 41.64 m² in EPSG:2056
- SRC_abecc73b3d4f | crown-drawing-view.geojson, feature baumkataster_kronendurchmesser.2 (baumnummer=WO-5718) | planar area 73.93 m² in EPSG:2056
- SRC_abecc73b3d4f | crown-drawing-view.geojson, feature baumkataster_kronendurchmesser.3 (baumnummer=WD-6294) | planar area 139.83 m² in EPSG:2056
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Die Kronendurchmesser im Baumkataster sind unvollständig, ...' | Crown-diameter drawing for CAD export; register crown diameters are incomplete and only

## a3497c6c-d9e2-42d2-a73f-3c5585b6da8b

In Thames Valley, 41.78% of casualty records (1,548 of 3,705) used injury-based reporting; in Hampshire, 37.92% of casualty records (1,632 of 4,304) used injury-based reporting. Based on the guidance, the Hampshire adjusted estimate has the greater reporting-system uncertainty, because a smaller share of its casualties was recorded on the injury-based system and estimates with a larger IBRS share are more reliable.

### Evidence
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, police_force=44 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Hampshire: recorded serious 949, adjusted 905.89, fatal 37, IBRS 1632/4304; locator values: 37.92; … the greater reporting-system uncertainty (Thames Valley 41.78%, Hampshire 37.92%)
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, police_force=43 (via collision_index): casualty_severity, casualty_adjusted_severity_serious, casualty_injury_based | Thames Valley: recorded serious 677, adjusted 734.04, fatal 58, IBRS 1548/3705; locator values: 41.78
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, rows 1712-1714 (casualty casualty_severity) | casualty_severity 1 = Fatal, 2 = Serious
- SRC_c7df263a4ff2 | dft-road-casualty-statistics-severity-adjustment-figure-guidance.txt, paragraph 3 | severity guidance: definition; severity guidance: fatal
- SRC_c7df263a4ff2 | dft-road-casualty-statistics-severity-adjustment-figure-guidance.txt, paragraph 10 | severity guidance: uncertainty; severity guidance: reliable
- SRC_6ff2cf7300da | Analysis.md, paragraph 4 | analysis convention

## a34b2f74-b1d5-49a2-8bfc-ede125cbc45f

On 2 January 2011, hour label 5 is absent (hour.csv has 23 hourly rows for that date). Over the 23 recorded hours of 2 January 2011, the mean normalised temp is 0.363478, while inserting zero for the 1 absent hour and dividing by 24 gives 0.348333. The daily temp in day.csv is 0.363478, which matches the recorded-hours mean to 6 decimals.

### Evidence
- SRC_9653e8986c3b | hour.csv, dteday=2011-01-02, temp column | 23 rows, sum temp 8.3600; locator values: 0.348333
- SRC_9653e8986c3b | hour.csv, dteday=2011-01-02, instant 25-47, hr column | 23 rows; absent hr 5
- SRC_7824dbf4af25 | day.csv, dteday=2011-01-02, cnt | daily cnt 801
- SRC_7824dbf4af25 | day.csv, dteday=2011-01-02, temp | daily temp 0.363478

## a40b495c-d7c6-4594-a4e0-961bc5003541

In the DCC export, 185 records have Condition "Dead" and 17 records have Condition "Stump", kept as separate categories.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Condition = "Dead" | 185 records
- SRC_a9426f7d7b10 | DCC.json, Condition = "Stump" | 17 records

## a56ab945-6a82-4c3a-af50-da8b31cee26a

According to the publisher, the October clock-change day has 25 hours but is still stored as 96 quarter-hour rows, and the values between 1:00 and 2:00 aggregate the consumption of the two repeated hours. No, duplicating the supplied rows cannot recover two separate observed hour profiles: each of the four 01:00 to 01:45 rows already holds the combined two-hour consumption, and the split is not in the file.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column timestamp, date labels 2011-10-30, 2012-10-28, 2013-10-27, 2014-10-26 | autumn clock-change days, 96 rows each
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 4, sentence 4 | Every year in October time change day (which has 25 hours) the values between 1:00 am an
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 4, sentence 1 to sentence 2 | All time labels report to Portuguese hour. However all days present 96 measures (24*4).
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## a5cef3fb-b4bd-4ee4-bfab-9859550b236a

The missing part of eThekwini (511.7 km², 20.02% of the boundary) lies to the south of the supplied S30E030 window, so on the same 3x3-degree grid the additional 2021 tile needed is S33E030 (30°E to 33°E, 33°S to 30°S). The gap is to the south, not the west.

### Evidence
- SRC_5150452c4fae | municipalities.geojson, features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²; locator values: 20.02; 511.7
- SRC_a062e48f5968 | ethekwini_north_2021.tif, raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 3 | The eThekwini case supplies the northern WorldCover tile only.
- SRC_a062e48f5968 | ethekwini_north_2021.tif, TIFF tag product_tile and raster bounds | tile S30E030; window lat -30.0000 to -29.5011, lon 30.5599 to 31.1863
- SRC_c0bd49744fb1 | ProductNotes.txt, section 1 (Product editions and spatial grid) | S30E030 spans 30E to 33E and 30S to 27S.; The adjacent tile to its south is S33E030.
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## a672a8a9-5985-4aa4-9998-5f6c5872fb25

No: Tree cover is a map class for areas dominated by trees with at least 10% tree cover, where other surfaces can occur beneath the canopy, so its total is not a measured canopy area. Call it "Mapped Tree cover class area, ESA WorldCover 2021 v200 (10 m), 2020 City of Cape Town boundary", which is 320.0 km² within the City of Cape Town boundary.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²
- SRC_c0bd49744fb1 | ProductNotes.txt, section 2 (Classification values) | Tree cover includes areas dominated by trees with cover of at least 10%; other surface...
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 2 | These files support historical map-based analyses.
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## a70e1b34-08a7-4963-9ca2-3377924bd9da

3,648 DCC records have Species text starting with "Acer "; 259 of them have Condition "Poor (Low Vitality/Extensive Defects)", which is 7.10% of that group.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Species starts with "Acer " AND Condition = "Poor (Low Vitality/Extensive Defects)" | 259 records; locator values: 7.10; 3,648
- SRC_a9426f7d7b10 | DCC.json, Species starts with "Acer " | 3648 records

## a7b050e8-3e29-42ef-9cae-5211b91d5941

The fastest modelled route without stairs (modes 1, 5, 6 and 7) to platform 9 (stop 22188) starts at the Collins St entrance (vic:rail:SSS_cEN1) and takes 180 seconds (3 minutes), via walkway 30 s, fare gate 24 s, walkway 6 s, lift 120 s. The straight-line closest entrance, vic:rail:SSS_sEN4 (Spencer St, 119.62 m), needs 462 seconds (7 minutes 42 seconds) on the same model.

### Evidence
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:SSS_cEN1_vic:rail:SSS_cCN1_walkway_1, vic:rail:SSS_cCN1_vic:rail:SSS_cDP4_fare_gate_0, vic:rail:SSS_cDP4_vic:rail:SSS_LI6_walkway_1, vic:rail:SSS_LI6_22188_elevator_1 | vic:rail:SSS_cEN1 -> 22188 step-free total 180 s; locator values: … closest entrance is vic:rail:SSS_sEN4 "Spencer St" (119.62 m), whose step-free route time is 462 s; the winner vic:rail:SSS_cEN1 is 123.86 m away in a straight line
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native traversal secon
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## a7e846be-4821-4b7a-bf39-d1a522718c47

No. The fieldwork was carried out between January and June 2022, starting with focus groups in January 2022; 2025 is the publication year (published April 29, 2025).

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 6, section 'Data collection and methodology' | Conducted between January and June 2022, the research validates the methodology’s rep…; During the focus group discussions conducted in January 2022, it became evident that …
- SRC_4007ccef1d66 | burgos.pdf, page 17, section 'Discussion' | The primary limitation of this study is the time elapsed between the fieldwork, data …
- SRC_4007ccef1d66 | burgos.pdf, page 1, citation box | Published April 29, 2025

## a917ea1a-73fa-401d-af5f-dd78aa498f2b

No configuration violates it: all 768 satisfy X2 = X3 + 2 x X4 exactly, 0 violations (for example row 2: 294 + 2 x 110.25 = 514.5 = X2). This is a numerical identity in the table, not a documented definition: the metadata gives no formula or units.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 2 to 769, columns B:D | X2 vs X3 + 2*X4 for all rows; locator values: 110.25; 514.5
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## a93c1a07-9f7d-4c61-b4e3-1c68420b953e

No. The report says "Likewise the JRC-ERA-Interim and NSRDB datasets have been taken offline." (PDF page 9) and "The out-dated NSRDB dataset previously available for large parts of America has now been removed." (PDF page 14), and Table 2 (PDF page 15) lists 'NREL NSRDB removed' in the PVGIS 5.3 column. NSRDB is therefore not one of the supplied datasets; the report only says that "addition of a newer version of NSRDB could be considered in the future" (PDF page 14).

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 9 (printed p. 7), section 2.2 Software, sentence 'Likewise the JRC-ERA-Interim and NSRDB datasets have ...' | NSRDB: Likewise the JRC-ERA-Interim and NSRDB datasets have been taken offlin
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'The out-dated NSRDB dataset previously available for ...' | NSRDB: The out-dated NSRDB dataset previously available for large parts of Am
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'Addition of a newer version of NSRDB ...' | NSRDB: Addition of a newer version of NSRDB could be considered in the future; Addition of a newer version of NSRDB could be considered in the future.
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 15 (printed p. 13), Table 2, row Solar radiation (satellite) | PVGIS 5.2.1: NREL NSRDB 2005-2015; PVGIS 5.3 (since Sept. 2024): NREL NSRDB removed

## a964c39a-7142-40e8-9064-a6a6f4353fad

No. With recorded crown diameters of 3.5 m and 6 m (radii 1.75 m and 3 m, sum 4.75 m), the centres of 00008100_00229d31 and 00008100_0015058f are 6.72 m apart in EPSG:25833, so the circles do not overlap and the gap between their nearest edges is 1.97 m.

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres); locator values: 4.75; 6.72; … es do NOT overlap: gap between nearest edges = distance - (r1 + r2) = 6.7185 - 4.75 = 1.97 m
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_00229d31, kronedurch and gml:pos | 00008100_00229d31: kronedurch 3.5 m, point; locator values: 1.75; 25833
- SRC_3b4b65dd8e3d | strassenbaeume.gml, wfs:member gml:id=strassenbaeume.00008100_0015058f, kronedurch and gml:pos | 00008100_0015058f: kronedurch 6.0 m, point; locator values: 25833
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Question-defined circles and survey rules are explicit hypothetical calculations, not actual canopy polygons, measured shade or municipal policy.

## a9aa8b52-0d5c-4d48-be42-3e1077a1707b

Neither. In this paper 'non-critical' means that people with physical disabilities can manage without the feature without significantly affecting their autonomy and safety, and the authors describe these requirements as important according to regulations. They kept them in the checklist because they are essential for people with visual or hearing impairments, and they found that no signpost or bus shelter in Burgos offered Braille information.

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 7, section 'Data collection and methodology' | Critical requirements must always be met to ensure the autonomous and safe use of pub…; Non-critical requirements, while important according to regulations, can be managed b…; The classification of requirements was guided by the question: “Does the absence of t…; However, certain requirements, whil…
- SRC_4007ccef1d66 | burgos.pdf, page 16, section 'Discussion' | While these requirements are not essential for a person with a physical disability to…
- SRC_4007ccef1d66 | burgos.pdf, page 15, section 'Non-critical Requirements' | None of the signposts and bus shelters provide information, names, or routes of the l…
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement NCS.4 | NCS.4 (non-critical, stop itself): Line information: Identification and denomination in Br
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement NCS.5 | NCS.5 (non-critical, stop itself): Line Information: Identification, name and route in Bra

## aa54d895-d321-4366-9da7-fe6e2cd5253f

Over 2024 as a whole, the climate-corrected GRDF total of 232,846 GWh is 103.51% of the raw total of 224,951 GWh. This uses the annual sums of the twelve monthly GRDF-France values, so each month counts in proportion to its consumption rather than equally.

### Evidence
- SRC_2c622d61f6e8 | records.csv, dataset correction_climatique_grdf, annee=2024 (mois 1-12), columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf | 2024: raw 224,951, corrected 232,846, correction +7,894 GWh; locator values: … totals, consumption-weighted) = 232,846 / 224,951 = 103.51%; for contrast the unweighted mean of the 12 monthly corrected/raw ratios is 100.43%
- SRC_dc100a94ccc0 | SourceGuide.txt, line 4 | Keep the publisher's column names, reference periods and provisional/final version field

## aa6b4cf0-c857-411d-8ec6-071038a94580

The latest end_date in calendar.txt is 20261231 (Thursday 31 December 2026). No, that does not mean every route runs on every date up to then: each service runs only on its flagged weekdays inside its own window, 17 of the 24 service_ids end earlier and calendar_dates.txt removes services on 21 service-dates. Only 16 of the 34 routes have any trips on services that reach 20261231; the other 18 (17 replacement-bus routes and Flemington Racecourse Line) do not.

### Evidence
- SRC_dd4d119167a0 | calendar.txt, column end_date, service_id T2_2, T3_2, T5_2, T6_2, UI, UL, UY | latest end_date 20261231
- SRC_26d049dc8687 | trips.txt, route_id and service_id; services ending 20261231 | 16 of 34 routes have such trips; locator values: 20261231
- SRC_a499bf6a5ce6 | calendar_dates.txt, all rows, exception_type=2 | 21 service removals
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 1 | Apply weekday/service windows, then calendar-date additions/removals.

## ab07606c-d3df-459f-923c-68d87fce8ad4

Mean Y1 is 13.34 for X5 = 3.5 (n = 384 configurations) and 31.28 for X5 = 7 (n = 384 configurations). That is an increase of 17.94, or 134.48% relative to the X5 = 3.5 value. It is not a matched comparison: X1 (Relative Compactness) is 0.62, 0.64, 0.66, 0.69, 0.71 and 0.74 in the X5 = 3.5 group but 0.76, 0.79, 0.82, 0.86, 0.9 and 0.98 in the X5 = 7 group (X1 = 0.62, 0.64, 0.66, 0.69, 0.71 and 0.74 never occurs with X5 = 7 in the table), and X2, X3 and X4 also differ, so the difference mixes the X5 change with a change in X1, X2, X3 and X4.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 and 372 more, columns A:J | all rows, X5=7: 384 rows; locator values: 31.28; Change in mean Y1 from X5 = 3.5 to X5 = 7: 13.34 -> 31.28, difference 17.94, percentage change relative to X5 = 3.5: 134.48% (unrounded 134.478%); Not a matched comparison: X1 (Relative Compactness) takes ['0.62', '0.64', '0.66', '0.69', '0.71', '0.74'] in the X5 = 3.5 group but ['0.76', '0.79', '0.82', '0.86', '0.9', '0.98'] in the X5 = 7 group
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37 and 372 more, columns A:J | all rows, X5=3.5: 384 rows; locator values: 13.34
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## ab426c4d-94cd-439b-ad31-e633554ba83d

876 of the 811,555 measurement rows in history.csv have a RAD_DHP value at or below zero (all equal to 0). No, that does not tell us how many trees were dead: the dictionary defines DHP only as the trunk diameter measured at breast height (1.4 m above the ground), and the file has no status or mortality field (its columns are RAD_TYPE, RAD_EMP_NO, RAD_DHP, RAD_DATE_PRISE, ESSENCE_LATIN), so a zero is a recorded diameter value, not a death record.

### Evidence
- SRC_6df6aac073d6 | history.csv, column RAD_DHP, all 811,555 data rows | RAD_DHP: 0 blank, 876 zero, 0 negative; locator values: 811,555
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, Dictionnaire des données, field DHP | DHP: Mesure du Diamètre du tronc d’un arbre à la Hauteur de la Poitrine qui équivaut

## ab52bffb-924d-4c5c-b78a-f3a4c88b2a15

We actually downloaded 4 distinct buildings across the two pages (0503100000004561, 0503100000004562, 0503100000004563 and 0503100000004567). The pages hold 5 features (2 in 3dbag_page_a.json and 3 in 3dbag_page_b.json), because building 0503100000004563 appears on both pages, while the numberReturned page counters say 3 and 6 (sum 9) and numberMatched 60 and 58, which do not match the buildings actually present. The object count is higher again: each feature holds a Building plus BuildingPart child objects, giving 10 CityObjects in all (4 in 3dbag_page_a.json and 6 in 3dbag_page_b.json), and the BuildingPart children are not separate buildings. The SourceGuide says page counters are not a substitute for inspecting the actual feature array.

### Evidence
- SRC_a3f4365c0e45 | 3dbag_page_b.json, numberMatched, numberReturned and features array | numberMatched 58, numberReturned 6, 3 features; locator values: 0503100000004561; 0503100000004563; 0503100000004567
- SRC_535ab8cab643 | 3dbag_page_a.json, numberMatched, numberReturned and features array | numberMatched 60, numberReturned 3, 2 features; locator values: 0503100000004562; 0503100000004563
- SRC_fba9b1d4b960 | SourceGuide.md, paragraph '3DBAG' | page counters are not a substitute for inspecting the feature array
- SRC_535ab8cab643 | 3dbag_page_a.json, features[1].id | id NL.IMBAG.Pand.0503100000004563, also at 3dbag_page_b.json features[1]
- SRC_a3f4365c0e45 | 3dbag_page_b.json, features[1].id | id NL.IMBAG.Pand.0503100000004563, also at 3dbag_page_a.json features[1]
- SRC_535ab8cab643 | 3dbag_page_a.json, features[*].CityObjects | 4 CityObjects: 2 Building, 2 BuildingPart
- SRC_a3f4365c0e45 | 3dbag_page_b.json, features[*].CityObjects | 6 CityObjects: 3 Building, 3 BuildingPart

## ab945b47-cee4-4ce7-bcca-01441e27bf08

Energy sold rose by 0.76% from 10,238,624,410.00 kWh in 2017/2018 to 10,316,741,850.16 kWh in 2018/2019 (a change of 0.76% with 2017/2018 as the base); the spreadsheet stores this growth as the fraction 0.007629681198728708 in cell E42.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells D41, D42 and E42 | energy sold 2017/2018 10,238,624,410.00, 2018/2019 10,316,741,850.16; locator values: 0.007629681198728708; 0.76

## ac0f2f90-327a-4406-9e4f-f0e922bf6a88

It should say that 35% of road-crash deaths in Nairobi (early findings for 2012-2018) occurred within 20 metres of a matatu (minibus) stop: the 35% is a share of deaths, not of stops, and the report never says stops caused any crash. The distance in the report is 20 metres. It tells us nothing causal: it is a descriptive location pattern, and the report gives no comparison with how many people or vehicles are near stops, so it cannot show that stops cause fatal crashes.

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.13 (original p.14, printed p.11) | 35% of deaths within 20 m of a matatu stop (early findings, RTCs in Nairobi 2012-2018)
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## ac12f62b-444e-4c84-ac63-966014eed484

No. The agency_fare_url in agency.txt is only a web link (https://transport.vic.gov.au/tickets-and-myki), not a fare amount or pricing table. The supplied snapshot has no fare files (such as fare_attributes.txt or fare_rules.txt) and no price, amount or currency column, so a ticket price cannot be calculated from it alone.

### Evidence
- SRC_179f38e05b94 | agency.txt, agency_id=1, agency_fare_url | agency_fare_url is a web link only

## ac280272-800e-4ac7-bf7c-53acac799f71

No, the slide cannot call it the height of the tallest building: the actual recorded maximum point Z is 661.574 m (header Max Z 661.574 m), from a single classification code 7 record (the ASPRS LAS specification reserves code 7 for low point / noise), and point Z is an elevation above the vertical datum, not a height above ground. It is also far above the DSM maximum of 423.76 m, so it is an outlier record rather than a building surface.

### Evidence
- SRC_f0fbee606ae6 | survey.laz, LAS header Max Z; point record with largest Z | max Z 661.574 m, class 7
- SRC_6341327af7f5 | surface.tif, band 1, full grid maximum | DSM max 423.76 m
- SRC_4d4d5999b8ba | Analysis.md, paragraph 1 ('This packet uses the...') | preserve source elevations and distinguish point Z from surface-minus-terrain height.

## acd38301-3366-4e8a-974c-78664fe9ab11

No. For 1978/1979 the power factor at system peak (cell I2) and the average monthly load factor (cell J2) are blank: no value is stored, so they are not reported, not reported as zero. For 1978/1979, the published loss percentage is 5.00% (cell H2 stores 0.05), while 100 x (purchased - sold) / purchased = 100 x (4,563,596,600 - 4,335,416,770) / 4,563,596,600 gives 5.00%. The two agree to two decimals.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells F2, D2 and H2 | 1978/1979: purchased, sold, published loss 5.00%; locator values: 0.05; 4,335,416,770; 4,563,596,600
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells I2 and J2 | 1978/1979: cells empty (no stored value)
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Percent loss (%)' | definition of 'Percent loss (%)'

## ace4ca34-a7a4-4f1c-bc5c-4ad26ee74876

27:49:00 on service day Saturday 7 November 2026 means Sunday 8 November 2026 at 03:49 local Australia/Melbourne time (AEDT, UTC+11:00), because hours beyond 24 extend the service day on which the trip started.

### Evidence
- SRC_d06cdc5bef2e | stop_times.txt, trip_id=02-BEG--74-T2-3084, stop_sequence=1, departure_time | first stop 11120 departs 26:38:00
- SRC_d06cdc5bef2e | stop_times.txt, trip_id=02-BEG--74-T2-3084, stop_sequence=27, arrival_time | stop 11214 arrives 27:49:00
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 2 | Hours beyond 24 extend the same service day.
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 3 | Use the agency time zone.

## adb69e30-5504-492f-a302-4a08df8a09df

The LoD 2.2 mesh of building 0503100000004563 has 85.1 m² of roof surface across 4 RoofSurface faces. That does not agree with simply adding the published flat-roof area (b3_opp_dak_plat) 0.3 m² and sloping-roof area (b3_opp_dak_schuin) 90.54 m² (= 90.84 m²): the mesh is 5.7 m² (6.3%) smaller.

### Evidence
- SRC_535ab8cab643 | 3dbag_page_a.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), attributes b3_opp_dak_plat and b3_opp_dak_schuin | flat 0.3 m² + sloping 90.54 m² = 90.84 m²; locator values: 5.7; Using it would miss 16.1 m², i.e. 18.9% of the 85.1 m² sloped roof surface ((3D - projected) / 3D)
- SRC_535ab8cab643 | 3dbag_page_a.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid, RoofSurface faces 21-24, decoded with metadata.transform | 3D roof area 85.1 m²

## adf804e8-7dd4-420c-9853-c4e2e5cda127

The historical guidance gives two cautions: first, vehicle codes change between STATS19 specifications: cars are vehicle_type 9 only since the 2005 specification, and code 109 was used before that, so comparing old and new files on vehicle_type 9 alone will miss earlier cars unless the codes are mapped; second, a six-figure grid reference is not always accurate to 1m: 2005-specification coordinates were recorded to 5 figures (accuracy 10m) and had a trailing zero added to look like 6-figure values, and true 6-figure coordinates were only exchanged from 2018, when the last 4 data providers migrated.

### Evidence
- SRC_cd8e4f0d2a47 | Understanding-historical-road-safety-data.txt, paragraph 5 | historical guidance
- SRC_cd8e4f0d2a47 | Understanding-historical-road-safety-data.txt, paragraph 7 | historical guidance
- SRC_cd8e4f0d2a47 | Understanding-historical-road-safety-data.txt, paragraph 9 | historical guidance
- SRC_cd8e4f0d2a47 | Understanding-historical-road-safety-data.txt, paragraph 11 | historical guidance
- SRC_cd8e4f0d2a47 | Understanding-historical-road-safety-data.txt, paragraph 12 | historical guidance
- SRC_cd8e4f0d2a47 | Understanding-historical-road-safety-data.txt, paragraph 10 | historical guidance
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, rows 1430, 1451 | vehicle_type 9 and older equivalents

## ae027518-96d1-4db0-b370-6ace78f4a9bf

Across the 1233 complete returned records, 33 have no planting year (pflanzjahr null: 33 park, 0 street) and 29 have no stored age (standalter null); 29 records lack both fields.

### Evidence
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, pflanzjahr and standalter null (element absent) | 0 null pflanzjahr, 0 null standalter, 0 null pflanzjahr with a stored standalter; locator values: Both layers (1233 records): 33 records have no planting year (pflanzjahr null) and 29 have no stored age (standalter null); 29 lack both; 4 have a null planting year but a stored age value
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, pflanzjahr and standalter null (element absent) | 33 null pflanzjahr, 29 null standalter, 4 null pflanzjahr with a stored standalter: 00008100_002a3fce standalter 0, 00008100_003847e0 standalter 0, 00008100_003847e2 standalter 0, 00008100_003847e3 standalter 0
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Do not silently fill nulls or reinterpret zero measurements as a removal event.

## ae16906e-b1f8-4666-8db5-820c2b9da738

Using the methods-note windows (Monday to Friday, 08:00 to 09:00 or 15:00 to 16:00 by collision date and clock time, start inclusive and end exclusive), 225 West Midlands casualties aged under 16 fall in those windows, involving 208 separate collisions.

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=20 (collision_index) | West Midlands (police_force 20): 4,738 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 22 (collision police_force) | police_force 20 = West Midlands
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1699 (casualty age_of_casualty) | age_of_casualty -1 = Data missing or out of range
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, age_of_casualty, joined to collision police_force via collision_index | West Midlands (police_force 20): 727 aged 0-15, 125 age -1, 10 age 0
- SRC_6ff2cf7300da | Analysis.md, paragraph 2 | analysis convention
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, date, time (collision_index of the casualties) | 225 casualties aged 0-15 in Monday-Friday windows

## ae2a9995-6f36-4665-9521-c93c16d40738

WD-6294's supplied crown footprint is 98.19 m² larger than SE-5521's, calculated from the unrounded planar areas in EPSG:2056 (139.8317 m² minus 41.6420 m²).

### Evidence
- SRC_abecc73b3d4f | crown-drawing-view.geojson, feature baumkataster_kronendurchmesser.1 (baumnummer=SE-5521) | planar area 41.64 m² in EPSG:2056; locator values: Largest: WD-6294 with 139.83 m²; … unrounded areas: 139.83174094012142 - 41.64196196991706 = 98.19 m²
- SRC_abecc73b3d4f | crown-drawing-view.geojson, feature baumkataster_kronendurchmesser.3 (baumnummer=WD-6294) | planar area 139.83 m² in EPSG:2056
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Die Kronendurchmesser im Baumkataster sind unvollständig, ...' | Crown-diameter drawing for CAD export; register crown diameters are incomplete and only

## ae2da702-68ba-4da6-a42c-fa7bdf21b447

247 Metropolitan Police vehicle records are explicitly flagged as e-scooters (escooter_flag = 1, 'Vehicle was an e-scooter'), and they belong to 246 distinct collisions.

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1678 (vehicle escooter_flag) | vehicle escooter_flag 1 = Vehicle was an e-scooter
- SRC_a1c476447c98 | dft-road-casualty-statistics-vehicle-2025.csv, escooter_flag=1, collision police_force filter | 247 flagged vehicles, 246 collisions
- SRC_4c615a5c9e17 | Publisher.html, Revisions, September 2026 entry | PPT coding improved; e-scooter flag added

## ae4e61f8-cbce-49f3-a3ea-c2670203d989

No. 2012-03-25 and 2012-10-28 each have 96 rows, but the publisher states that 2012-03-25 had only 23 hours, with the 1:00 to 2:00 values set to zero and 2012-10-28 had 25 hours, with the 1:00 to 2:00 values aggregating two hours, so the rows do not map one-to-one onto elapsed quarter-hours.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column timestamp, date labels 2011-03-27, 2012-03-25, 2013-03-31, 2014-03-30 | spring clock-change days, 96 rows each
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column timestamp, date labels 2011-10-30, 2012-10-28, 2013-10-27, 2014-10-26 | autumn clock-change days, 96 rows each
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 4, sentence 3 | Every year in March time change day (which has only 23 hours) the values between 1:00 am
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 4, sentence 4 | Every year in October time change day (which has 25 hours) the values between 1:00 am an
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 4, sentence 1 to sentence 2 | All time labels report to Portuguese hour. However all days present 96 measures (24*4).
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## ae4f7601-aa23-42c6-b6d2-0aa0d3c58504

Filtering all Great Britain casualties to casualty_type 23 selects 481 rows. No, the supplied codebook does not justify calling that an e-scooter total: the data guide gives casualty_type 23 two specification-dependent labels ('Electric motorcycle rider or passenger', introduced in 2011 specification; 'Personal Powered Transporter', introduced in 2024 specification), and the analysis conventions say such entries must not be silently collapsed. None of the 481 rows carry the casualty e-scooter flag, whereas the 1,162 e-scooter-flagged casualties are coded casualty_type 33.

### Evidence
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, escooter_flag=1 | 1,162 flagged casualties
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, all rows (collision_index) | 101,525 collision records, 2025
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, casualty_type=23 | 481 casualty rows with casualty_type 23
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, rows 1778, 1779 | casualty_type 23: 2 labels in the codebook
- SRC_6ff2cf7300da | Analysis.md, paragraph 1 | analysis convention
- SRC_4c615a5c9e17 | Publisher.html, Revisions, September 2026 entry | PPT coding improved; e-scooter flag added

## aece4244-b798-4f63-8d1c-d7b0a12681f9

3 supplied buildings satisfy all 3 conditions (at least 2 address links, at least 2 parcel links and footprint area more than 500 m²): X1MQXNXA5C4P (585.45 m² (585.455 m² at three decimals), 3 address links, 2 parcel links), CG81TDJ17AXG (4,002.49 m² (4,002.485 m² at three decimals), 8 address links, 4 parcel links) and 46JPDFD7KW3E (987.18 m², 2 address links, 2 parcel links).

### Evidence
- SRC_73c107c36dd2 | BuildingDetails.json, all objects, addresses[], plots[] and shape | 3 buildings meet: address links >= 2; parcel links >= 2; footprint area (m²) > 500; locator values: 585.45; 987.18; 4,002.49
- SRC_19befa46a111 | Buildings.geojson, feature id=X1MQXNXA5C4P, geometry (MultiPolygon) | X1MQXNXA5C4P footprint in EPSG:2154 = 585.45 m² (585.455 m² at three decimals)
- SRC_19befa46a111 | Buildings.geojson, feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m² (4,002.485 m² at three decimals)
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=X1MQXNXA5C4P].addresses and [rnb_id=X1MQXNXA5C4P].plots | X1MQXNXA5C4P: 3 addresses, 2 plots
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=CG81TDJ17AXG].addresses and [rnb_id=CG81TDJ17AXG].plots | CG81TDJ17AXG: 8 addresses, 4 plots
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=46JPDFD7KW3E].addresses and [rnb_id=46JPDFD7KW3E].plots | 46JPDFD7KW3E: 2 addresses, 2 plots
- SRC_19befa46a111 | Buildings.geojson, feature id=46JPDFD7KW3E, geometry (MultiPolygon) | 46JPDFD7KW3E footprint in EPSG:2154 = 987.18 m²

## af51e25c-8fc2-4a59-9523-269ce38400ec

No. geometrie_gdo is null in all 81,142 of the 81,142 register features, but every feature still carries its tree location in the GeoJSON geometry member (Point 81,142, EPSG:4326 longitude/latitude), so no locations are lost; geometrie_gdo is just an empty attribute column, not the location field.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.geometrie_gdo and feature geometry | geometrie_gdo null in 81,142; 81,142 non-empty geometries; locator values: 4326

## afeeafa0-72b7-491e-85df-697c8eac97c7

The closest other supplied marker to CG81TDJ17AXG is 1ZCBVGT8J9B2, 244.70 m away as a straight line between the point markers in EPSG:2154, not a walking distance.

### Evidence
- SRC_c49f7085fa41 | Records.json, [rnb_id=CG81TDJ17AXG].point and [rnb_id=1ZCBVGT8J9B2].point | nearest marker 1ZCBVGT8J9B2 at 244.70 m

## b087f245-515f-40f9-97d6-c93cb4384426

stammumfg is documented as 'Stamm Umfang in cm', i.e. the trunk circumference in centimetres, not a diameter in metres. For tree 00008100_0014f10e the stored value 100 means a circumference of 100 cm = 1.00 m (equivalent to a trunk diameter of about 0.32 m).

### Evidence
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:element name=stammumfg, xsd:documentation | stammumfg = Stamm Umfang in cm; locator values: 1.00; … = circumference / pi = 100 / 3.141593 = 31.83 cm (= 0.32 m; unrounded 31.8310 cm)
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0014f10e, stammumfg | 00008100_0014f10e: stammumfg = 100

## b0c7ef9d-c362-494f-80f8-f7e1a31c6e31

One pixel of both grids is 0.25 m x 0.25 m in EPSG:27700 (metre units), so it represents exactly 0.0625 m² of ground.

### Evidence
- SRC_6341327af7f5 | surface.tif, GeoTIFF geotransform (pixel size) and CRS | pixel 0.25 x 0.25 metre, EPSG:27700
- SRC_d6fbb6c886a0 | terrain.tif, GeoTIFF geotransform (pixel size) and CRS | same 0.25 m grid as surface.tif
- SRC_4d4d5999b8ba | Analysis.md, paragraph 1 ('This packet uses the...') | the native raster grid is EPSG:27700 with 0.25 m cells; support area is calculated fr

## b2a95fd3-e76f-41e9-9eb8-552cc40eb3d6

A loader that drops zero traversal_time links would remove 1 source link record from pathways.txt (vic:rail:PKM_EN2 to vic:rail:PKM_EN3, a walkway, bidirectional, so 2 directed links). It should not do that: the study rule routes on native traversal seconds, including 0. A recorded 0 does not prove physically instantaneous travel; it is a modelled value, and the reading guide says model routes are not physical-accessibility or real-time guarantees.

### Evidence
- SRC_4777e72e4288 | pathways.txt, rows with traversal_time=0: pathway_id vic:rail:PKM_EN2_vic:rail:PKM_EN3_walkway_1 | 1 record(s) with traversal_time 0
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native traversal secon
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## b31a0aa5-d8f8-4795-a905-f75bf73f9615

Each of the 12 X1 (Relative Compactness) values is represented with exactly one X2 value (64 rows each), and each X2 value occurs with only one X1 value, so X1 and X2 are in one-to-one correspondence. No, the table never varies X1 while keeping X2 fixed, so an effect of X1 alone cannot be isolated: every X1 difference is confounded with a difference in X2 (Surface Area).

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 2 to 769, columns A:B | X1 and X2 for all rows
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## b31d5ecd-0b4d-415b-8944-357f660cc6b3

Of the 225 West Midlands under-16 casualties in the weekday time windows, 155 were pedestrians, which is 68.89%. No, it is not accurate to describe them all as walking to or from school: the methods note defines the windows as an analytical screen, not a verified school-journey or term-time population, the casualty data has no journey-purpose field, and 70 of them were not pedestrians.

### Evidence
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, casualty_class (window group) | 155 of 225 pedestrians; locator values: 68.89
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=20 (collision_index) | West Midlands (police_force 20): 4,738 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 22 (collision police_force) | police_force 20 = West Midlands
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1699 (casualty age_of_casualty) | age_of_casualty -1 = Data missing or out of range
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, age_of_casualty, joined to collision police_force via collision_index | West Midlands (police_force 20): 727 aged 0-15, 125 age -1, 10 age 0
- SRC_6ff2cf7300da | Analysis.md, paragraph 2 | analysis convention
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, date, time (collision_index of the casualties) | 225 casualties aged 0-15 in Monday-Friday windows

## b32503dd-7eca-49b9-b530-bd6094570ea0

No. The extract contains only 1233 records (838 park + 395 street) from one frozen WFS query window (bbox 391000,5819500,392000,5820500 in EPSG:25833), and the publisher describes the data as covering street trees and only part of the trees in green spaces ("Die Daten umfassen Straßenbäume und einen Teil der Bäume in Grünanlagen."), so it cannot support a complete count of every tree in Berlin, including all parks and forests. It supports only counts of the registered street trees and the registered subset of park trees within that window.

### Evidence
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 2 | The frozen WFS query requested bbox391000,5819500,392000,5820500 in EPSG:25833 with count5000, separately for anlagenbaeume and strassenbaeume.; The declared service scope is street trees and part of the park-tree inventory; the selected window is not city-wide coverage.
- SRC_154de5e9512c | publisher_csw.xml, gmd:identificationInfo/gmd:abstract | Die Daten umfassen Straßenbäume und einen Teil der Bäume in Grünanlagen.

## b3951964-e40a-43f5-a64b-003da56af129

Of the 2,032 register records with strasse exactly 'Uni Irchel, Winterthurerstr. 190' and a known planting year, 629 were planted in 2000 or later, a share of 30.95% (numerator 629, denominator 2,032; the 13 records without a planting year are excluded).

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190', properties.pflanzjahr >= 2000 (non-null denominator) | 629 of 2032 known-year records planted 2000+; locator values: 30.95
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr

## b4bd486a-4813-43d8-a17a-c07ad0ca9757

No, there are no missing cells in the A2:J769 data table: all 7,680 cells hold values, consistent with the catalogue's has_missing_values = "no". The blank rows 770 to 1297 and the empty columns K:L lie outside the data table (they only extend the formatted sheet range A1:L1297), so no, they should not be counted as missing observations.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, header A1:J1 and data A2:J769 | 768 samples x 10 columns; locator values: 1297; Missing cells inside A2:J769: 0 (all 7680 cells hold numbers)
- SRC_584fe4da9221 | Metadata.json, data.has_missing_values; data.num_instances | has_missing_values = no, num_instances = 768
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## b5196d31-f17e-4555-9098-0bd7b069c6b9

No: 18 November 2021 is when the catalogue entry was published, not when the lidar was collected. The source project metadata (SurveyMetadata.xml) gives an acquisition window of 1 April 2021 to 15 April 2021, and this tile's own point timestamps fall on 14 April 2021.

### Evidence
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, idinfo/timeperd/timeinfo/rngdates (begdate, enddate) | 20210401 to 20210415
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, idinfo/citation/citeinfo/pubdate | pubdate 20210803
- SRC_739c09237a6c | CatalogueItem.json, publicationDate, lastUpdated | publicationDate 2021-11-18
- SRC_43a81f2c544c | Survey.laz, point records gps_time (adjusted standard GPS time); header creation date | records 2021-04-14; file created 2021-09-13
- SRC_f7c1c25978c4 | LidarQualityReport.txt, lines 131 and 133, GPS Time Min/Max (all 1,294 project files) | Min GPS Time: Thu Apr 1 21:47:33 2021; Max GPS Time: Tue Aug 24 16:36:27 2021
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 1 | Project acquisition dates, publication dates, source CRS and data-record counts are d

## b6131c7d-8c03-4558-97cc-e2a168e07f69

The declared 5.korrus elevation is 13400 and 1.korrus is 0 in the project length unit (millimetres), so 5.korrus is 13.40 m above 1.korrus.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcBuildingStorey entities, Elevation attribute and IfcRelAggregates | 7 storeys, 5 with aggregated IfcSpace; raw elevations in mm; locator values: … (#279276): elevation 13400 raw (project length unit) = 13.40 m
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcBuildingStorey #7340 and #279276, Elevation | 1.korrus 0, 5.korrus 13400 (mm); locator values: 13.40

## b6d99ebd-f8ad-4de6-b6ff-2bae433c1c64

shapes.txt has 1,037,143 coordinate records and 1,700 distinct shape IDs. No, they are not additional station locations: the reading guide says shape points describe vehicle alignments (the paths trips follow), while locations are the 2,868 records of stops.txt.

### Evidence
- SRC_d7a61e0acc5f | shapes.txt, all data rows, column shape_id | 1,037,143 point rows; 1,700 distinct shape_id
- SRC_9d999a4195e2 | stops.txt, all data rows | 2,868 location records
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 9 | Shape points describe vehicle alignments.

## b7a5258c-89bc-4de3-8e19-5537a73b5ee9

In certificates-2025.csv, Coolock Swimming Pool has a heating intensity of 1092.73 kWh/m²/yr on 782 m², an annualised heating proxy of 854,514.86 kWh/yr, while Civic Offices has 83.13 kWh/m²/yr on 40,862 m², a proxy of 3,396,858.06 kWh/yr. Civic Offices therefore has the larger annualised heating proxy despite its lower intensity, because the proxy multiplies intensity by floor area.

### Evidence
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Civic Offices (line 2), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Civic Offices 2025: E1, 40,862 m², heat 83.13, elec 201.44; locator values: 3,396,858.06; … top 3 by heating intensity: Coolock Swimming Pool 1092.73 kWh/m²/yr (782 m²)
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Coolock Swimming Pool (line 33), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Coolock Swimming Pool 2025: D1, 782 m², heat 1092.73, elec 403.72; locator values: 854,514.86
- SRC_965feae5515b | Analysis.md, paragraph 2, sentence 1 | For an annualised energy proxy, multiply the listed floor area in m² by the listed…

## b7a8ef8c-d345-4244-a4ec-52efaa54875c

There are 2,231 OsmRoad node records tagged highway=street_lamp in this extract. That is a snapshot count of mapped OSM records, not a verified count of every working object on the ground.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label OsmRoad, osm_type=node, properties_json osm_highway=street_lamp | 2231 OsmRoad node records tagged highway=street_lamp
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label OsmRoad, grouped by properties_json.osm_type | 20666 OsmRoad records: way 15298, node 5277, relation 91
- SRC_37c01579003b | SourceGuide.md, paragraph 2 | Exact label membership matters: Building, OsmBuilding and OsmFeature are different ...
- SRC_37c01579003b | SourceGuide.md, paragraph 1 | It is not a new municipal survey.
- SRC_fe6123dfaea6 | Attribution.md, paragraph 6 | Challenge adaptation: the supplied SQLite file is a projection of the Helsinki graph, ...

## b8a01e53-6f3e-44ad-a93b-2a4d2cc118ac

For the 'Detached' group in the 2024 gas samples, the mean is 16,615.5 kWh in Scotland and 15,295.8 kWh in England and Wales. Scotland is therefore 8.63% higher than England and Wales (1,319.6 kWh), with England and Wales as the baseline. The two come from separate geographic workbooks with different population bases, so this compares matched sample means, not all homes.

### Evidence
- SRC_86a14458ffab | Consumption_headline_Scotland_2024.xlsx, sheet Table_3, cells K21, B21 | Scotland 2024 Detached mean gas 16,615.5 kWh; locator values: Scotland minus England and Wales = 1,319.6 kWh; Scotland is 8.63% higher than England and Wales (baseline England and Wales)
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cells O27, B27 | England and Wales 2024 Detached mean gas 15,295.8 kWh
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Cover sheet, cell A20 | England and Wales population base: The HM Revenue & Customs (HMRC) Council Tax Database (formerly the Valuatio
- SRC_86a14458ffab | Consumption_headline_Scotland_2024.xlsx, sheet Cover sheet, cell A20 | Scotland population base: Ordnance Survey (OS) data is used as the population of all domestic propert
- SRC_68eec9486ea6 | SourceGuide.txt, line 1 | Frozen NEED headline consumption tables England/Wales and Scotland are separate geograph
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## b97306eb-848e-4d28-8ead-6160374d8654

On the model without stairs the route from the Williams St entrance (vic:rail:FGS_EN1) to platform 1 (stop 10920) takes 330 seconds (5 minutes 30 seconds); adding the 30-second boarding buffer gives a total time budget of 360 seconds (6 minutes). The latest start at the entrance for the 08:57:30 departure is therefore 08:51:30.

### Evidence
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:FGS_EN1_vic:rail:FGS_DP1_escalator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN1 -> 10920 legs total 90 s
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:FGS_EN1_26168_walkway_1, vic:rail:FGS_LII_26168_walkway_1, vic:rail:FGS_LII_vic:rail:FGS_DP1_elevator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_elevator_1 | vic:rail:FGS_EN1 -> 10920 legs total 330 s
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native traversal secon
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## b9f0f184-8568-4b98-96f7-ae0bb4133841

173 DCC records meet the Poor-and-tall screening rule (Condition "Poor (Low Vitality/Extensive Defects)", Height 15 to 20m, 20 to 25m or Over 25m, excluding Species "Suitable Planting Location"). All 173 of those records have nonblank Street text.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Condition = "Poor (Low Vitality/Extensive Defects)" AND Height in 15 to 20m, 20 to 25m, Over 25m AND Species != "Suitable Planting Location" | 173 records meet the Poor-and-tall screen
- SRC_a9426f7d7b10 | DCC.json, Condition = "Poor (Low Vitality/Extensive Defects)" AND Height in 15 to 20m, 20 to 25m, Over 25m AND Species != "Suitable Planting Location" AND Street non-null and non-empty after trimming spaces | 173 records (0 null or blank)
- SRC_36c9e32d5795 | Analysis.md, paragraph 2 | This is an organiser-defined inspection screen, not a diagnosis.

## b9fe0353-11c1-47a9-a134-234665887141

No. Room 23-2's modelled horizontal footprint is 18.50 m², but its AR_Ruum.120_Pindala label '18-5' is not a valid decimal-comma value and must remain invalid; the geometric area is a separately computed value that can be reported alongside the label, not presented as corrected source data.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #166579 AR_Ruum of IfcSpace #166558 '23-2', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 23-2: area label '18-5', flat '23'
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSpace #166558 Name='23-2' (GlobalId 2$Nm$_rsyq2v3HsQH8FXRG), Body representation (IfcFacetedBrep), world coordinates | footprint 18.50 m², Z 17.65-20.65 m

## bacc0272-b174-4cc6-ad62-08abaa7fda46

For January 2024, GRDF gives raw network consumption of 40,429 GWh and climate-corrected consumption of 40,524 GWh on the GRDF-France perimeter. The published climate correction is +94 GWh, i.e. 0.23% of the raw figure (corrected minus raw is +95 GWh, 0.23%).

### Evidence
- SRC_2c622d61f6e8 | records.csv, dataset correction_climatique_grdf, mois_annee=2024-01-01, columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf, version | January 2024: raw 40429, corrected 40524, correction 94 GWh; locator values: Adjustment as % of raw: published correction +94 / 40,429 = 0.23%; using corrected minus raw (+95) = 0.23%
- SRC_caab194617f5 | correction_climatique_definitions_v2_pdf.pdf, page 5 | definition of the correction column
- SRC_dc100a94ccc0 | SourceGuide.txt, line 4 | Keep the publisher's column names, reference periods and provisional/final version field

## bb5eeaf3-55f9-4b62-b936-75e6a5038536

Within the €9,000 budget, the subset that maximises the saving is MT_200 alone, saving 1,120.99 kWh for €6,000. The savings use each client's energy on the rows labelled 2012-01-16 (sum of kW values / 4): MT_125 854.14 kWh x 8% = 68.33 kWh (€4,000); MT_162 9,392.10 kWh x 10% = 939.21 kWh (€5,000); MT_200 18,683.09 kWh x 6% = 1,120.99 kWh (€6,000). The next best affordable option, MT_125 and MT_162, saves only 1,007.54 kWh for €9,000, and every combination that would save more exceeds the budget.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_200, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_200 2012-01-16: energy 18,683.09 kWh (sum of kW values / 4); locator values: 1,120.99; MT_125 + MT_162: cost €9,000, saving 1,007.54 kWh; MT_162: cost €5,000, saving 939.21 kWh
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_125, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_125 2012-01-16: energy 854.14 kWh (sum of kW values / 4); locator values: 68.33
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: energy 9,392.10 kWh (sum of kW values / 4); locator values: 939.21
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## bc3e5a83-1ea9-47b2-991e-bcc8f35baec7

The index sends Tombstone Gas Works to sheet 1, Pioneer Livery to sheet 2 and City Hall to sheet 3. Tombstone Gas Works and Pioneer Livery can be inspected on the supplied detail sheets 1 and 2, but City Hall cannot, because sheet 3 is not supplied.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, INDEX, entry 'Tombstone Gas Works' | Tombstone Gas Works: sheet 1
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, INDEX, entry 'Pioneer Livery' | Pioneer Livery: sheet 2
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, INDEX, entry 'City Hall' | City Hall: sheet 3
- SRC_6bc0da1d4d44 | Analysis.md, sentence 2 | only sheets 1 and 2 supplied
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## bc6e84f3-a200-4941-ac1c-dbe9ed99f502

The actual 2024 England and Wales gas-sample total is 18,942,019 dwellings, the 'All dwellings' column. 'All houses' (16,492,207) is the sum of 'Detached', 'Semi detached', 'End terrace', 'Mid terrace' and 'Bungalow'; 'All flats' (2,449,812) is the sum of 'Converted flat' and 'Purpose built flat'. Together they make 18,942,019, which equals the total (the 'Unknown' column shows [no data]); adding every column including the subtotals counts those dwellings twice and gives 37,884,038 instead of 18,942,019.

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cell L27 | 2024 gas sample, All dwellings: 18,942,…; locator values: 'All houses' = 16,492,207 = sum of Detached 3,252,382 + Semi detached 5,510,457 + End terrace 1,939,554 + Mid terrace 3,945,659 + Bungalow 1,844,155 = 16,492,207 (matches); 'All flats' = 2,449,812 = sum of Converted flat 447,173 + Purpose built flat 2,002,639 = 2,449,812 (matches)
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cells B27, C27, D27, E27, F27, G27 | 2024 All houses 16,492,207 = Detached 3,252,382 + Semi detached 5,510,457 + End terrace 1,939,554 + Mid terrace 3,945,659 + Bungalow 1,844,155
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cells H27, I27, J27 | 2024 All flats 2,449,812 = Converted flat 447,173 + Purpose built flat 2,002,639
- SRC_68eec9486ea6 | SourceGuide.txt, line 4 | Retain sample definitions, consumption-year notes, nested subtotals, suppression markers
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## bd0240c9-3ad6-43ff-9f1a-4c7002ef6984

No. The 20 is the example ('Näide') value for requirement 120_Pindala in the workbook's AR_Ruum sheet (cell F12), not a recorded area; corridor 119's recorded AR_Ruum.120_Pindala label in the IFC is '63,8' (63.80 m²), and its modelled horizontal footprint is 63.84 m². The IFC export should answer this inventory question; the requirements workbook only specifies what the model must contain.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSpace #7627 Name='119' (GlobalId 2yu9t5gFecDw4PK0F5sh2s), Body representation (IfcFacetedBrep), world coordinates | footprint 63.84 m², Z 14.30-17.30 m
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, cell F12 (column F header 'Näide') | 120_Pindala example value 20
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 119: area label '63,8', flat '-'; locator values: 63.80

## bdc783c6-9203-4428-ba01-614ebe7c1070

The tabulated Y1 is larger than Y2 in 100 of the 768 supplied configurations, which is 13.02% of the sample table (in 1 configuration the two are equal and in 667 Y1 is smaller).

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 59, 67, 68, 103, 107, 115, 116, 156, 164, 165, 205, 210 and 88 more, columns I:J | Y1 > Y2 in 100 of 768 rows; locator values: 13.02
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## be0c72a6-b65e-4aec-a8ff-9b5ef952b983

In the register, kategorie = 'Strassenbaum' gives 23,264 records, while an exact status = 'Strassenbaum' match gives 23,257 records, a difference of 7. The difference is the 7 records whose status is 'Strassenbaum (A)': they sit inside kategorie 'Strassenbaum' but fail an exact status match, because kategorie and status are separate codings, so you must state which field and which exact values define a street tree.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.kategorie='Strassenbaum' | 23,264 records with kategorie Strassenbaum
- SRC_6d18ee871a91 | register.geojson, properties.status='Strassenbaum' | 23,257 records with status exactly Strassenbaum
- SRC_6d18ee871a91 | register.geojson, properties.kategorie='Strassenbaum' cross-tabulated with properties.status | status values inside kategorie Strassenbaum: Strassenbaum 23257, Strassenbaum (A) 7

## be1abd2b-7e8a-4f34-8381-76c377303cd5

The markers of CG81TDJ17AXG and F4MYKX9KMHRT are 360.38 m apart (straight line in EPSG:2154). Their supplied geometries do not overlap (overlap 0.00 m²); the shortest gap between them is 242.06 m.

### Evidence
- SRC_19befa46a111 | Buildings.geojson, feature id=CG81TDJ17AXG and id=F4MYKX9KMHRT, geometry | geometry gap 242.06 m, overlap 0.00 m²
- SRC_c49f7085fa41 | Records.json, [rnb_id=CG81TDJ17AXG].point and [rnb_id=F4MYKX9KMHRT].point | marker distance 360.38 m

## be4f604e-7c6a-44d9-ab57-cfe0c00a2139

certificates-2022.csv lists 22 buildings, certificates-2023.csv lists 22 buildings and certificates-2025.csv lists 42 buildings, and 22 buildings appear in all 3. No, the 20 extra 2025 entries cannot be called newly built council properties: the files hold no construction, acquisition or opening dates, 19 of the 20 carry a Previous Rating (an earlier certificate rating) and the metadata describes the certificates as "for all Council buildings regularly visited by the public".

### Evidence
- SRC_7001d790487c | certificates-2022.csv, data rows (lines 2-23), column Building | 22 buildings listed
- SRC_132890ec7ad3 | certificates-2023.csv, data rows (lines 2-23), column Building | 22 buildings listed
- SRC_cbb06cd08102 | certificates-2025.csv, data rows (lines 2-43), column Building | 42 buildings listed
- SRC_cbb06cd08102 | certificates-2025.csv, column Building, exact names matched across all 3 files | 22 names in all 3 files; 20 2025 names not in earlier files
- SRC_cbb06cd08102 | certificates-2025.csv, column Previous Rating, the 20 2025 rows not in earlier files | 19 of 20 have a Previous Rating; 1 blank
- SRC_85d53be174a0 | certificate-metadata.json, result.notes | Annual Dublin City Council Display Energy Certs 2022 and 2023 for all Council buildings
- SRC_965feae5515b | Analysis.md, paragraph 1, sentence 2 | Building names are exact unique strings within each supplied certificate snapshot.

## be6ebdd8-6ead-40ef-a2de-415c6f01b082

The cost cannot be determined from these files: neither seremban_a.zip nor seremban_b.zip contains fare_attributes.txt, fare_rules.txt or any other fare file. No, a missing fare file does not mean the journey is free; GTFS fare files are optional, so the feed is simply silent on price.

### Evidence
- SRC_625739440a7f | seremban_a.zip, archive member list | 7 members; fare files: none
- SRC_e4d02c4824ef | seremban_b.zip, archive member list | 7 members; fare files: none
- SRC_fba9b1d4b960 | SourceGuide.md, paragraph 'Seremban' | feeds are historical scheduled snapshots

## befcb93c-26b2-4cb2-8604-9507f2a926ec

No: instant is only a record index (Readme: 'record index') numbered separately in each file, so instant 2 is the date 2 January 2011 in day.csv but 1 January 2011 hour 1 in hour.csv. Join the hourly rows to the daily rows on the date (dteday) instead.

### Evidence
- SRC_7824dbf4af25 | day.csv, instant=2 | dteday 2011-01-02
- SRC_9653e8986c3b | hour.csv, instant=2 | dteday 2011-01-01, hr 1
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field instant | instant: record index

## bf42399c-4af5-4083-ab2a-ea48d71b9925

Leaving at or after 07:12 on Tuesday 3 November 2026, the earliest scheduled arrival at KLIA2 is 08:45: take the 07:30 N50 from Terminal One (T1_T10), arriving Nilai Sentral at 08:15, then the 08:25 N57 from Nilai Sentral (NS_NS), arriving KLIA2 at 08:45. Equally, you can take the 07:30 N52 from Terminal One (T1_T1), arriving Nilai Sentral at 08:15 and connect to the same 08:25 N57.

### Evidence
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705007_T4, stop_sequence 1 (T1_T10) to 46 (NS_NS512) | N50 dep 07:30 TERMINAL ONE, arr 08:15 NILAI SENTRAL
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705003_T12, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 08:25 NILAI SENTRAL, arr 08:45 KLIA2
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705016_T2, stop_sequence 1 (T1_T1) to 46 (NS_57R) | N52 dep 07:30 TERMINAL ONE, arr 08:15 NILAI SENTRAL

## bf4885d2-a29b-44d3-841f-c0b69a775fc2

It is shared, not exclusive: the linked OSM object osm:relation/4126 ("Trooli") is pointed to by 3 CityGML Building records. This building's own link is a 1:n match that is not the primary one (Jaccard overlap 0.21).

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table edges, relationship_type=ENRICHED_BY, start BID_d3926519-85df-4b0f-9382-b717628195bb -> end osm:relation/4126 | match_type=1:n, is_primary=False, jaccard=0.2098; locator values: 4126
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table edges, relationship_type=ENRICHED_BY, end_node_id of osm:relation/4126 | 3 ENRICHED_BY edges from 3 distinct Building records; locator values: 0.21; 4126
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: osm_match_type, osm_match_count, osm_shared, osm_best_jaccard | osm_match_type=1:n, osm_shared=True; locator values: 0.21
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Use outgoing edge endpoints to follow graph relationships; use distinct endpoints when ...; The schema does not make every join one-to-one.

## bfd1e592-4607-42fb-8fe7-86e550aea120

For the 50 spaces aggregated by 1.korrus, the valid decimal-comma AR_Ruum.120_Pindala labels (48 entries) sum to 861.40 m²; 108 (TUALETTRUUM) with '0.000' and 109 (WC) with '0.000' are not valid and excluded, adding nothing either way. This is an indicative worksheet figure from custom area labels, not a certified net floor area, since the export has no typed NetFloorArea quantity.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcBuildingStorey #7340 '1.korrus' aggregated IfcSpace, AR_Ruum.120_Pindala | 50 spaces, 48 valid labels, sum 861.40 m²; locator values: … (2), left unrepaired and excluded: 108 (TUALETTRUUM) = '0.000'; 109 (WC) = '0.000' [E2, E3]
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #73028 AR_Ruum of IfcSpace #73007 '108', property 120_Pindala | 108 label '0.000'
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #73768 AR_Ruum of IfcSpace #73747 '109', property 120_Pindala | 109 label '0.000'

## bfdf71bf-e4e9-48f4-bc0d-b2baa5e75dd7

Address 59 Rue de la Drève (address ID 59350_9427_00059) is linked to 2 RNB buildings here: 9WPKDNWAN51G and SDDFJ7GK1S2X. No, the shared address is not enough to merge them: each RNB ID is a separate building record with its own shape, and SourceGuide.txt describes addresses only as known links, so one address can serve several buildings. The markers of 9WPKDNWAN51G and SDDFJ7GK1S2X are 23.79 m apart (straight line in EPSG:2154). Their supplied geometries do not overlap (overlap 0.00 m²); the shortest gap between them is 16.64 m.

### Evidence
- SRC_c49f7085fa41 | Records.json, addresses[id=59350_9427_00059] in [rnb_id=9WPKDNWAN51G], [rnb_id=SDDFJ7GK1S2X] | 59350_9427_00059 (59 Rue de la Drève) linked to 9WPKDNWAN51G, SDDFJ7GK1S2X
- SRC_19befa46a111 | Buildings.geojson, feature id=9WPKDNWAN51G and id=SDDFJ7GK1S2X, geometry | geometry gap 16.64 m, overlap 0.00 m²
- SRC_c49f7085fa41 | Records.json, [rnb_id=9WPKDNWAN51G].point and [rnb_id=SDDFJ7GK1S2X].point | marker distance 23.79 m
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 3 | "addresses contains known links, with id, optional ban_id, source, street fields, postal code and commune INSEE code."

## bfeed801-877e-4950-bc4e-49009bb9be09

trips.txt contains 36,042 distinct trip IDs, but only 2,746 are active on Wednesday 4 November 2026 (services T5, T5+WD04_1, T5+WD07). No, the full-file count cannot stand in for that day: it pools every weekday pattern and service window of the snapshot and is 13.1 times the one-day count.

### Evidence
- SRC_dd4d119167a0 | calendar.txt, service_id T5, T5+WD04_1, T5+WD07: wednesday=1, window covers 20261104 | services active on 20261104; locator values: 2,746; … count (36,042) cannot stand in for one day: it is 13.1 times the 2,746 trips of Wednesday 4 November 2026, because it pools every weekday pattern and service window of the snapshot
- SRC_26d049dc8687 | trips.txt, all data rows, column trip_id | 36,042 rows; 36,042 distinct trip_id
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 1 | Apply weekday/service windows, then calendar-date additions/removals.

## c13d0d1b-150b-42cb-9cbe-e496116e36f3

Among records with a positive crown diameter, the closest park-street pair is park tree 00008100_00229d31 and street tree 00008100_0015058f, with a planar centre-to-centre distance of 6.72 m in the projected CRS. The positive-crown filter removes 1 park and 0 street records, so 837 park and 395 street records were compared.

### Evidence
- SRC_3b4b65dd8e3d | strassenbaeume.gml, wfs:member gml:id=strassenbaeume.00008100_0015058f, gml:pos and kronedurch | street 00008100_0015058f kronedurch 6.0; locator values: 6.72; Next closest pair: park 00008100_00229cb7 / street 00008100_0015058d at 7.63 m
- SRC_05a9394d05c7 | anlagenbaeume.gml, gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres); locator values: 6.72
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, gml:pos and kronedurch | 837 of 838 anlagenbaeume records compared; 1 without kronedurch > 0 removed (00008100_00229f65)
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, gml:pos and kronedurch | 395 of 395 strassenbaeume records compared; 0 without kronedurch > 0 removed
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_00229d31, gml:pos and kronedurch | park 00008100_00229d31 kronedurch 3.5

## c14dc2ce-17ad-44b0-94ef-83719e204a98

In Table 2 (PDF page 15), the old SARAH and ERA5 solar-radiation range 2005-2020 covers 16 calendar years and the new range 2005-2023 covers 19 calendar years, counting both end years. The new range is 3 years longer, so it is 3 / 16 = 18.75% longer than the old range.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 15 (printed p. 13), Table 2, row Solar radiation (satellite) | CMSAF SARAH-2 2005-2020 -> CMSAF SARAH-3 2005-2023; locator values: 18.75
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 15 (printed p. 13), Table 2, row Solar radiation (reanalysis) | ECMWF ERA5 2005-2020 -> ECMWF ERA5 2005-2023; locator values: 18.75
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'For SARAH-3, the higher number of SID ...' | ...out of almost 166536 included in the 19 years temporal range, which amounts to 0.7...

## c179c7e1-a7fd-4925-a2ef-73b5065b96c4

Under Analysis.md's Excel 1900-system convention (1899-12-30 plus the serial number of days, an explicit analysis assumption rather than a publisher data dictionary), Valid Until 46173 is 31 May 2026 (2026-05-31). No, the certificate year is not itself the expiry date: 2025 labels the snapshot (certificates-2025.csv), while its Valid Until value converts to 31 May 2026.

### Evidence
- SRC_cbb06cd08102 | certificates-2025.csv, column Valid Until (all rows) | Valid Until = 46173 = 2026-05-31 (1899-12-30 + 46173 days)
- SRC_965feae5515b | Analysis.md, paragraph 3, sentence 1 | For this exercise only, interpret numeric Valid Until values using Excel's 1900-system…; locator values: 1899
- SRC_965feae5515b | Analysis.md, paragraph 3, sentence 2 | This is an explicit analysis assumption; it is not a newly recovered publisher data…

## c1c9e15a-af5b-4305-8df0-86bf5af010a1

The hand-lettered sizes of the two company mains on Fremont Street (sheet 2) cannot be read reliably from this scan, so check them on the image. Either way this is not necessarily inconsistent with the 7-inch supply note, which describes the Huachuca supply pipes from the reservoir to the town limits, not the distribution mains inside town, which belong to two different companies.

### Evidence
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, pipe label on the north side of Fremont Street, pixels (2499, 2689, 3081, 2745) | company main, size lettered on the pipe line
- SRC_cd7894632d0a | tombstone-2.jpg, sheet 2, pipe label on the south side of Fremont Street, pixels (2520, 2844, 2900, 2899) | 'C.W.Co.' main, size lettered on the pipe line
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## c249ed1f-b670-43f2-8f39-99509c9e9d5c

Workbook cell I32 (Y1 for worksheet row 32) contains 6.366, while the data.csv record with the same eight feature values contains Y1 = 6.370. They are 0.004 apart (the workbook value is lower), the CSV value being the workbook value rounded to two decimals; both should be kept as reported by their own files rather than one silently replacing the other.

### Evidence
- SRC_a08b15340994 | data.csv, line 32 (record matched on X1..X8), column Y1 | Y1 = 6.37; locator values: 0.004
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, cell I32 | Y1 stored value 6.366
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 1 | match on eight-feature tuple; do not overwrite
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## c27d5b4e-15a5-4f89-a257-460146c89d4e

67 stops (15.55%) had a digital information display (NCS8), and none of those displays offered audible announcements (NCS9).

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 15, section 'Non-critical Requirements' | Sixty-seven bus stops (15.55%) are equipped with bus information displays (NCS8) like…; None of these stops have an audible announcement system (NCS9) for the visually impai…
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement NCS.8 | NCS.8 (non-critical, stop itself): Digital display information panel
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement NCS.9 | NCS.9 (non-critical, stop itself): Digital display with audible information available

## c2c73306-bc32-4e93-b46f-b7e36c191a17

No, 2022 is the wrong year for the slide: 2022 comes from the TIFF creation_time (2022-10-21), which records when the file was produced, while the file's reference period is 2021-01-01 to 2021-12-31 (ESA WorldCover 2021 v200), so the slide should say 2021.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, TIFF tags creation_time, time_start, time_end | created 2022-10-21; reference 2021-01-01 to 2021-12-31
- SRC_a062e48f5968 | ethekwini_north_2021.tif, TIFF tags creation_time, time_start, time_end | created 2022-10-21; reference 2021-01-01 to 2021-12-31
- SRC_c0bd49744fb1 | ProductNotes.txt, section 1 (Product editions and spatial grid) | A TIFF's creation timestamp records file production, rather than changing its reference...

## c3724348-95af-4eba-95ba-0859f965c6fe

The x and y values are projected NAD83(2011) / Washington North (ftUS) (EPSG:6597) grid coordinates in US survey feet, and the z values are elevations in the NAVD88 height (ftUS) vertical system (EPSG:6360, datum North American Vertical Datum 1988), also in US survey feet; all three are stored in steps of 0.01 ft, and 1 US survey foot = 1200/3937 m. No, the raw x/y values cannot go straight onto a longitude/latitude map: they are planar distances in feet, not degrees, and must first be reprojected from the declared coordinate system (the tile lies at roughly longitude -122.3573 to -122.3387 and latitude 47.5943 to 47.6069).

### Evidence
- SRC_43a81f2c544c | Survey.laz, public header block (scale factors, min/max X Y Z) and WKT VLR units | scale 0.01; X/Y/Z in US survey foot; locator values: 6597; Reprojected with pyproj to NAD83 geographic degrees, the extent corners span longitude -122.35731 to -122.33872, latitude 47.59429 to 47.60687
- SRC_739c09237a6c | CatalogueItem.json, boundingBox and moreInfo | lon -122.3573..-122.3387, lat 47.5943..47.6069
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, spref/horizsys/planar/planci/plandu and vertdef/altsys/altunits | planar U.S. feet; elevation U.S. feet; locator values: 0.01
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 'USGS minimum classification definitions' | Original data units remain valid despite later retirement of the unit for new work.

## c402917d-9505-4a3a-83ed-84ac954bbc67

There is no single 'green' class: within the City of Cape Town boundary in the 2021 v200 map, the natural vegetation classes (Tree cover 320.0 km², Shrubland 405.8 km², Grassland 701.4 km² and Herbaceous wetland 2.6 km²) total 1,429.8 km², 58.46% of the 2,445.7 km² valid mapped area including water. Counting Cropland (farms, 438.0 km²) as well gives 1,867.9 km², 76.37%, so the figure should say whether farms are included.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10, 20, 30, 40, 90 | natural 1,429.8 km² (58.46%) + cropland 438.0 km² = 1,867.9 km² (76.37%); locator values: 2.6; 320.0; 405.8; 701.4; 2,445.7
- SRC_c0bd49744fb1 | ProductNotes.txt, section 2 (Classification values) | Cropland describes annual cultivated crops; perennial woody crops can fall in the tree...
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## c40b8c03-8bb6-4e5a-bc52-ae6deffd25e3

The data are on worksheet Φύλλο1 (sheets Φύλλο2 and Φύλλο3 are empty): it has 768 nonempty samples in rows 2 to 769 and 10 data columns (X1, X2, X3, X4, X5, X6, X7, X8, Y1 and Y2). The formatted sheet extent A1:L1297 would imply 1,296 sample rows, but rows 770 to 1297 and columns K:L are blank, so the sample count is 768, matching the metadata's num_instances = 768.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, header A1:J1 and data A2:J769 | 768 samples x 10 columns; locator values: 1297; … extent, not observations, so the sample count is 768, not 1296
- SRC_584fe4da9221 | Metadata.json, data.has_missing_values; data.num_instances | has_missing_values = no, num_instances = 768
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## c487c2b9-d057-43a2-b573-9a5d10ecdbd8

110 DCC rows have the exact ID string "0.00E+00". No, it should be kept as the literal text, not turned into the number zero, and the rows are not one confirmed tree: they cover 10 different BuildingNumber values (the other 100 rows have none) and 39 different Species labels, and Analysis.md says to preserve literal IDs.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, ID = "0.00E+00" (exact string) | 110 records; 10 distinct non-null BuildingNumber values (100 rows null); 39 distinct Species labels
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | Preserve literal IDs, JSON nulls and source categories.; They are complete selected historic inventory resources, not an asserted current census of all living trees.

## c55d7801-50a3-4aa7-b6ff-13dff7112ce8

Ranked by share, the Inspection corridor has the highest share of raw DSM-DTM differences >= 6 m: 29.02% of its selected raster support, a qualifying area of 3,752.50 m² (exactly 3,752.5 m²). The next highest is the North quay study at 24.17%, while the largest qualifying area belongs to the North quay study (19,654.38 m²), so ranking by area would give a different answer.

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=d9e2f1c3-2f61-4fbe-9292-aea76f51db9c (properties.name=Inspection corridor) | Inspection corridor polygon geometry, EPSG:27700; locator values: 29.02; 3,752.5; North quay study: 24.17% (314,470 of 1,300,914 px; >= 6 m area 19,654.38 m² (exactly 19,654.375 m²); support 81,307.13 m²)
- SRC_6341327af7f5 | surface.tif, band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | qualifying pixels
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 540-1278, cols 1321-3292 (pixels centred in Inspection corridor) | terrain values subtracted for Inspection corridor; locator values: 19,654.38

## c57af44e-18cd-4844-9038-d12e8f0d59b7

The published percent growth of maximum kVA for 1978/1979 is 4.23% (cell C2 stores 0.0423). It cannot be independently reconstructed from this workbook, because 1978/1979 is the first populated record and there is no preceding peak value to compare it with, so it can only be reported as published.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells C2 and A2 | 1978/1979 published kVA growth 4.23%; first row; locator values: 0.0423
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Maximum kVA' | definition of 'Maximum kVA'

## c63a9596-b88e-4245-a1f6-2d3b2584091d

No. pflanzjahr is the planting year, not a germination date, so years since planting understate biological age by the unknown age of the tree when it was planted; of the 2,032 known years for 'Uni Irchel, Winterthurerstr. 190', 52.85% are round decades, so many are approximate. The 13 missing planting years must stay null, as the reading guide says to use native nulls without filling them; filling them with zero would invent values.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr; locator values: Among the 2,032 known years, 1,074 (52.85%) are round decades, suggesting many are approximate
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Use native nulls without filling them. ...' | Use native nulls without filling them; do not invent missing field values

## c667a09c-d10d-4801-a2e3-090bb9ede5ae

For 2014/2015 through 2018/2019 combined (5 periods), total purchases of 55,408.33 GWh minus total sales of 51,016.78 GWh, divided by total purchases, give a loss of 7.93%. That is 0.01 percentage points higher than the simple average of the 5 reported loss percentages, 7.92% (7.9258% versus 7.9173% unrounded), because the pooled figure weights each period by its purchases.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells F38:F42 and D38:D42 | purchased and sold kWh, 2014/2015-2018/2019; locator values: 7.9258; 51,016.78; 55,408.33
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells H38:H42 | reported percent loss 2014/2015-2018/2019; locator values: 7.9173; Comparison: pooled loss 7.93% is 0.01 percentage points higher than the simple average 7.92%

## c68a97aa-1c55-4087-96de-99371ab0f789

125 of the 255 firms is 49.02%, slightly under half (an exact half would be 127.5 firms), and 255 - 125 = 130 firms were outside that information-recipient group.

### Evidence
- SRC_78771532494d | Kenya_Road_Safety_Report_Excerpt.pdf, excerpt p.24 (original p.25, printed p.22) | 125 of 255 firms received app information; locator values: 49.02; 127.5
- SRC_e8127c3e9140 | SourceGuide.txt, paragraph 2 | excerpt pages; PageMap maps original pages; printed labels differ

## c6ae47a0-ce41-492d-9cbf-1cfb0b135d6d

Room 3-1's modelled horizontal body footprint is 25.25 m², while its reported custom-area label AR_Ruum.120_Pindala is '25,2' (25.20 m²), a difference of 0.05 m²; the label is kept as the separate source value.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSpace #10599 Name='3-1' (GlobalId 2ca_7fVdg1tnEoP7lRg$Lz), Body representation (IfcFacetedBrep), world coordinates | footprint 25.25 m², Z 14.30-17.30 m; locator values: … label 120_Pindala '25,2' (valid, 25.20 m²); difference 0.05 m²
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'; locator values: 25.20

## c718ec3d-c8eb-4404-86c9-769685523323

For a hypothetical 41.2 m² wall, the Window_to_Wall_Ratio of 30% on CSV line 3 gives a glazed area of 12.36 m², and the Window_to_Wall_Ratio of 50% on CSV line 4 gives a glazed area of 20.60 m². The increase from line 3 to line 4 is 8.24 m².

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 4, column Window_to_Wall_Ratio | Window_to_Wall_Ratio = 50 (%); locator values: 20.60; Increase from line 3 to line 4 = 20.60 − 12.36 = 8.24 m² (66.67% relative)
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 3, column Window_to_Wall_Ratio | Window_to_Wall_Ratio = 30 (%); locator values: 12.36
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A21 and D21 | Window_to_Wall_Ratio unit %

## c7c8644a-ae35-4816-99fd-6caeb29b1b22

The publisher metadata dates the survey flights to June to September 2019 (temporal coverage 2019-06-07 to 2019-09-21); the packet gives no exact flight day for this tile. No, the LAZ header date of 22 November 2019 is the file creation date, which falls after the flying window, so it records when the file was written, not when the survey was flown.

### Evidence
- SRC_9610497c9efb | publisher_metadata.json, result.temporal_coverage-from / temporal_coverage-to | coverage ['2019-06-07'] to ['2019-09-21']
- SRC_9610497c9efb | publisher_metadata.json, result.notes | The aerial survey was carried out by Bluesky International Ltd. between June and Sept
- SRC_f0fbee606ae6 | survey.laz, LAS header File Creation Day of Year / Year | file creation date 2019-11-22

## c86fc038-81d4-468f-8a56-9febb3f4d6fc

No. matched=false with unmatched_reason=no_containing_building is enrichment match metadata: the matching step did not link this OSM object to a containing CityGML building, which is not evidence that the bicycle parking does not exist. The record still carries its OSM tags (amenity=bicycle_parking, bicycle_parking=stands and capacity=20), so it should be checked on the ground or in current OSM rather than deleted.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=osm:relation/14189463, properties_json (osm_* and other_tags) | tags amenity=bicycle_parking, bicycle_parking=stands, capacity=20, covered=no, fee=no
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Source identity, match metadata, reported heights, envelope coordinates and ...; Missing properties are not zero or negative observations.
- SRC_fe6123dfaea6 | Attribution.md, paragraph 5 | Source extract: finland-260704.osm.pbf, 4 July 2026, as identified by AuthentiCity.

## c885caff-f37f-4e74-9ae8-e54d6fe7294b

One complete closed LoD 2.2 solid for building 0503100000004563 (25 roof, wall and ground faces) encloses 582.1 m³ from the decoded coordinates, compared with the precomputed b3_volume_lod22 of 582.218 m³. The building appears on more than one page with identical decoded geometry, so it is counted once.

### Evidence
- SRC_535ab8cab643 | 3dbag_page_a.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid (25 faces), decoded vertices | closed-solid volume 582.1 m³
- SRC_a3f4365c0e45 | 3dbag_page_b.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), 0503100000004563-0 LoD 2.2 Solid (25 faces), decoded vertices | identical copy, volume 582.1 m³ (counted once)
- SRC_535ab8cab643 | 3dbag_page_a.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), attributes b3_volume_lod22 | b3_volume_lod22 = 582.218 m³ (precomputed)

## c8c2bd93-289e-4b8e-a207-670343edb75c

No. The supplied 2025 collision file holds 101,525 collisions, and the publisher says the statistics relate only to personal-injury collisions on public roads that are reported to the police and recorded using STATS19, covering Great Britain, so it excludes Northern Ireland and damage-only crashes. An accurate description is '101,525 reported personal-injury road collisions on public roads in Great Britain in 2025, as recorded by the police in STATS19'.

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, all rows (collision_index; police_force) | 101,525 collisions, 101,525 distinct IDs, 44 forces
- SRC_4c615a5c9e17 | Publisher.html, About this data | personal-injury collisions on public roads, GB, police-reported
- SRC_ec619d0d86cc | SourceGuide.md, paragraph 3 | source population and limits

## c937a180-04c7-4688-99ae-5893afa8fe8e

Yes, projected coordinates are still available: outremont.csv has 0 rows with complete Latitude/Longitude pairs and 7,679 of 7,683 rows with complete Coord_X/Coord_Y pairs. The Coord_X/Coord_Y values are NAD83 MTM zone 8 projected coordinates written with a decimal comma, so parse the comma and reproject them (NAD83 / MTM zone 8 = EPSG:32188) to WGS 84 before mapping.

### Evidence
- SRC_18ad7d6486a3 | outremont.csv, columns Latitude/Longitude, Coord_X/Coord_Y, Coord X/Coord Y | complete Latitude/Longitude pairs 0; complete Coord_X/Coord_Y pairs 7,679; complete Coor; locator values: 7,683; Reprojected from NAD83 / MTM zone 8 (EPSG:32188) to WGS 84, the median point is latitude 45.51729, longitude -73.61177, so the projected pairs can be mapped after reprojection
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, Dictionnaire des données, field Coord_X | Coord_X: Coordonnée x du point central de l’emplacement
- SRC_38ac8a9325e9 | dictionary.pdf, page 3, Dictionnaire des données, field Longitude | Longitude: Position géographique longitude (WGS 84)
- SRC_38ac8a9325e9 | dictionary.pdf, page 3, Dictionnaire des données, field Latitude | Latitude: Position géographique latitude (WGS 84)
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, fields Coord_X and Coord_Y, Projection | Projection : Québec Modified Transverse Mercator (NAD83) – Québec MTM Zone 8.

## cb6085a2-4b85-4a7a-aef3-980c635972e8

In the mapped part of eThekwini (ethekwini_north_2021.tif, 2021 v200), Tree cover covers 949.8 km² (12,757,918 cells), which is 46.46% of the 2,044.2 km² valid mapped area including water. These figures cover only the 79.98% of the eThekwini boundary inside ethekwini_north_2021.tif, not the whole municipality.

### Evidence
- SRC_a062e48f5968 | ethekwini_north_2021.tif, band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 10 | Tree cover (10): 12,757,918 cells, 949.79 km²; locator values: 46.46; 2,044.2
- SRC_5150452c4fae | municipalities.geojson, features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²; locator values: 79.98; 2,044.2
- SRC_a062e48f5968 | ethekwini_north_2021.tif, raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011; locator values: All eThekwini statistics from ethekwini_north_2021.tif describe only the mapped part (about 80% of the municipality), not the whole municipality
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 3 | The eThekwini case supplies the northern WorldCover tile only.
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## cba0c12d-9d72-4340-bbbb-0791999a7ef0

No. The selected record (trip 02-ALM--73-T5-2212 to trip 02-BEG--73-T5-3613 at stop 11214, Flinders Street Station) is a trip-specific transfer_type 4 in-seat continuation for that one trip pair, not a walking transfer, and its blank min_transfer_time is an empty field, not zero seconds (the reading guide says empty numeric fields are not zero). Stop 11214 (Flinders Street Station) appears in 988 separate transfer records in transfers.txt, each covering only its own trips, so this record sets no rule for every connection there.

### Evidence
- SRC_98d8b66003b6 | transfers.txt, from_trip_id=02-ALM--73-T5-2212, to_trip_id=02-BEG--73-T5-3613 | transfer_type=4; min_transfer_time blank; locator values: 11214
- SRC_98d8b66003b6 | transfers.txt, rows with from_stop_id or to_stop_id=11214 | 988 records; 988 blank min_transfer_time; locator values: 11214
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 8 | Empty numeric fields are not zero.
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 7 | A trip-specific type 4 transfer permits an in-seat continuation.

## cc0f0c5f-c5de-4013-9484-06776912fa48

The mean of the 96 reported MT_162 power values on the rows labelled 2012-01-16 is 391.34 kW. Your colleague's 9,392.10 kWh / 96 = 97.83 kWh is the average energy per quarter-hour, not power; mean power is the daily energy divided by 24 hours, 9,392.10 / 24 = 391.34 kW.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, rows timestamp 2012-01-16 00:00:00 to 2012-01-16 23:45:00 (lines 36481-36576) | MT_162 2012-01-16: mean 391.34 kW over 96 rows; energy 9,392.10 kWh; locator values: Daily kWh / 96 = 9,392.10 / 96 = 97.83 kWh: that is the average ENERGY per quarter-hour row, not power
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## cd09af7f-4610-459d-9c99-324121cba342

No. DHP is the diameter of the trunk at breast height (Diamètre à Hauteur de Poitrine), not the tree's height: the dictionary defines it as the trunk diameter measured 1.4 m above the highest ground level, so 1.4 m is only the point on the trunk where the diameter is taken. No field in the dictionary records the height of the tree.

### Evidence
- SRC_38ac8a9325e9 | dictionary.pdf, page 2, Dictionnaire des données, field DHP | DHP: Mesure du Diamètre du tronc d’un arbre à la Hauteur de la Poitrine qui équivaut

## cd0ab38e-7bf4-4b2b-87c2-1e4c4392ed4f

Within Historical weather (408,670 rows), the mean Energy_Use_Intensity is 266.23 kWh/(m2*year) for Renewable_Energy_Usage=No (160,446 rows), and 186.68 kWh/(m2*year) for Renewable_Energy_Usage=Yes (248,224 rows). Yes minus No is -79.55 kWh/(m2*year), an absolute difference of 79.55 with Yes lower. No, this comparison does not isolate a causal effect: the Renewable_Energy_Usage groups are unmatched simulation rows that also differ in other inputs (Building_Orientation averages 157.52 for No versus 101.72 for Yes; Roof_Insulation_U-Value averages 1.08 for No versus 0.73 for Yes; Wall_Insulation_U-Value averages 1.24 for No versus 0.89 for Yes), so the gap mixes the Renewable_Energy_Usage flag with those differences; isolating it would need otherwise-identical configurations.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, columns Renewable_Energy_Usage, Energy_Use_Intensity, filter Weather_File = Historical, lines 2-812,637 | No: n=160,446, mean 266.23; Yes: n=248,…; locator values: 408,670; Yes minus No = 186.68 − 266.23 = -79.55 kWh/(m2*year) (from unrounded means); absolute difference 79.55, Yes lower; … vs Yes 101.72; mean Roof_Insulation_U-Value No 1.08 vs Yes 0.73; mean Wall_Insulation_U-Value No 1.24 vs Yes 0.89; mean Domestic_Hot_Water_Usage No 1.96 vs Yes 1.44; mean Air_Change_Rate No 1.82 vs …
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, columns Building_Orientation, Roof_Insulation_U-Value, Wall_Insulation_U-Value, grouped by Renewable_Energy_Usage, filter Weather_File = Historical | group means Building 157.52/101.72; Roof 1.08/0.73; Wall 1.24/0.89
- SRC_63cc71defad6 | SourceNote.txt, sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus and constructio

## cd37a3a8-824a-4e72-8d72-7c329b68a6e6

The fire-department note lists 2,000 ft of hose and 4 independent hose carts, so an even split gives 500 ft per cart, which is 152.4 m (1 ft = 0.3048 m). This is a hypothetical drill split and does not describe how the hose was actually distributed historically.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, upper right notes block (Population, Water Facilities, Fire Department) | water facilities, fire department and street notes; locator values: … 2000 ft / 4 hose carts = 500.00 ft per cart = 152.400 m (x 0.3048 m/ft; 152.4 m rounded)
- SRC_6bc0da1d4d44 | Analysis.md, sentences 6, 9 | hose exercise is hypothetical; 1 ft = 0.3048 m
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## cd9a942f-200a-401b-b758-1199c1f0159f

No. 1,460 of the 1,462 date labels have exactly 96 rows, but 2011-01-01 has 95 rows and 2015-01-01 has 1 row, because the file starts at 2011-01-01 00:15:00 and ends at 2015-01-01 00:00:00. The clock-change days also have 96 rows, although the publisher says the March day had only 23 hours and the October day 25, so their rows are not 96 literal quarter-hour readings.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column timestamp, rows grouped by date label | 1460 of 1462 date labels have 96 rows; 2011-01-01 has 95; 2015-01-01 has 1
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column timestamp, lines 2 and 140257 | first 2011-01-01 00:15:00, last 2015-01-01 00:00:00
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## cdfaa432-cabe-4caa-b8ae-76bc16a9ef19

Within 100 metres of platform 1 (stop 10920), Flagstaff Station, there are 13 location records in total (WGS84 ellipsoidal distance, boundary included, counting the centre itself). 5 of them are stop/platform-coded (location_type 0 or blank), and collapsing those by parent_station leaves 1 station key (vic:rail:FGS).

### Evidence
- SRC_9d999a4195e2 | stops.txt, stop_lat/stop_lon of all rows within 100 m of stop_id=10920 | 13 records within 100 m; 5 stop/platform; 1 station keys
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 5 | Use WGS84 geodesic point distances for radius/nearest queries.
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 4 | Location types 0/blank,1,2,3 mean stop/platform,station,entrance,generic node.

## ce6bdea1-87d3-4dc1-a773-3396a8583816

12,985 cells have both teaching-grid values, and in 974 of them the maximum eligible Z minus the minimum class-2 Z is at least 30 US survey feet, compared at the source's 0.01-foot precision. Cells missing either value were left out rather than filled with zero, and the result is only a screening statistic, not a measured tree or building height.

### Evidence
- SRC_ab27302fdbf5 | eligible_max_elevation_ftUS.tif, band 1, all 452 x 452 cells (NaN = no value) | max eligible Z per cell: 202,361 cells with a value; 12,985 also have a class-2 value
- SRC_eef2ede17e57 | class2_min_elevation_ftUS.tif, band 1, all 452 x 452 cells (NaN = no value) | min class-2 Z per cell: 12,985 cells with a value; max minus min >= 30 ftUS in 974
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 'Teaching grids' | Subtraction uses only jointly valid cells.; Missing values are NaN.

## cea935a4-3a8d-44ad-b69e-ab35ab12b091

No, the supplied catalogue does not establish that unit: Metadata.json gives units = null for Y1 (Heating Load) and Y2 (Cooling Load) and for every other variable, and the SourceGuide says not to add an unprovided physical energy or area unit, so labels such as annual kWh per square metre are not supported.

### Evidence
- SRC_584fe4da9221 | Metadata.json, data.variables[*].units | units null for X1, X2, X3, X4, X5, X6, X7, X8, Y1, Y2
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | no compass legend or physical energy/area unit to be added; variable definitions; no compass legend or unit; simulation alternatives

## cee8c4bd-44aa-43ca-8532-9a12d44e760b

On Monday 28 December 2026, calendar_dates.txt removes service T5_2 (exception_type 2), so after exceptions only service UY remains, giving 1,992 active trip IDs. Using the ordinary Monday flags and ignoring exceptions would select services T5_2 and UY, giving 4,734 trip IDs, which is 2,742 more than the 1,992 trip IDs actually active.

### Evidence
- SRC_26d049dc8687 | trips.txt, service_id in ['UY'] | 1,992 trips active on 20261228; locator values: 2,742; 4,734
- SRC_a499bf6a5ce6 | calendar_dates.txt, service_id=T5_2, date=20261228 | exception_type=2
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 1 | Apply weekday/service windows, then calendar-date additions/removals.

## cefa5fad-9554-4632-8649-9349c1359585

Address 59 Rue de la Drève (address ID 59350_9427_00059) is linked to 2 RNB buildings here: 9WPKDNWAN51G and SDDFJ7GK1S2X. The markers of 9WPKDNWAN51G and SDDFJ7GK1S2X are 23.79 m apart (straight line in EPSG:2154). Their supplied geometries do not overlap (overlap 0.00 m²); the shortest gap between them is 16.64 m.

### Evidence
- SRC_c49f7085fa41 | Records.json, addresses[id=59350_9427_00059] in [rnb_id=9WPKDNWAN51G], [rnb_id=SDDFJ7GK1S2X] | 59350_9427_00059 (59 Rue de la Drève) linked to 9WPKDNWAN51G, SDDFJ7GK1S2X
- SRC_19befa46a111 | Buildings.geojson, feature id=9WPKDNWAN51G and id=SDDFJ7GK1S2X, geometry | geometry gap 16.64 m, overlap 0.00 m²
- SRC_c49f7085fa41 | Records.json, [rnb_id=9WPKDNWAN51G].point and [rnb_id=SDDFJ7GK1S2X].point | marker distance 23.79 m
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 3 | "addresses contains known links, with id, optional ban_id, source, street fields, postal code and commune INSEE code."

## cf900a74-9cb5-4fb4-86ef-812b8c1f32fc

The native GeoJSON coordinates use urn:ogc:def:crs:EPSG::25833 (ETRS89 / UTM zone 33N), a projected CRS in metres (easting, northing), not longitude and latitude. Transformed to WGS84 (EPSG:4326), park tree 00008100_0014f10e should be plotted at longitude 13.407758, latitude 52.521232.

### Evidence
- SRC_532eef0afda1 | anlagenbaeume.geojson, features[id=anlagenbaeume.00008100_0014f10e].geometry.coordinates | 00008100_0014f10e: [391969.38079996, 5820205.05289967]; locator values: 13.407758; 52.521232; 4326; 25833
- SRC_532eef0afda1 | anlagenbaeume.geojson, top-level crs.properties.name | crs = urn:ogc:def:crs:EPSG::25833

## d04f0ac0-82ea-4bff-9434-c49fe2572435

No. The recorded completion date (Valmistunut) for Lautatarhankatu 10 is 2002-05-23. The creation_date (2016-05-23) and integration_date (2016-10-28) are record processing dates, not the completion date, and they are where the 2016 date in the export comes from.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: valmistunut, creation_date, integration_date, rakennuksen_tila | valmistunut=2002-05-23, creation_date=2016-05-23, integration_date=2016-10-28, rakennuksen_tila=voimassa
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Source identity, match metadata, reported heights, envelope coordinates and ...

## d05d2011-49c7-4da1-8e38-6276bd84fdfb

Samburu, Mandera and West Pokot join the list. Under the most optimistic scenario 4 (vehicle only), 8 counties had a mean travel time of more than 2 hours (Marsabit, Tana River, Turkana, Isiolo, Garissa, Wajir, Lamu and Kitui); the most pragmatic scenario 7 (walking followed by motorcycle and then vehicle transport) adds Samburu, Mandera and West Pokot, giving 11 counties.

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 12, section 'Results' | 8 counties >2 h, vehicle only: Marsabit, Tana River, Turkana, Isiolo, Garissa, Wajir, Lamu, Kitui; pragmatic adds Samburu, Mandera, West Pokot

## d1fcb9ea-5f9e-4d45-bd19-5fbc4314e86d

No: the TIFFs are rectangular native-grid crops without a municipal mask, so the cape_town_2021.tif rectangle holds 89,202,834 valid cells (6,354.2 km²), while only 34,324,760 cells (2,445.7 km²) have their centres inside the City of Cape Town boundary. Counting the whole rectangle would overstate the municipal total by 54,878,074 cells (3,908.5 km²); select cells by the supplied boundary instead.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value all non-zero | 34,324,760 cells inside boundary vs 89,202,834 in the rectangle; locator values: 2,445.7; 3,908.5; 6,354.2; 54,878,074
- SRC_1c7414e9a264 | cape_town_2021.tif, TIFF tag DERIVATION | rectangular crop; municipal mask not applied to the stored crop
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## d223b33d-8094-4d71-b5e2-be018599dc4f

No: all 34 route records in routes.txt have route_type 400, including all 17 replacement-bus routes (route_short_name "Replacement Bus", route_id ending in -R), so keeping only route_type=400 lets 17 replacement-bus route records slip through. Replacement buses have to be removed by route_short_name or route_id, not by route_type.

### Evidence
- SRC_e461db035eba | routes.txt, column route_type, all rows | route_type 400: 34 rows
- SRC_e461db035eba | routes.txt, rows with route_short_name=Replacement Bus (route_id suffix -R) | 17 replacement-bus routes, route_type 400

## d27370df-bd30-4577-89ee-eb86fd0487f0

0 of the 1200 records with both pflanzjahr and standalter present disagree: 1200 have a stored age equal to 2026 minus the planting year. No, agreement does not tell us the actual date each tree was measured: the stored age simply matches a calculation from the planting year to 2026, and the schema has no survey or measurement date field (the only dates are the export timestamps).

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, pflanzjahr and standalter | standalter vs 2026 - pflanzjahr; locator values: 1200
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, pflanzjahr and standalter | standalter vs 2026 - pflanzjahr
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:element name=standalter, xsd:documentation | standalter = Standalter (age at site), no date field

## d28c224c-5098-4b3d-9107-6f960522aa9e

Both the Readme and the publisher metadata say windspeed values are divided by 67, so the stored windspeed of 0.1343 in the last hourly row (31 December 2012 hour 23) corresponds to 0.1343 x 67 = 8.9981 (9.00 to 2 decimals). No: neither the Readme ('Normalized wind speed. The values are divided to 67 (max)') nor the publisher metadata (whose units field is null) states a physical unit for windspeed, so metres per second is not established; only the normalisation is documented.

### Evidence
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field windspeed | windspeed: Normalized wind speed. The values are divided to 67 (max); locator values: 0.1343; 8.9981
- SRC_9653e8986c3b | hour.csv, instant=17379 (last row), windspeed | windspeed = 0.1343
- SRC_2b60cf6d4341 | publisher_metadata.json, data.variables[name=windspeed].description | windspeed: Normalized wind speed. The values are divided to 67 (max); locator values: 0.1343; 8.9981
- SRC_2b60cf6d4341 | publisher_metadata.json, data.variables[name=windspeed].units | units = null

## d2df0ea3-2a39-4e34-b892-ca54cdd0a6ff

No. The full 3D service reports 300,258 features (tree-parts-count.xml numberOfFeatures) against 150,129 inventory points, exactly 2.00 times as many, because the 3D processing splits every tree model into two parts, a trunk (Stamm) and a crown (Krone). So the 3D count is two part records per tree, not twice as many trees; the XML is a publisher hits count, not a tree census.

### Evidence
- SRC_48dbc4d94819 | tree-parts-count.xml, wfs:FeatureCollection@numberOfFeatures | service hits count numberOfFeatures=300258 (bauminventar_3d); locator values: 2.00
- SRC_3f651df50a11 | tree-parts-view.geojson, properties.baumteil (value counts) | Stamm 200
- SRC_2af3e1e5670c | inventory.geojson, FeatureCollection features (count) | 150,129 inventory records; locator values: 2.00
- SRC_9695810b87c3 | inventory-metadata.json, result.sszBemerkungen, sentence 'Diese Geometrie wird in den Stamm ...' | 3D processing splits a standard tree geometry into trunk (Stamm) and crown (Krone)
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Do not extrapolate a supplied view ...' | Supplied CAD and 3D views are bounded subsets; do not extrapolate a view to its full ser
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 2, sentence 'tree-parts-count.xml is an unchanged publisher hits ...' | tree-parts-count.xml is a publisher hits response, not a computed tree census; locator values: 2.00

## d3f45957-5a8b-4fbe-a92d-c04cee8629ac

February 2024 has the biggest published climate correction in 2024, at +7,792 GWh. The adjustment is upward: climate-corrected consumption of 35,785 GWh is above raw consumption of 27,993 GWh.

### Evidence
- SRC_2c622d61f6e8 | records.csv, dataset correction_climatique_grdf, mois_annee=2024-02-01, columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf | February 2024: correction +7,792 GWh (raw 27,993, corrected 35,785)
- SRC_caab194617f5 | correction_climatique_definitions_v2_pdf.pdf, page 3 | corrected = observed + correction
- SRC_dc100a94ccc0 | SourceGuide.txt, line 4 | Keep the publisher's column names, reference periods and provisional/final version field

## d400e19a-95e2-4bb3-9b56-f1ab53b17d94

Only the 10 km site falls inside the stated extension: the report says data availability is extended to cover 25 km outside the coastline (PDF page 13), so 10 km is inside and 30 km is outside. This is only a statement about where data are available; the report gives no offshore accuracy or quality figures, so it does not promise good data at any site.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence '— Data availability is extended to cover ...' | 5.3 data availability extended 25 km outside the coastline
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'To stay relevant with the proposals to ...' | ...the proposals to deploy floating PV technology offshore in the future, PVGIS 5.3 d...
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 14 (printed p. 12), section 3.3 PVGIS 5.3 Release, sentence 'The generated datasets for PVGIS 5.3 were ...' | ...asets for PVGIS 5.3 were validated against ground measurements and compared with pr...

## d52e8a63-fdd4-458c-b672-162f4b3f2b4b

Yes, they retain different numbers of rows: Height>0 keeps 16,139 DLR rows and Act_height>0 keeps 15,876, a difference of 263.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Height > 0; Act_height > 0 | Height>0 16139; Act_height>0 15876

## d63c8f87-d07d-4ab4-b7e5-b04cddfe938f

In the mapped part of eThekwini (ethekwini_north_2021.tif, 2021 v200), Built-up covers 382.4 km² (5,138,378 cells), which is 18.71% of the 2,044.2 km² valid mapped area including water. On the same basis, Tree cover covers 949.8 km² (12,757,918 cells), 46.46%. These figures cover only the 79.98% of the eThekwini boundary inside ethekwini_north_2021.tif, not the whole municipality.

### Evidence
- SRC_a062e48f5968 | ethekwini_north_2021.tif, band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 50 | Built-up (50): 5,138,378 cells, 382.37 km²; locator values: 18.71; 2,044.2
- SRC_a062e48f5968 | ethekwini_north_2021.tif, band 1, 7516x5987 window, cells with centre inside eThekwini boundary (all_touched=False), value 10 | Tree cover (10): 12,757,918 cells, 949.79 km²; locator values: 46.46; 2,044.2
- SRC_5150452c4fae | municipalities.geojson, features[properties.shapeName=eThekwini] | eThekwini boundary polygon, geodesic area 2,555.9 km²; locator values: 79.98; 2,044.2
- SRC_a062e48f5968 | ethekwini_north_2021.tif, raster bounds (transform) | window lon 30.5599 to 31.1863, lat -30.0000 to -29.5011; locator values: All eThekwini statistics from ethekwini_north_2021.tif describe only the mapped part (about 80% of the municipality), not the whole municipality
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 3 | The eThekwini case supplies the northern WorldCover tile only.
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## d649ef35-58ef-4115-b2e7-40e86462cf5d

395 fid values occur in both GeoPackage files (park fid 1 to 838, street fid 1 to 395). No, none of them identify the same tree: 0 of the 395 fid matches have the same gisid, and the two layers share 0 gisids at all, because fid is only a per-file row number while gisid is the documented technical key.

### Evidence
- SRC_9f709e2c940e | anlagenbaeume.gpkg, table anlagenbaeume, columns fid and gisid | fid 1..838 (838 rows)
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg, table strassenbaeume, columns fid and gisid | fid 1..395 (395 rows)
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Local viewer or export row numbers are not automatically cross-file record keys.

## d649ff0a-ec75-45ff-9289-47d00b2f7c4c

No: the publication says consumption values up to 2019 are rounded to the nearest 100 kWh and are provided unrounded from 2020 onwards (sample sizes up to 2019 are rounded to the nearest 10), so the rule changed with the 2020 figures. The 2019 values therefore carry no real decimal precision (the England and Wales all-dwellings mean gas for 2019 is stored as 13,300 kWh), whereas 2024 values are stored unrounded (e.g. 11191.38595410471 kWh, displayed as 11,191), so showing both years with the same long decimals would imply false precision.

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cell Y27 | 2024 all-dwellings mean gas stored 11191.38595410471
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_5, cell Y22 | 2019 all-dwellings mean gas stored 13300
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Cover sheet, cell A25 | Consumption values up to 2019 are rounded to the nearest 100 kWh and are provided unrounded from 2020 onwards.
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Cover sheet, cell A26 | Sample sizes up to 2019 have been rounded to the nearest 10 and are provided unrounded from 2020 onwards.
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## d786546b-73ee-4896-a77c-05cfed583358

The OsmVegetation inventory has 1,264 records (1,246 ways, 18 relations and 0 nodes), which are mapped vegetation areas (OSM ways and relations) such as scrub, forest and park, not individual trees. Individually mapped trees (natural=tree) are a separate set of 5,161 OsmFurniture records, and even those are mapped OSM objects rather than a tree census.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label OsmVegetation, grouped by properties_json.osm_type | 1264 OsmVegetation records: way 1246, relation 18
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label OsmFurniture, properties_json.osm_natural=tree | 5161 natural=tree nodes
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label OsmVegetation, properties_json osm_natural/osm_landuse/osm_leisure | scrub 856, forest 196, park 103, wood 67
- SRC_37c01579003b | SourceGuide.md, paragraph 2 | Exact label membership matters: Building, OsmBuilding and OsmFeature are different ...
- SRC_37c01579003b | SourceGuide.md, paragraph 1 | It is not a new municipal survey.
- SRC_fe6123dfaea6 | Attribution.md, paragraph 6 | Challenge adaptation: the supplied SQLite file is a projection of the Helsinki graph, ...

## d808f079-7d42-4e95-ba5e-810bbf1ee935

In 2018/2019, energy purchased was 11,031,571,314.33 kWh and energy sold was 10,316,741,850.16 kWh, so 714,829,464.17 kWh = 714.83 GWh of purchased energy was not sold, which is 6.48% of energy purchased, matching the published loss of 6.48%.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells F42, D42 and H42 | 2018/2019: purchased, sold, published loss 6.48%; locator values: 714.83; 714,829,464.17; 10,316,741,850.16; 11,031,571,314.33
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Percent loss (%)' | definition of 'Percent loss (%)'

## d8839dcf-cf61-4820-9ad6-b87c0b1d816e

No. The CSV is semicolon-delimited and uses a decimal comma, so 158,006362672322 means 158.01 kW, MT_162's value at 2011-01-01 00:15:00, not a six-figure load. The field is the average power in kW over that 15-minute interval; the publisher converts it to energy by dividing by 4, so it represents 39.50 kWh.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_162, timestamp 2011-01-01 00:15:00 (line 2) | MT_162 = 158,006362672322 (decimal comma) = 158.006363 kW; locator values: 39.50
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.
- SRC_320634154ffe | PublisherMetadata.json, data.variable_info | semicolon-separated; values are kW floats; locator values: 158.01

## d8a4bdae-c519-464c-a460-d65218c68567

The pavement width of 1.60 m passes CA.4 (at least 1.50 m); the crossing distance of 90 m passes CA.5 (less than 100 m); the shelter entrance width of 0.85 m fails CS.3 (at least 0.90 m). So CA.4 and CA.5 are met and CS.3 is not.

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 10, section 'Critical requirements' | CA.4: at least 1.50 m; CA3 = sidewalk slope
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement CS.3 | CS.3: at least 0.90 m; CS.3 (critical, stop itself): Bus shelter side/ centre, min step access. 0.90 m
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement CA.5 | CA.5: less than 100 m; CA.5 (critical, access to stop): Existence of step free access road crossing at a distan
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement CA.4 | CA.4 (critical, access to stop): Wide enough pavement

## d91eaaf6-a65d-4245-a5eb-92e0f1b0bdde

The ground covered by at least one of the crown circles of 00008100_0029b9f2 and 00008100_0029b9f6 (diameters both 22 m, centres 8.92 m apart) is 570.88 m²: the two disc areas (380.13 m² and 380.13 m²) minus the 189.39 m² they share, computed before rounding so the shared area is counted only once. This is a planning approximation, not a measured canopy.

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, gml:Point @srsName | coordinates in urn:ogc:def:crs:EPSG::25833 (easting, northing; metres); locator values: 8.92; Area covered by both circles (intersection, lens) = 189.39 m² (unrounded 189.3890); … the plain sum 760.27 m² would double-count the shared 189.39 m²
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0029b9f2, kronedurch and gml:pos | 00008100_0029b9f2: kronedurch 22.0 m, point; locator values: 380.13
- SRC_05a9394d05c7 | anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0029b9f6, kronedurch and gml:pos | 00008100_0029b9f6: kronedurch 22.0 m, point; locator values: 380.13
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Question-defined circles and survey rules are explicit hypothetical calculations, not actual canopy polygons, measured shade or municipal policy.

## d9a580f4-d7dd-480e-b48c-c941165ef1cf

No. Although coverage.csv marks LaSalle (13) and Saint-Laurent (27) as included in the unified file, current.csv has 0 rows with ARROND 13 or 27. The consolidated file holds 13 borough codes (1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 24, 25) and includes Lachine (24) even though coverage.csv marks it as not included, so the old coverage table does not match this snapshot.

### Evidence
- SRC_802b7f615d88 | coverage.csv, row Numéro=13 (LaSalle) | oui; en partie (très peu); Système de la Ville GDV; oui; MAJ bi-mensuelle
- SRC_0de361fa3c73 | current.csv, column ARROND = 13 / ARROND_NOM = LaSalle | 0 rows with ARROND 13
- SRC_802b7f615d88 | coverage.csv, row Numéro=27 (Saint-Laurent) | oui; oui; Système de la Ville GDV; oui; MAJ bi-mensuelle
- SRC_0de361fa3c73 | current.csv, column ARROND = 27 / ARROND_NOM = Saint-Laurent | 0 rows with ARROND 27
- SRC_0de361fa3c73 | current.csv, column ARROND, distinct values | 13 codes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 24, 25

## da72f4f8-abdc-4e6a-9c30-c346b7f60e41

In the North quay study, 314,470 of the 1,300,914 selected pixels of 0.0625 m² each (81,307.13 m² of selected raster support) have a raw DSM-DTM height difference >= 6 m, which is 19,654.38 m² (exactly 19,654.375 m²) and 24.17% of the selected support.

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700; locator values: 0.0625; 24.17; 19,654.375; 81,307.13; 314,470; 1,300,914
- SRC_6341327af7f5 | surface.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | North quay study: 314,470 of 1,300,914 selected pixels >= 6 m
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study
- SRC_4d4d5999b8ba | Analysis.md, paragraph 3 ('For raster analysis, read...') | pixels are selected when their centre is on or inside the polygon, hole interiors exc

## da7eabdb-9533-4cca-8234-a28f4f4997bf

No to both. The two rasters are organiser teaching aggregates (the highest eligible Z and the lowest class-2 Z per 10-US-survey-foot cell), not official USGS terrain (DEM) or surface (DSM) products: their own GeoTIFF tag reads "Organiser teaching aggregate, not an official USGS DEM/DSM" and the reading guide says these organiser-made grids are not official USGS DEM/DSM products, tree heights or a reconstruction of individual objects. Their difference is a single value per cell, available in only 12,985 of 204,304 cells, taken from whatever return is highest (a building, bridge, water or vegetation), and no individual trees were identified, so it is not an individual-tree height inventory.

### Evidence
- SRC_ab27302fdbf5 | eligible_max_elevation_ftUS.tif, GeoTIFF metadata tags (derivative, interpolation) | derivative: Organiser teaching aggregate, not an official USGS DEM/DSM; interpolation: none; locator values: The two grids overlap in only 12,985 of 204,304 cells, so a difference exists for 6.36% of the grid
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 'Teaching grids' | These organiser-made grids are not official USGS DEM/DSM products, tree heights or a; In each10-US-survey-foot cell, minimum grid stores the lowest eligible class2 Z; maxi
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, idinfo/descript/abstract | Derived products include: Intensity Imagery, Hydro-flattened Bare Earth Digital Eleva
- SRC_ab27302fdbf5 | eligible_max_elevation_ftUS.tif, band 1, all 452 x 452 cells (NaN = no value) | 202,361 of 204,304 cells with a value; 12,985 also have a class-2 value
- SRC_eef2ede17e57 | class2_min_elevation_ftUS.tif, band 1, all 452 x 452 cells (NaN = no value) | 12,985 of 204,304 cells with a value

## dab8e25e-5ac1-4d8a-9c83-cce908ed0339

The nearest other register entry to WD-10651 is WD-10650 (Alnus glutinosa, Blindschleichenweg), 4.93 m away as a straight-line Euclidean distance in EPSG:2056.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.baumnummer=WD-10650 (feature baumkataster_baumstandorte.29112) | nearest other record, 4.93 m away; locator values: 10650
- SRC_6d18ee871a91 | register.geojson, properties.baumnummer=WD-10651 (feature baumkataster_baumstandorte.28267) | anchor lon/lat 8.516043, 47.346903
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'For hypothetical planar distance/area questions, transform ...' | Transform lon/lat to EPSG:2056 with x/y order and use Euclidean metres

## dbfb57b5-9b07-4db2-a74f-782ef565445e

Room 3-1's body has a minimum model-world Z of 14.30 m and a maximum of 17.30 m, a vertical span of 3.00 m.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSpace #10599 Name='3-1' (GlobalId 2ca_7fVdg1tnEoP7lRg$Lz), Body representation (IfcFacetedBrep), world coordinates | footprint 25.25 m², Z 14.30-17.30 m
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'

## dc0d0f68-8574-4db3-8abc-3d00abe65431

The asterisks follow the index footnote: '* Only one side of Street shown', so each starred entry for Fourth Street (sheets 2 and 3) shows only one side of the street on that sheet. No: neither entry promises both sides of the street, and sheet 3 is not among the supplied sheets 1 and 2.

### Evidence
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, INDEX, footnote below the columns | * only one side of Street shown
- SRC_78ae4e9d8616 | tombstone-1.jpg, sheet 1, INDEX, entry 'Fourth' | Fourth: sheet 2 and 1
- SRC_6bc0da1d4d44 | Analysis.md, sentence 5 | OCR is an imperfect aid

## dd3d19ec-456f-441c-b097-b428b9d82180

1,029 of the 15,962 DCC records have no Height value (null), which is 6.45% of all records.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Height is null | 1029 of 15962 records have no Height value; locator values: 6.45

## dddf2c7b-42f8-4e51-86ea-b083553083a8

14,933 DCC records have a supplied Height band and can be used (the 1,029 without one are excluded), and the mean of their band lower edges is 8.98 m. No, the same bands cannot give a finite upper bound, because the top band "Over 25m" is open-ended, and they cannot give an exact observed mean, because each band is only an interval; the lower-edge figure is a conservative band-bound value.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, Height (non-null bands) | 14933 records with a band; lower-edge mean 8.98 m; locator values: 1,029
- SRC_36c9e32d5795 | Analysis.md, paragraph 3 | This is a conservative band-bound calculation, not midpoint imputation or an observed mean.

## de08df4b-65a6-42ac-a35f-55b7b7cae391

37 of the 57 respondents in Table 3, 'Frequency of green space use' (64.91%) went at least once a week: 8 Daily, 14 1x/Week, 13 2-3x/Week and 2 4-5x/Week, excluding monthly and occasional visitors.

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 8, Table 3, block 'Frequency of green space use' | Frequency of green space use (n = 57): Daily 8, 1x/Week 14, 2-3x/Week 13, 4-5x/Week 2, Once/Month 2; locator values: … 8 + 1x/Week 14 + 2-3x/Week 13 + 4-5x/Week 2 = 37 of 57 = 64.91% (monthly and occasional rows excluded)

## de16b9dc-cf59-4338-9a34-6a763a01d802

297 is the only whole number consistent with both rounded percentages: 297 / 431 = 68.91% and 297 / 405 = 73.33%. The two denominators are the 431 bus stops assessed and the 405 stops reviewed against all requirements, which leaves out the 26 stops without identification.

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 9, section 'Critical requirements' | 68.91% of the bus stops meet all critical requirements for access to the bus stop (CA…; 68.91% of 431 stops meet all critical access requirements (CA); 73.33% when the 26 unidentified stops are excluded (405 stops)
- SRC_4007ccef1d66 | burgos.pdf, page 10, section 'Critical requirements' | Regarding the critical stop requirements (CS), at the time of the study, none of the …
- SRC_4007ccef1d66 | burgos.pdf, page 16, section 'Discussion' | Non-critical requirements are not fully met at any bus stop.
- SRC_4007ccef1d66 | burgos.pdf, page 9, section 'Results' | Of these, 26 lacked any form of identification, such as shelters, signage, or informa…; Nevertheless, these stops were not entirely excluded from the analysis; instead, the …; For the remaining 405 stops, all requirements were reviewed.; 431 stops assessed; 405 stops with all requirements reviewed

## deb66739-7394-48be-8abe-3f1b1c262f55

No. Maximum kVA went from 1,585,122 kVA in 1996/1997 to 1,585,060 kVA in 1997/1998, a change of -62 kVA (-0.0039%), so it was not exactly unchanged. The published growth for 1997/1998 is 0.00% (cell C21 stores 0), which is inconsistent with the -62 kVA change between the two maximum kVA cells.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells B20, B21 and C21 | max kVA 1996/1997 1,585,122, 1997/1998 1,585,060; growth cell 0
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Maximum kVA' | definition of 'Maximum kVA'

## ded0a7ba-148b-419e-92e7-e599850b1da1

Describe it as a six-storey building: the CityGML attribute Kerroksia (number of storeys) for Lautatarhankatu 10 is 6.0. The value 7 comes from the separate OSM enrichment field osm_building_levels, copied from the linked OSM object osm:relation/4126 ("Trooli"), which is shared by 3 CityGML Building records, so it is an OSM value rather than this building's CityGML storey count.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, properties_json: kerroksia, osm_building_levels | kerroksia=6.0, osm_building_levels=7
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table edges, relationship_type=ENRICHED_BY, end_node_id of osm:relation/4126 | osm:relation/4126 is linked from 3 Building records
- SRC_cf3491f58108 | SourceProjection.json, coverage.original_properties | Neo4j HTTP JSON serialisation preserves original property names/values, including XML ...
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Source identity, match metadata, reported heights, envelope coordinates and ...

## df8a0d48-bb57-404e-9085-c1d51c255fac

You have 1233 distinct registered trees: 838 in the park layer and 395 in the street layer. The GML, GeoJSON and GeoPackage files of each layer contain identical gisid sets, so they are multiple representations of the same records, and adding all three downloads would wrongly give 3699.

### Evidence
- SRC_3b4b65dd8e3d | strassenbaeume.gml, @numberReturned and wfs:member gisid | 395 strassenbaeume features, numberReturned 395, 395 distinct gisids, the same set in every format; locator values: Distinct registered trees = 1233 (838 park + 395 street; 0 gisids shared between layers)
- SRC_9ca54b6f58c8 | strassenbaeume.gpkg, table strassenbaeume, row count and column gisid | 395 strassenbaeume features, 395 distinct gisids, the same set in every format; locator values: … all three downloads would triple-count the same records (3699)
- SRC_05a9394d05c7 | anlagenbaeume.gml, @numberReturned and wfs:member gisid | 838 anlagenbaeume features, numberReturned 838, 838 distinct gisids, the same set in every format
- SRC_532eef0afda1 | anlagenbaeume.geojson, numberReturned and features[].properties.gisid | 838 anlagenbaeume features, numberReturned 838, 838 distinct gisids, the same set in every format
- SRC_9f709e2c940e | anlagenbaeume.gpkg, table anlagenbaeume, row count and column gisid | 838 anlagenbaeume features, 838 distinct gisids, the same set in every format
- SRC_ec49599c7cc8 | strassenbaeume.geojson, numberReturned and features[].properties.gisid | 395 strassenbaeume features, numberReturned 395, 395 distinct gisids, the same set in every format
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 2 | They are multiple representations, not additional sampled trees.

## e09a874e-c818-4cb0-943d-6c846c52a218

The CSV has 408,670 Historical weather rows and 403,966 2030 weather rows (812,636 rows in total). No, 2030 does not mean there are meter readings from that year: Weather_File is a simulation input described as 'Contains climate data used for simulating the building's performance in specific weather conditions', so 2030 identifies the weather file the simulations were run with, and the sources contain no metered data.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, column Weather_File (B), lines 2-812,637 | Historical: 408,670 rows; 2030: 403,966 rows; locator values: 812,636
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells B3 and E3 | Weather_File: Contains climate data used for simulating the building's performan
- SRC_63cc71defad6 | SourceNote.txt, sentence 'The study describes physics-based simulations using jEPlus/E...' | The study describes physics-based simulations using jEPlus/EnergyPlus and constructio

## e0f35594-ee5d-485d-af88-bfa9d10ac27a

The correct directed return from the Station St entrance (vic:rail:BON_EN3) to platform 2 (stop 11229) on the step-free model takes 162 seconds (2 minutes 42 seconds), so the 36-second all-bidirectional result understates it by 126 seconds (2 minutes 6 seconds). The reading guide says to use directed links and reverse only bidirectional records, so one-way records (is_bidirectional = 0) must not be reversed.

### Evidence
- SRC_4777e72e4288 | pathways.txt, pathway_id 11229_vic:rail:BON_EN3_walkway_0 | 11229 -> vic:rail:BON_EN3 legs total 36 s
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:BON_BR1_vic:rail:BON_EN3_walkway_1, vic:rail:BON_BR1_vic:rail:BON_LI2_walkway_1, vic:rail:BON_LI2_11229_elevator_1 | vic:rail:BON_EN3 -> 11229 legs total 162 s
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native traversal secon
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## e107d082-c482-4299-b54b-fccd7273f6ba

The electricity sheet has 41 populated period records, in rows 2 to 42 of Sheet1; the first period label is 1978/1979 and the last is 2018/2019. The sheet's recorded used range extends to A1:P53, but rows 43 to 53 hold no values, so they are not records.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells A2:A42 | 41 period labels, 1978/1979 (row 2) to 2018/2019 (row 42)
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, used range A1:P53, rows 43:53 | rows 43-53 are inside the used range and hold no stored values

## e14504f8-a74a-416f-92a4-11452a9b7ae4

The paper's Landsat 8 method gives NDVI = (band 5 − band 4) / (band 5 + band 4) = (0.42 − 0.18) / (0.42 + 0.18) = 0.400. No, you would not reuse those band numbers for its Landsat 7 image: there the paper uses band 4 as near-infrared and band 3 as red.

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 5, section 'Generation of Normalized Difference Vegetation Index (NDVI) maps' | L7 NIR=b4 red=b3; L8 NIR=b5 red=b4; NDVI = (NIR - Red)/(NIR + Red), range -1 to 1; locator values: 0.400

## e19d4f2f-f0bc-40c2-a14d-536a6180af31

In historic-monthly.csv, 2011 has 4 populated months (January, February, March and April), summing to 1,760,368; May, June, July, August, September, October, November and December are blank and the Totals cell is empty. No, its sum cannot be reported as a full-year reduction against 2010 (5,785,469), because it covers only 4 months; over the same months 2010 totalled 1,888,208, so 2011 was 6.77% lower than 2010 on a like-for-like basis.

### Evidence
- SRC_1ca120860499 | historic-monthly.csv, column 2011, rows January-April (lines 2-5) | January-April 2011 subtotal = 1,760,368; locator values: January-April change 2010 -> 2011: -127,840 (-6.77% relative to 2010)
- SRC_1ca120860499 | historic-monthly.csv, column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469
- SRC_1ca120860499 | historic-monthly.csv, column 2010, rows January-April (lines 2-5) | January-April 2010 subtotal = 1,888,208
- SRC_1ca120860499 | historic-monthly.csv, row Totals (line 14), column 2010 | 2010 Totals = 5,785,469
- SRC_1ca120860499 | historic-monthly.csv, column 2011, rows January-December (lines 2-13) | 2011: 4 populated months, sum 1,760,368
- SRC_1ca120860499 | historic-monthly.csv, row Totals (line 14), column 2011 | 2011 Totals = blank
- SRC_1ca120860499 | historic-monthly.csv, header row (line 1) and row labels | only year labels and month names; no unit or carrier

## e1ade73c-f653-4521-9d30-ae5749ab6a93

Civic Offices's heating-plus-electricity annualised proxy was 12,406,111.82 kWh/yr in 2022 and 11,628,099.34 kWh/yr in 2025 (listed floor area x listed intensities), a change of -778,012.48 kWh/yr or -6.27% relative to 2022. No, that would not demonstrate a retrofit saving: the floor area is unchanged, so the change comes only from certificate-listed intensities, and the snapshots contain no record of works, intervention dates or weather and occupancy normalisation, and Analysis.md's proxies carry no claim of a measured intervention effect.

### Evidence
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Civic Offices (line 2), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Civic Offices 2025: E1, 40,862 m², heat 83.13, elec 201.44; locator values: 11,628,099.34; … -> 11,628,099.34 kWh/yr, change -778,012.48 kWh/yr (-6.27%, denominator 2022)
- SRC_7001d790487c | certificates-2022.csv, Building=Civic Offices (line 2), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Civic Offices 2022: E1, 40,862 m², heat 92.67, elec 210.94; locator values: 12,406,111.82
- SRC_965feae5515b | Analysis.md, paragraph 2, sentence 7 | A hypothetical 10% cut is 0.10 times the annualised electricity proxy, without claims of…
- SRC_965feae5515b | Analysis.md, paragraph 2, sentence 1 | For an annualised energy proxy, multiply the listed floor area in m² by the listed…
- SRC_965feae5515b | Analysis.md, paragraph 2, sentence 4 | Percentage change uses the earlier stated period as denominator.

## e321b7aa-0731-4147-a121-e851c3f1ed78

No, the supplied DCC rows have no per-record observation, survey or inspection date, so they cannot confirm any tree's condition in November 2026. No, the portal's dates (issued 2024-04-30, updated 2024-05-01, resource last modified 2024-04-30) cannot stand in: SourceGuide.md says metadata resource and update dates are not per-tree observation dates.

### Evidence
- SRC_a9426f7d7b10 | DCC.json, record keys (all records) | no date field: _id, ID, Age, Condition, Proximity, BuildingNumber, Street, Area, StemDiameter, Spread, Height, Species
- SRC_9478c20ac637 | DCC_metadata.json, result.issued, result.updated, result.metadata_modified, result['Date Range'], result.resources[0].last_modified | issued 2024-04-30; updated 2024-05-01; metadata_modified 2024-05-01; Date Range 2024; resources[0] last_modified 2024-04-30
- SRC_446335db0716 | SourceGuide.md, paragraph 3 | Metadata resource/update dates are not per-tree observation dates.
- SRC_36c9e32d5795 | Analysis.md, paragraph 1 | They are complete selected historic inventory resources, not an asserted current census of all living trees.

## e356b57c-4639-449c-a732-ed80bd5cb6c8

Non-crop vegetation (Tree cover, Shrubland, Grassland, Herbaceous wetland, Mangroves and Moss and lichen) covers 1,429.8 km² within the City of Cape Town boundary in the 2021 v200 map, which is 58.46% of the 2,445.7 km² valid mapped area including water.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10, 20, 30, 90, 95, 100 | group of 6 classes: 20,072,432 cells, 1,429.8 km²; locator values: 58.46; 2,445.7
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## e386822f-1c08-4bb0-b126-f212ba20aa83

Using the full 1 km² tile, the 24,049,593 point records give a density of 24.05 point records per m² (23.03 per m² counting first returns only). No, that alone does not prove the publisher's nominal 16 ppm wrong: 16 points per m² is the capture specification for the whole survey, while this tile's record count includes multiple returns per pulse, noise records and overlapping flight strips (6 point_source_id values), so one tile's record density is not a test of that specification.

### Evidence
- SRC_f0fbee606ae6 | survey.laz, LAS header number of point records and number of points by return | 24,049,593 records; 23,025,208 first returns; locator values: 23.03; 24.05
- SRC_9610497c9efb | publisher_metadata.json, result.notes | The point cloud data was captured at 16 points per square metre (ppm) and processed b
- SRC_4d4d5999b8ba | Analysis.md, paragraph 4 ('Raw height differences retain...') | count actual point records, not unique ground locations or objects.

## e3e2463b-4ce6-4e60-9577-922d07329f5a

The 98 measurable polygon footprints add up to 17,085.10 m² = 1.70851 ha in EPSG:2154, with interior holes excluded; the 2 Point-only records have no area and are not included.

### Evidence
- SRC_19befa46a111 | Buildings.geojson, geometry of all Polygon/MultiPolygon features | 98 polygon footprints, total 17,085.10 m²; locator values: … (holes excluded) = 17,085.10 m² (unrounded 17085.1010) = 1.70851 ha; Interior holes are excluded from areas: 2NFE43TWFY9K has 1 hole(s) of 37.49 m²
- SRC_19befa46a111 | Buildings.geojson, feature id=CG81TDJ17AXG, geometry (MultiPolygon) | CG81TDJ17AXG footprint in EPSG:2154 = 4,002.49 m² (4,002.485 m² at three decimals)

## e4482190-43fb-48bb-9a7b-7d239e295bc4

A cell size of 10 is in US survey feet, the unit of the grid's coordinate system, so one cell is 10 by 10 US survey feet = 100 square US survey feet, which is 9.29 m² (1 US survey foot = 1200/3937 m; each side is 3.05 m). It is not 10 m by 10 m: that would be 100 m², overstating each cell by 90.71 m².

### Evidence
- SRC_ab27302fdbf5 | eligible_max_elevation_ftUS.tif, GeoTIFF transform (pixel size) and CRS unit | cell 10 x 10 in US survey foot; locator values: 3.05; 9.29; … 10 m x 10 m would give 100.00 m², overstating the area by 90.71 m² per cell (976.39%)
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 'Teaching grids' | In each10-US-survey-foot cell, minimum grid stores the lowest eligible class2 Z; maxi; Coordinate and elevation units remain those of the source, rather than silently becom

## e49b1535-c05f-4a3f-8406-2cf9f02ebebb

No: the mapped Built-up area within the City of Cape Town boundary is 526.3 km² (21.52% of the valid mapped area, 2021 v200 map), but Built-up includes buildings, roads and other constructed surfaces, so it measures constructed land cover, not available roof area. Use it only as a starting context figure; roof area would need building footprint or roof data, which these files do not contain.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 50 | Built-up (50): 7,391,654 cells, 526.32 km²; locator values: 21.52
- SRC_c0bd49744fb1 | ProductNotes.txt, section 2 (Classification values) | Built-up includes buildings, roads and other constructed surfaces; urban parks and...
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## e55936f2-2a19-4bb9-8b3b-98dd0e9406dd

In historic-monthly.csv, the January to April subtotal is 1,888,208 for 2010 and 1,760,368 for 2011, a change of -127,840, or -6.77% relative to 2010.

### Evidence
- SRC_1ca120860499 | historic-monthly.csv, column 2011, rows January-April (lines 2-5) | January-April 2011 subtotal = 1,760,368; locator values: January-April change 2010 -> 2011: -127,840 (-6.77% relative to 2010)
- SRC_1ca120860499 | historic-monthly.csv, column 2010, rows January-April (lines 2-5) | January-April 2010 subtotal = 1,888,208
- SRC_1ca120860499 | historic-monthly.csv, column 2010, rows January-December (lines 2-13) | 2010: 12 populated months, sum 5,785,469
- SRC_1ca120860499 | historic-monthly.csv, row Totals (line 14), column 2010 | 2010 Totals = 5,785,469
- SRC_1ca120860499 | historic-monthly.csv, column 2011, rows January-December (lines 2-13) | 2011: 4 populated months, sum 1,760,368
- SRC_1ca120860499 | historic-monthly.csv, row Totals (line 14), column 2011 | 2011 Totals = blank
- SRC_1ca120860499 | historic-monthly.csv, header row (line 1) and row labels | only year labels and month names; no unit or carrier

## e55bfe8f-0e84-4b72-8b15-97cd53d43fd1

4,162 of the 81,142 register locations (5.13%) have genauigkeit = 'Unbekannte Qualität'. No. That label does not justify treating them as accurately surveyed: it means their positional quality is unknown; the register metadata gives <1cm to 30cm only for tachymetrically surveyed positions (surveyed this way since 2001), and mostly 0.5 to 2m for private and green-space trees.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.genauigkeit='Unbekannte Qualität' | 4,162 records 'Unbekannte Qualität'; locator values: 5.13; 81,142
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Private Bäume und Bäume in Grünanlagen ...' | Private trees and trees in green spaces are mostly captured less precisely; locator values: 0.5
- SRC_6d18ee871a91 | register.geojson, properties.genauigkeit (value counts) | Bildschirmeingabe 46654, Eingemessen 29510, Unbekannte Qualität 4162
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Seit 2001 erfolgt die Vermessung der ...' | Since 2001 tree positions are surveyed tachymetrically
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Die Standortgenauigkeit des Stammmittelpunktes beträgt <1cm ...' | Positional accuracy of the trunk centre for tachymetric points

## e626d735-baf0-448a-bad5-392285853893

For 2018/2019, energy sold per reported customer account is 10,316,741,850.16 kWh / 777,143 accounts = 13,275.22 kWh per account. No, it should not be presented as average household electricity use: the count covers all eThekwini Municipality customer accounts of every type, not households (the catalogue says the utility distributes power to all types of users from large sophisticated customers, to rural and informal communities), and energy sold is the total sold to all of them, with no residential split in the files.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells D42 and K42 | 2018/2019: sold 10,316,741,850.16 kWh, 777,143 customers; locator values: 13,275.22
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Number of customers' | definition of 'Number of customers'
- SRC_e7bcea2ef31f | CatalogueRecord.json, notes (dataset description) | distributes power to all types of users

## e634b339-4a59-4f8f-ba04-4cad27abf78b

On the aligned grids, 202,172 cells inside the City of Cape Town boundary that are valid in both editions are labelled Tree cover in the 2020 v100 map and Built-up in the 2021 v200 map, an area of 14.4 km². This is a change of map label between two editions made with different classification algorithms, not verified conversion of Tree cover to Built-up on the ground.

### Evidence
- SRC_64eab3416b2b | cape_town_2020.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10) in 2020; 202,172 of these cells are Built-up (50) in 2021; locator values: 14.4
- SRC_07b71d116ce1 | DERIVATION.json, derivations[key=cape_town_2020].window | col_off 3686, row_off 5655, 8379x10646
- SRC_07b71d116ce1 | DERIVATION.json, derivations[key=cape_town_2021].window | col_off 3686, row_off 5655, 8379x10646
- SRC_64eab3416b2b | cape_town_2020.tif, TIFF transform, CRS and raster shape | 2020: 8379 x 10646 cells, EPSG:4326, cell 1/12000 degree; same grid as the other crop = True
- SRC_1c7414e9a264 | cape_town_2021.tif, TIFF transform, CRS and raster shape | 2021: 8379 x 10646 cells, EPSG:4326, cell 1/12000 degree; same grid as the other crop = True
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 50 | Built-up (50) in 2021; 202,172 cells were Tree cover (10) in 2020, 14.39 km²
- SRC_c0bd49744fb1 | ProductNotes.txt, section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, so a change in map...
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## e65bfa59-eb8c-4f35-9f86-dabdbe1c5e08

About 97.72% of CG81TDJ17AXG lies on parcel 59350000MP0409 (bdg_cover_ratio 0.9772). No, it does not tell us how much of the parcel is built on: SourceGuide.txt defines bdg_cover_ratio as the share of the building covered by that parcel, not the share of parcel area built on, and the package gives no parcel areas.

### Evidence
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=CG81TDJ17AXG].plots | 4 plots; largest 59350000MP0409 ratio 0.9772; locator values: 97.72
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=CG81TDJ17AXG].plots[id=59350000MP0409].bdg_cover_ratio | bdg_cover_ratio = 0.9771725492677168; locator values: 97.72
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 6 | "bdg_cover_ratio is the share of the building covered by that parcel, not the share of parcel area built on."

## e6b6f2b8-ab2e-44e1-b565-65613353a331

0 disagree: all 101,525 collisions in the Great Britain collision file have a day_of_week code that matches the weekday of their day/month/year calendar date.

### Evidence
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, all rows (collision_index) | 101,525 collision records, 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 72 (collision date) | date format (DD/MM/YYYY)
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, date and day_of_week (all rows) | 0 mismatches of 101,525
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, rows 73-79 (day_of_week) | 1 = Sunday ... 7 = Saturday
- SRC_6ff2cf7300da | Analysis.md, paragraph 3 | analysis convention

## e6b7d302-4e3e-4d09-b719-61467e4d4a99

Start with the current register: it is continuously maintained with weekly updates (catalogue dateLastUpdated 30.08.2026), whereas the inventory is a derived product last updated 15.12.2022 (datenstand up to 2022-12-15, built on the Baumkataster Datenstand 2021). The inventory is bigger (150,129 versus 81,142 records) only because it adds 72,900 TLM3D_ points from swisstopo, not because it is newer; the register holds 9,065 records planted in 2022 or later, against 1,341 in the inventory.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.pflanzjahr >= 2022 | 9,065 register records planted 2022 or later; locator values: 1,341
- SRC_6d18ee871a91 | register.geojson, FeatureCollection features (count) | 81,142 register records
- SRC_2af3e1e5670c | inventory.geojson, FeatureCollection features (count) | 150,129 inventory records
- SRC_2af3e1e5670c | inventory.geojson, properties.baumnummer prefixes BK_ and TLM3D_ | BK_ 77,229, TLM3D_ 72,900
- SRC_2af3e1e5670c | inventory.geojson, properties.datenstand (min and max) | datenstand 2021-07-06 08:50 to 2022-12-15 15:57
- SRC_a906ac21f742 | register-metadata.json, result.dateLastUpdated / updateInterval / timeRange | register updated 30.08.2026, woechentlich
- SRC_9695810b87c3 | inventory-metadata.json, result.notes, sentence 'Das Ziel ist nicht die Ablösung ...' | Inventory goal: not to replace the register but a further-developed dataset based on it
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Count records, not inferred physical trees. ...' | Count records, not inferred physical trees

## e6c6b765-b2f8-4f8c-98e7-81d848e73596

4 records have a missing planting year (pflanzjahr null) but a stored age (standalter) (gisids 00008100_002a3fce, 00008100_003847e0, 00008100_003847e2, 00008100_003847e3), and the stored age is 0 in every case. No, a stored age does not make their native planting-year field known: pflanzjahr remains null and the source guide says not to silently fill nulls.

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, pflanzjahr and standalter null (element absent) | 33 null pflanzjahr, 29 null standalter, 4 null pflanzjahr with a stored standalter: 00008100_002a3fce standalter 0, 00008100_003847e0 standalter 0, 00008100_003847e2 standalter 0, 00008100_003847e3 standalter 0
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, pflanzjahr and standalter null (element absent) | 0 null pflanzjahr, 0 null standalter, 0 null pflanzjahr with a stored standalter
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Do not silently fill nulls or reinterpret zero measurements as a removal event.

## e6e3b713-90db-4343-87a0-9943d2766acc

No. The 200 supplied crown polygons sum to 18,277.81 m² in EPSG:2056 (18,276.64 m² for the 199 valid ones, with WD-13735 invalid), but that is not the city's canopy cover: the file is a bounded subset, and its service-wide bbox does not widen that scope. The polygons are also CAD circles drawn from estimated crown diameters (a default of 8 m when none exists), not measured canopy.

### Evidence
- SRC_abecc73b3d4f | crown-drawing-view.geojson, all features, planar area in EPSG:2056 | summed area of 200 polygons 18,277.81 m²; locator values: 13735; 18,276.64
- SRC_abecc73b3d4f | crown-drawing-view.geojson, top-level bbox and features | bbox [8.461597, 47.320528, 8.614527, 47.436786]; 200 features
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 2, sentence 'A service-wide bbox in such a ...' | A service-wide bbox in a bounded response does not override its scope
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Die Kronendurchmesser im Baumkataster sind unvollständig, ...' | Register crown diameters are incomplete, irregularly updated and only estimated
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Bei Bäumen bei denen kein Kronendurchmesser ...' | Trees without a crown diameter are drawn with a default diameter

## e7c1c500-77ec-47b5-8a13-79633b11c80a

848.75 US survey feet is 258.70 m (multiplying by 1200/3937 m per US survey foot). No, it should not be described as the height of the tallest building above ground: Z is an elevation above the North American Vertical Datum 1988 in US survey feet, not a height above local ground, and this maximum is a single class 1 (Processed, but Unclassified) record carrying the withheld flag; the highest non-withheld, non-noise record is 340.06 US survey feet (103.65 m), and the file's class list has no building class.

### Evidence
- SRC_43a81f2c544c | Survey.laz, public header block max Z; point record with max Z (classification, withheld) | max Z 848.75 ftUS, class 1, withheld True; locator values: 258.70; Highest non-withheld, non-noise record: 340.06 ftUS = 103.65 m, class 1; class 2 ground in the tile spans 5.94 ftUS = 1.81 m to 31.59 ftUS = 9.63 m
- SRC_43a81f2c544c | Survey.laz, point records, highest Z among non-withheld, non-noise records | 340.06 ftUS, class 1
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, vertdef/altsys (altdatum, altunits) | North American Vertical Datum of 1988 Geoid 18; U.S. feet
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, lidar/lasinfo/lasclass (clascode, clasitem) | class list: 1, 2, 7, 9, 17, 18, 20

## e8127164-224f-4f19-a3c5-f7d217e87d86

406 households answered 'Yes' to 'Availability of green space in house' (Table 5, n = 1,914), but Table 5, 'Type of green spaces in house' has 5 rows (Trees and flowers 315, Lawns 13, Trees, flowers and lawns 61, Plantation and garden 7, Trees, flowers, lawns, plantation and garden 9) that sum to 405, so 1 response is unaccounted for. The printed percentages are consistent with a denominator of 405 (Trees and flowers 315 / 405 = 77.78%), not 406 (315 / 406 = 77.59%). The paper does not explain the gap, so it should be reported as unexplained rather than assigned to another category.

### Evidence
- SRC_f2859e17ab7b | accra.pdf, page 11, Table 5, block 'Type of green spaces in house' | Type of green spaces in house (n = 406): Trees and flowers 315, Lawns 13, Trees, flowers and lawns 61; locator values: … denominator 405 (315 / 405 = 77.78%, whereas 315 / 406 = 77.59%)
- SRC_f2859e17ab7b | accra.pdf, page 11, Table 5, block 'Availability of green space in house' | Availability of green space in house (n = 1914): Yes 406
- SRC_11cd87f073eb | SourceGuide.md, paragraph 3 | report gaps and inconsistencies

## e825044e-8888-4044-a92b-b85bb38df4b5

Of the 7 storey entities, 5 have IfcSpace children through aggregation (1.korrus, 2.korrus, 3.korrus, 4.korrus and 5.korrus); Vundament and Katus have none. No, an empty space list for Katus would not prove there is no roof: spaces model rooms, and Katus still contains 208 building elements, including 2 IfcRoof elements.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcBuildingStorey entities, Elevation attribute and IfcRelAggregates | 7 storeys, 5 with aggregated IfcSpace; raw elevations in mm
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcBuildingStorey #339235 'Katus', IfcRelContainedInSpatialStructure | 208 contained elements, 0 IfcSpace

## e84cd432-4729-4742-8034-cc081527d6ff

No. 9 park records have the exact standortnr value '7', spread over 9 different objects, so this local tree number ('Baum Nr.') repeats and does not identify a record on its own. The native field documented as the technical key is gisid ('Technischer Schlüssel'), which is required and not nillable.

### Evidence
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, standortnr = '7' | 9 anlagenbaeume records with standortnr '7'
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:element name=gisid, xsd:documentation | gisid = Technischer Schlüssel, minOccurs=1, nillable=false
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Retain gisid and source/layer context.

## e8578025-244a-4532-ab70-0562fbc76905

In 2025, 1,343 Metropolitan Police collisions involved at least one bus or coach (vehicle_type 11, 'Bus or coach (17 or more pass seats)'), and those collisions contain 1,361 bus or coach vehicle records, because 18 of those collisions involved more than one bus or coach.

### Evidence
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 1432 (vehicle vehicle_type) | vehicle_type 11 = Bus or coach (17 or more pass seats); locator values: 1,343; 1,361
- SRC_e2c1af58e0f2 | dft-road-casualty-statistics-collision-2025.csv, police_force=1 (collision_index) | Metropolitan Police (police_force 1): 20,692 collisions in 2025
- SRC_f52a2b9b119f | dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx, sheet 2024_code_list, row 9 (collision police_force) | police_force 1 = Metropolitan Police
- SRC_a1c476447c98 | dft-road-casualty-statistics-vehicle-2025.csv, vehicle_type=11, joined to collision police_force | 1,361 bus/coach vehicle records in 1,343 collisions
- SRC_65a39d9d2386 | dft-road-casualty-statistics-casualty-2025.csv, casualty_class, joined on collision_index (+ vehicle_reference for linked) | pedestrians: 308 in bus collisions, 286 linked to bus vehicles
- SRC_6ff2cf7300da | Analysis.md, paragraph 1 | analysis convention

## e85a4ad9-f6c9-4748-abb1-23c3f0378726

No. current.csv has 0 rows for Anjou (ARROND 10) because coverage.csv marks Anjou as not included in the unified file (data source SIGMA, last delivery 'données non disponibles'), not because the borough has no trees. Its tree count is unknown, so Anjou should be excluded or flagged as missing in a borough comparison rather than entered as zero.

### Evidence
- SRC_802b7f615d88 | coverage.csv, row Numéro=10 (Anjou) | non; non; SIGMA; non; données non disponibles
- SRC_0de361fa3c73 | current.csv, column ARROND = 10 / ARROND_NOM = Anjou | 0 rows with ARROND 10
- SRC_0de361fa3c73 | current.csv, column ARROND, distinct values | 13 codes: 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 24, 25

## e92d0290-d7b3-4887-a971-15eba8df3de0

For strasse 'Uni Irchel, Winterthurerstr. 190' the register has 2,045 records, of which 13 have no planting year (pflanzjahr is null).

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190' | 2,045 records; 13 with null pflanzjahr

## e9b4268e-dc91-4653-b959-256d2f634154

Yes, they differ: Tree cover is 320.0 km² within the City of Cape Town boundary in the 2021 v200 map, which is 13.08% of the 2,445.7 km² valid mapped area with water included and 13.19% of the 2,425.3 km² when the 20.4 km² of Permanent water bodies is excluded, a difference of 0.11 percentage points.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 80 | Permanent water bodies (80): 286,284 cells, 20.36 km²; locator values: 0.11; 13.19; 2,425.3
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²; locator values: 13.08; 2,445.7
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## e9cec25c-ae08-4198-a601-c4dfd9d7c4ac

Rolling up the twelve months of 2024, raw GRDF consumption was 224.95 TWh (224,951 GWh) and climate-corrected consumption was 232.85 TWh (232,846 GWh). The difference, corrected minus raw, is +7,895 GWh; the published monthly corrections sum to +7,894 GWh because some months do not reconcile exactly.

### Evidence
- SRC_2c622d61f6e8 | records.csv, dataset correction_climatique_grdf, annee=2024 (mois 1-12), columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf | 2024: raw 224,951, corrected 232,846, correction +7,894 GWh; locator values: 224.95; 232.85; 2024: corrected minus raw = +7,895 GWh; sum of the published monthly corrections = +7,894 GWh (the two differ by +1 GWh because some monthly rows do not reconcile exactly)
- SRC_2c622d61f6e8 | records.csv, dataset correction_climatique_grdf, mois_annee=2024-01-01, columns consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf | January 2024: raw 40,429, corrected 40,524, correction +94 GWh
- SRC_dc100a94ccc0 | SourceGuide.txt, line 4 | Keep the publisher's column names, reference periods and provisional/final version field

## e9d24cbb-2e8c-409e-b4c7-4d9a94d35a25

Use scenario 7, which the paper calls the most pragmatic: walking followed by motorcycle and then vehicle transport. It represents a journey in which, from a residence, a person will first walk across areas where no road network or motorcycle passable path exists (with variable walking speeds depending on the land cover type); then take a motorcycle at the nearest motorcycle passable path or rural road to the nearest higher-class road from where the person will take a vehicle to town.

### Evidence
- SRC_4a8d9f329087 | kenya.pdf, page 10, section 'Travel scenarios' | scenario 7 = most pragmatic; combined journey: walk, motorcycle, then vehicle

## eaa5b884-3b36-418f-bbdc-aee93646a5df

The circles in the position drawing are CAD symbols with a fixed radius of 10 cm (0.10 m), drawn at each tree position for CAD export, according to the register metadata; measured from the 200 supplied polygons in EPSG:2056 they come out at about 0.10 to 0.14 m because of coordinate rounding. No. It is not a measured trunk radius: the symbol is the same for every tree, and the register has no trunk-size field.

### Evidence
- SRC_277c7db645d0 | position-symbol-view.geojson, all features, polygon area in EPSG:2056 | equivalent radius 0.103 to 0.137 m
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Darstellung des Baumstandortes als Kreis (10cm ...' | Position-symbol layer: the tree location drawn as a circle of fixed radius for CAD expor
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 2, sentence 'Model/drawing results are not verified present-day ...' | Model/drawing results are not verified present-day physical measurements

## eb209d73-d2fa-4fa5-931e-88af42ce631f

No. The Dataset node's bounding box spans only 6.05 m by 8.47 m (x 25497748.5 to 25497754.549, y 6676278.095 to 6676286.565 in EPSG:3879) and fully contains only 1 of the 2,980 Building envelopes. The records actually span x 25497159.751 to 25500291.207 and y 6672444.921 to 6676865.235 (about 3.1 km by 4.4 km), so fit the map to an envelope computed from the Building records instead.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, label Dataset, properties_json bbox_min_x..bbox_max_z | Dataset bbox x 25497748.5-25497754.549, y 6676278.095-6676286.565; locator values: 6.05; 8.47; 2,980; 3879
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, labels_json contains exact label Building, properties_json bbox_min_x/y/z, bbox_max_x/y/z | records span x 25497159.751-25500291.207, y 6672444.921-6676865.235; locator values: 2,980
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Source identity, match metadata, reported heights, envelope coordinates and ...

## eb520e72-c648-428a-9d46-975f26d62b66

That label covers 1,123,896 class-1 records in Survey.laz (14,870 of them withheld). No, the classification does not support calling them trees: SurveyMetadata.xml defines class 1 as "Processed, but Unclassified" and its class list has no vegetation or tree class, so these are returns that were not assigned to any specific class rather than identified vegetation, and a return is not an individual tree.

### Evidence
- SRC_43a81f2c544c | Survey.laz, point records, classification = 1, Z field | class 1: 1,123,896 records (14,870 withheld); Z 2.95 to 848.75 ftUS
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, lidar/lasinfo/lasclass (clascode 1) | class 1 = Processed, but Unclassified
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 'USGS minimum classification definitions' | USGS minimum classification definitions:1 processed but unclassified;2 bare ear…; locator values: So the 1,123,896 class-1 records cannot be labelled trees: class 1 is a residual 'processed, but unclassified' bin that mixes whatever was not put in another class (vegetation, buildings, vehicles, st …

## ebc720ee-6186-4357-b812-a8ce8669b930

In 2023, residential gas use was 10.68 MWh per delivery point in Ile-de-France (24,748,592.78 MWh over 2,318,107 points) and 7.73 MWh per delivery point in Bretagne (3,911,369.02 MWh over 506,287 points). With Bretagne as the baseline, Ile-de-France is 38.19% higher (2,950.6 kWh per point).

### Evidence
- SRC_d760112284e3 | records.csv, dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2023, libelle_region_administrative=BRETAGNE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | BRETAGNE 2023 Résidentiel: 3,911,369.022 MWh, 506,287 points; locator values: 7.73; 2023: ILE-DE-FRANCE 10.68 MWh per point vs BRETAGNE 7.73 MWh per point; ILE-DE-FRANCE is 38.19% higher than BRETAGNE (BRETAGNE baseline; difference 2.95 MWh = 2,950.6 kWh per point)
- SRC_d760112284e3 | records.csv, dataset consommation-annuelle-de-gaz-par-region-et-code-naf, annee_consommation=2023, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel, columns consommation_annuelle_en_mwh and nombre_points_de_livraison | ILE-DE-FRANCE 2023 Résidentiel: 24,748,592.780 MWh, 2,318,107 points; locator values: 10.68
- SRC_f96336b9f842 | DatasetMetadata.json, fields nombre_points_de_livraison, consommation_annuelle_en_mwh; metas.default.description | Consommation annuelle de gaz par région et code NAF (depuis 2018)
- SRC_dc100a94ccc0 | SourceGuide.txt, line 2 | The annual regional/NAF tables and monthly climate-correction tables have different unit

## ec451de6-5a7c-4394-a169-89cb228e3be0

No resampling is needed: cape_town_2020.tif and cape_town_2021.tif share CRS EPSG:4326, the same 8,379 x 10,646 grid of 1/12000-degree cells and an identical transform, cut from the same parent-tile window (col_off 3686, row_off 5655), so they are already cell-aligned for a cell-by-cell comparison. The algorithm change (V1.0.0 for the 2020 v100 edition, V2.0.0 for the 2021 v200 edition) does not prevent alignment; it means label differences can reflect the method as well as the landscape.

### Evidence
- SRC_07b71d116ce1 | DERIVATION.json, derivations[key=cape_town_2020].window | col_off 3686, row_off 5655, 8379x10646; locator values: 1.0; 4326; 12000; … a grid question; the algorithm change (V1.0.0 for 2020 vs V2.0.0 for 2021) does not stop alignment but limits interpretation: label differences can reflect method as well as landscape; … the 2020 (algorithm V1.0.0) and 2021 (algorithm V2.0.0) editions were made with different classification algorithms, so these differences are map-label differences, not proof of real …
- SRC_07b71d116ce1 | DERIVATION.json, derivations[key=cape_town_2021].window | col_off 3686, row_off 5655, 8379x10646; locator values: 2.0
- SRC_64eab3416b2b | cape_town_2020.tif, TIFF transform, CRS and raster shape | 2020: 8379 x 10646 cells, EPSG:4326, cell 1/12000 degree; same grid as the other crop = True
- SRC_1c7414e9a264 | cape_town_2021.tif, TIFF transform, CRS and raster shape | 2021: 8379 x 10646 cells, EPSG:4326, cell 1/12000 degree; same grid as the other crop = True
- SRC_c0bd49744fb1 | ProductNotes.txt, section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, so a change in map...; locator values: 1.0
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## eccb78f2-a4c8-4dba-b1bb-2f7c9c84fe83

Section 3.1 Internet Access (PDF page 11) reports 819 million hits and 7.4 million unique visitors for 2024, while section 6 Summary and Conclusions (PDF page 23) reports 963 million hits and 6 million unique visitors up to December 2024. This PDF does not settle which pair is correct, because it never reconciles the two; the abstract's 'more than 7.4 million users and over 800 million hits' (PDF page 5) is closer to section 3.1 and the conclusions' 6 million visitors equals the 2023 figure, but these are hints, not a resolution.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'In 2024, PVGIS has had 819 million ...' | 819 million hits and 7.4 million unique visitors in 2024; locator values: 3.1
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 23 (printed p. 21), section 6 Summary and Conclusions, sentence 'It again registered strong internet traffic, with ...' | 963 million hits and 6 million unique visitors
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 11 (printed p. 9), section 3.1 Internet Access, sentence 'The number of hits went down from ...' | The number of hits went down from 1 billion and up from 6 million in number of visi...; locator values: 3.1
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 5 (printed p. 3), section Abstract, sentence 'In 2024 the use of PVGIS continued ...' | ...een in the previous years, with more than 7.4 million users and over 800 million hi...

## ecf3cf0d-7121-41b7-a3eb-dde09d78a388

No. calendar.txt in seremban_a.zip and seremban_b.zip has all seven day flags set to 1, but start_date 20261103 and end_date 20261103 limit service to Tuesday 3 November 2026. Tomorrow (Wednesday 4 November 2026) is outside that range and there is no calendar_dates.txt, so these timetables do not define any service for it; the feeds are historical scheduled snapshots.

### Evidence
- SRC_625739440a7f | seremban_a.zip, calendar.txt, service_id=Bas.my | days 1111111, start_date 20261103, end_date 20261103
- SRC_e4d02c4824ef | seremban_b.zip, calendar.txt, service_id=Bas.my | days 1111111, start_date 20261103, end_date 20261103
- SRC_fba9b1d4b960 | SourceGuide.md, paragraph 'Seremban' | historical scheduled snapshots, not real-time predictions

## eda74293-9623-40e7-96b5-631566291e4e

They should check service day Saturday 7 November 2026, not Sunday 8 November 2026: times beyond 24:00 belong to the service day on which the trip starts. Trip 02-BEG--74-T2-3084 (service_id T2_1) is active on Saturday 7 November 2026, and it is not active on the next calendar date.

### Evidence
- SRC_d06cdc5bef2e | stop_times.txt, trip_id=02-BEG--74-T2-3084, stop_sequence=1, departure_time | first stop 11120 departs 26:38:00
- SRC_d06cdc5bef2e | stop_times.txt, trip_id=02-BEG--74-T2-3084, stop_sequence=27, arrival_time | stop 11214 arrives 27:49:00
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 2 | Hours beyond 24 extend the same service day.
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 3 | Use the agency time zone.

## ee1d88fb-cfcd-4e76-b9c5-5d5468a4b000

The CSV's actual HVAC_Efficiency minimum is 0.3 and maximum is 4.5, against the documented range of 0.45 to 4. 30,960 rows fall below 0.45 (values 0.3 to 0.4) and 162,061 rows fall above 4 (values 4.1 to 4.5), so 193,021 of the 812,636 rows lie outside the documented range.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, column HVAC_Efficiency (K), lines 2-812,637 | min 0.3, max 4.5; 30,960 < 0.45, 162,061 > 4; locator values: Rows below 0.45: 30,960; rows above 4: 162,061; outside in total: 193,021 of 812,636 rows; inside (inclusive bounds): 619,615
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A12 and D12 | HVAC_Efficiency range given as '0.45 to 4' in the Unit column

## ee3dff0a-88d2-4b97-9d5f-da624fd0154a

Within the North quay study, 3,050,313 actual point records are selected (polygon boundary included), of which 1,152,209 (37.77%) have classification code 2.

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700; locator values: 37.77; 1,152,209; 3,050,313
- SRC_f0fbee606ae6 | survey.laz, point records X/Y on or inside North quay study, classification field | 3,050,313 records in North quay study
- SRC_4d4d5999b8ba | Analysis.md, paragraph 4 ('Raw height differences retain...') | for point selections include polygon boundaries and exclude hole interiors. Count act

## ee60e635-6d1b-42d6-a56d-d47a507b2bae

The highest recorded daily demand (cnt) was on 15 September 2012 (Saturday), with 8,714 rentals in total, of which 3,160 (36.26%) were casual and 5,554 (63.74%) registered. These are counts of rentals (the Readme defines cnt as the 'count of total rental bikes including both casual and registered') and the files have no customer identifier, so they are not unique visitors.

### Evidence
- SRC_7824dbf4af25 | day.csv, dteday=2012-09-15, columns casual, registered, cnt | cnt 8714, casual 3160, registered 5554; locator values: Casual share = 3,160 / 8,714 = 36.26%; registered share = 63.74%
- SRC_9653e8986c3b | hour.csv, dteday=2012-09-15, instant 14828 to 14851, hr and cnt columns | 24 hourly rows, hr 0-23, cnt 8,714
- SRC_486d9b9703eb | Readme.txt, section Dataset characteristics, field cnt | cnt: count of total rental bikes including both casual and registered

## eedab589-9360-484b-ad87-5480cc248aaf

No. OSM relation 64489 is tagged operator=Korkeasaaren eläintarha and leisure=park, but it has no access, fee or opening_hours tag, so this record alone cannot establish that it is an unrestricted public park; absent tags are unknowns, not evidence of open access.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=osm:relation/64489, properties_json (osm_* and other_tags) | tags operator=Korkeasaaren eläintarha, leisure=park, type=multipolygon
- SRC_37c01579003b | SourceGuide.md, paragraph 3 | Missing properties are not zero or negative observations.
- SRC_37c01579003b | SourceGuide.md, paragraph 1 | It is not a new municipal survey.

## ef3377fa-d65a-4382-adaf-c18ee8247cf2

No. Manhole covers, grilles and gratings were flush with the pavement at 94.32% of stops (NCA1), whereas 38.2% of tree surrounds were uncovered or not flush, i.e. about 61.8% compliant (NCA2), so tree pits were in clearly worse condition.

### Evidence
- SRC_4007ccef1d66 | burgos.pdf, page 12, section 'Non-critical Requirements' | 94.32% of the stops have manhole covers, grilles, and gratings that are flush with th…; However, a significant percentage of tree surrounds (38.2%), as shown in Fig 13, are …
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement NCA.1 | NCA.1 (non-critical, access to stop): Gratings and manhole cover flush with flooring
- SRC_4007ccef1d66 | burgos.pdf, page 8, Table 3, requirement NCA.2 | NCA.2 (non-critical, access to stop): Tree trenches covered or flush with pavement

## efd50e33-9875-4550-a8a3-32819f631a73

The bounding rectangle of OSM relation 64489 is 821.80 m by 519.53 m in EPSG:3879, which is 42.70 ha. The bounding rectangle of OSM relation 76186 is 248.21 m by 293.83 m in EPSG:3879, which is 7.29 ha. These are rectangular envelopes for map layout only, not the actual mapped (green-space) areas of the features.

### Evidence
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=osm:relation/64489, properties_json bbox_min_x/y, bbox_max_x/y | envelope 821.80 x 519.53 m; locator values: 42.70
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=osm:relation/76186, properties_json bbox_min_x/y, bbox_max_x/y | envelope 248.21 x 293.83 m; locator values: 7.29
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=osm:relation/64489, properties_json (osm_* and other_tags) | tags operator=Korkeasaaren eläintarha, leisure=park, type=multipolygon
- SRC_37c01579003b | SourceGuide.md, paragraph 1 | Missing exported geometry outside this subset is not evidence of absent real-world ...
- SRC_022c9f4ad7d0 | helsinki_graph.sqlite, table nodes, original_id=osm:relation/76186, properties_json (osm_* and other_tags) | tags natural=wood, access=yes, hoitoluokitus_viheralue=C1, type=multipolygon

## efe36c44-78a2-492d-8182-da2d8b11fcf5

The minimum modelled time from the Williams St entrance (vic:rail:FGS_EN1) to platform 1 (stop 10920) is 90 seconds (1 minute 30 seconds) without mode restrictions (escalator 30 + fare gate 18 + stairs 42) and 330 seconds (5 minutes 30 seconds) on the model without stairs (modes 1, 5, 6 and 7): walkway 66 + walkway 66 + lift 60 + fare gate 18 + lift 120.

### Evidence
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:FGS_EN1_vic:rail:FGS_DP1_escalator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_stairs_1 | vic:rail:FGS_EN1 -> 10920 legs total 90 s
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:FGS_EN1_26168_walkway_1, vic:rail:FGS_LII_26168_walkway_1, vic:rail:FGS_LII_vic:rail:FGS_DP1_elevator_1, vic:rail:FGS_DP1_vic:rail:FGS_CN1_fare_gate_0, vic:rail:FGS_CN1_10920_elevator_1 | vic:rail:FGS_EN1 -> 10920 legs total 330 s
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native traversal secon
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## f0432119-5362-4241-96e2-9e4f81caf9ba

No. On the step-free model, going out from platform 2 (stop 11229) to the Station St entrance (vic:rail:BON_EN3) takes a minimum of 36 seconds, but coming back takes 162 seconds (2 minutes 42 seconds). The times differ because pathway records are directed and only is_bidirectional = 1 records can be used in reverse.

### Evidence
- SRC_4777e72e4288 | pathways.txt, pathway_id 11229_vic:rail:BON_EN3_walkway_0 | 11229 -> vic:rail:BON_EN3 legs total 36 s
- SRC_4777e72e4288 | pathways.txt, pathway_id vic:rail:BON_BR1_vic:rail:BON_EN3_walkway_1, vic:rail:BON_BR1_vic:rail:BON_LI2_walkway_1, vic:rail:BON_LI2_11229_elevator_1 | vic:rail:BON_EN3 -> 11229 legs total 162 s
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 1 | use directed links, reversing only bidirectional records.
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 3 | Our hypothetical model without stairs permits 1,5,6,7; it uses native traversal secon
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## f10ceec8-2d9d-4c8d-84d6-2a6d7d9da65b

No. For PVGIS 5.2.1 the report says "However users can continue to use PVGIS 5.2." (PDF page 9) and "Currently, both PVGIS 5.2.1 and 5.3 (default) are available online, and PVGIS 5.1 is decommissioned." (PDF page 13), so it remains available. For PVGIS 5.1 the report says "Following the introduction of version 5.3 in 2024, access to PVGIS 5.1 was removed both from the GUI and the API." (PDF page 9), so it is the version that can no longer be used.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 9 (printed p. 7), section 2.2 Software, sentence 'However users can continue to use PVGIS ...' | However users can continue to use PVGIS 5.2.
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 13 (printed p. 11), section 3.3 PVGIS 5.3 Release, sentence 'Currently, both PVGIS 5.2.1 and 5.3 (default) ...' | Currently, both PVGIS 5.2.1 and 5.3 (default) are available online, and PVGIS 5.1 i...
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 9 (printed p. 7), section 2.2 Software, sentence 'Following the introduction of version 5.3 in ...' | ...of version 5.3 in 2024, access to PVGIS 5.1 was removed both from the GUI and the A...

## f187afa6-914f-4bb7-9ec8-c59858e18ba0

No. The CSV contains only a timestamp and anonymous client columns (MT_003, MT_057, MT_125, MT_162, MT_200, MT_279, MT_347 and MT_370), and the publisher metadata lists no variables or demographics and describes the clients only as points/clients. So the clients cannot be identified as municipal offices or mapped to wards from the supplied fields; that would need an external key.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, header row (line 1) | only timestamp and anonymous MT_ client columns
- SRC_320634154ffe | PublisherMetadata.json, data.variables, data.demographics, data.abstract | variables [], demographics []; abstract: 370 points/clients
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## f1a37565-28bb-4012-b3e1-fdfdb369117f

Eastern blocks study has the higher admissible 95th percentile of DSM-DTM (0-30 m, NumPy linear): 11.56 m, against 10.31 m for North quay study. North quay study has the larger raw DSM-DTM >= 6 m area: 19,654.38 m² (exactly 19,654.375 m²), against 15,779.44 m² (exactly 15,779.4375 m²) for Eastern blocks study.

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study polygon geometry, EPSG:27700; locator values: 11.56; 15,779.4375; … p95: Eastern blocks study (11.56 m vs North quay study 10.31 m); Larger raw >= 6 m area: North quay study (19,654.38 m² (exactly 19,654.375 m²) vs Eastern blocks study 15,779.44 m² (exactly 15,779.4375 m²))
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=95c4250e-0f5e-451e-ae3b-43e00d23d466 (properties.name=North quay study) | North quay study polygon geometry, EPSG:27700; locator values: 10.31; 19,654.375
- SRC_6341327af7f5 | surface.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | DSM-DTM values for p95; North quay study: 314,470 of 1,300,914 selected pixels >= 6 m
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 155-1128, cols 1016-2740 (pixels centred in North quay study) | terrain values subtracted for North quay study
- SRC_6341327af7f5 | surface.tif, band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | DSM-DTM values for p95; Eastern blocks study: 252,471 of 1,498,523 selected pixels >= 6 m
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | terrain values subtracted for Eastern blocks study
- SRC_4d4d5999b8ba | Analysis.md, paragraph 3 ('For raster analysis, read...') | pixels are selected when their centre is on or inside the polygon, hole interiors exc

## f27784c0-7359-4cbc-8975-f580db5b978e

No. A circle derived from the recorded crown diameter (kronedurch, 'Krone Durchmesser in m') is a hypothetical modelled footprint, not the measured shaded ground area at noon, which would also depend on sun position, tree height and crown shape. The supplied geometries are single points (gml:PointPropertyType) marking each tree's recorded location, not crown or canopy polygons, and the source guide states that question-defined circles are not actual canopy polygons or measured shade.

### Evidence
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:element name=kronedurch, xsd:documentation | kronedurch = Krone Durchmesser in m
- SRC_bcdbe3f3adae | anlagenbaeume.schema.xsd, xsd:element name=geom | geom type gml:PointPropertyType (point)
- SRC_19438b79f2d9 | SourceGuide.txt, paragraph 3 | Question-defined circles and survey rules are explicit hypothetical calculations, not actual canopy polygons, measured shade or municipal policy.

## f317182a-b479-45d6-b7e0-88ac0f5e8600

No. The register metadata says crown diameters are incomplete, irregularly updated and only estimated, and when a tree has no crown diameter the CAD crown drawing uses a default of 8 m, so an 8 m value may be that placeholder rather than a measurement. 13,815 of the 81,142 register records (17.03%) carry kronendurchmesser = 8, and the data do not flag which of them are defaults.

### Evidence
- SRC_6d18ee871a91 | register.geojson, properties.kronendurchmesser=8 | 13,815 records with crown diameter 8 m; locator values: 17.03; 81,142
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Die Kronendurchmesser im Baumkataster sind unvollständig, ...' | Crown diameters in the register are incomplete, irregularly updated and only estimated
- SRC_a906ac21f742 | register-metadata.json, result.sszBemerkungen, sentence 'Bei Bäumen bei denen kein Kronendurchmesser ...' | Trees without a crown diameter are drawn with a default diameter

## f3229933-8a3b-4f24-9d3c-5c1bbcac4cdc

No. Total_Heating_Energy already includes Heating_Energy and Water_Systems_Energy: the ReadMe defines it as 'The total annual energy usage for heating incudle heating and water', and Heating_Energy plus Water_Systems_Energy reproduces it within 0.01 in all 812,636 data rows. Adding Total_Heating_Energy to them as well would count those components twice (on CSV line 2, 13,009.29 + 13,009.28 = 26,018.57 kWh/year, about 2.00 times the reported total), so use Total_Heating_Energy alone (kWh/year) or the components alone, never both.

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 2, columns Heating_Energy, Water_Systems_Energy, Total_Heating_Energy | Heating_Energy=9548.84, Water_Systems_Energy=3460.44, Total_Heat…; locator values: 2.00; Calculated minus reported = -0.01; reported minus calculated = 0.01 (reproduces the total within 0.01); … check on all 812,636 data rows: |calculated − reported| ≤ 0.01 in 812,636 rows; largest absolute gap 0.01
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A24 and E24 | Water_Systems_Energy: Energy consumption related to water systems, including hea; locator values: 2.00
- SRC_89ab1f7a4441 | ReadMe_21022024.xlsx, sheet ReadMe, cells A27 and E27 | Total_Heating_Energy: The total annual energy usage for heating incudle heating; locator values: … the data confirm it (812,636 of 812,636 rows match within 0.01)

## f35043c9-58dd-4105-88cf-58c7bd546ed5

Use the recorded rows for the mean of observed demand; the per-date figure holds only under the hypothetical that an absent hour had zero rentals, which the sources do not state. At hour 17 on working days there are 499 recorded hourly rows (total cnt 262,120) and 500 working dates, so the mean over recorded rows is 262,120 / 499 = 525.29 rentals, while the mean over every working date, treating an absent hour as zero, is 262,120 / 500 = 524.24. The denominators differ because 1 working date (29 October 2012) has no hour-17 row.

### Evidence
- SRC_9653e8986c3b | hour.csv, workingday=1 and hr=17, cnt column | 499 rows, sum cnt 262,120; locator values: Mean over recorded rows: 262,120 / 499 = 525.29; … date, treating an absent hour 17 as zero: 262,120 / 500 = 524.24
- SRC_7824dbf4af25 | day.csv, workingday=1 | 500 dates
- SRC_9653e8986c3b | hour.csv, dteday=2012-10-29, hr column | 1 hourly row, hr 0; no row with hr=17
- SRC_7824dbf4af25 | day.csv, dteday=2012-10-29, instant 668, workingday column | workingday = 1

## f41b77bf-0b32-4e6b-af44-046948e232d3

The Pareto-optimal workbook rows when minimising both Y1 and Y2 are worksheet row 28 (Y1 = 6.01, Y2 = 10.94) and worksheet row 26 (Y1 = 6.07, Y2 = 10.9); every other configuration is dominated.

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 26, 28, columns I:J | 2 Pareto-optimal rows (Y1, Y2); locator values: 6.01; 10.9
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## f592d5ac-d144-4de5-be9b-f897f9b74948

Trip 02-BEG--74-T2-3076 departs stop 11120 (Belgrave Station) at 23:42:00 and arrives at stop 11213 (Flinders Street Station) at 24:51:00, so the scheduled end-to-end trip is 4,140 seconds (69 minutes). Yes, the arrival falls on the following calendar date: 00:51:00 local time on Sunday 8 November 2026, because hours beyond 24 extend the service day of Saturday 7 November 2026.

### Evidence
- SRC_d06cdc5bef2e | stop_times.txt, trip_id=02-BEG--74-T2-3076, stop_sequence=1, departure_time | first stop 11120 departs 23:42:00; locator values: 11213; Scheduled end-to-end time = 24:51:00 - 23:42:00 = 4140 s (69 min 0 s) = 4140 seconds
- SRC_d06cdc5bef2e | stop_times.txt, trip_id=02-BEG--74-T2-3076, stop_sequence=27, arrival_time | stop 11213 arrives 24:51:00
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 2 | Hours beyond 24 extend the same service day.
- SRC_acc30d17ad8d | ReadingGuide.txt, Reading conventions, sentence 3 | Use the agency time zone.

## f5bf4d23-d35d-41e5-ad96-a32ba035d284

There are 743 DLR rows with Height code 4, and their raw Act_height ranges from 15 to 19.5. No, that does not support reading the code as a 4-metre measurement: the recorded heights lie well away from that value, so Height is a class code whose meaning the supplied sources do not document.

### Evidence
- SRC_3670aa7c7878 | DLR.json, Height = 4, Act_height | 743 records; Act_height 15 to 19.5
- SRC_2c9766a7c172 | DLR_metadata.json, result.notes | A dataset containing trees in the DLR area in 2019. This dataset is only a partial representation of the actual tree count within DLR and contains fields such as Location, Species, Height, Spread, Trunk and Age. Please note this data is for information purposes only and may not be an exact represen…
- SRC_36c9e32d5795 | Analysis.md, paragraph 4 | Report the recorded numerical statistic without inventing unit conversions or undocumented class-code meanings.

## f5de2d14-45f9-4aab-92f6-aa963cbe2c0f

MT_347's last positive value is at 2014-12-18 12:45:00 (7.36 kW), followed by 1,293 zero rows (about 13.5 days) to the end of the file. No, it cannot be called a confirmed closure date: the file and metadata contain no closure or status information, and zeros are also used as fill, and MT_347 earlier had a longer run of 43,044 zero rows (2012-12-07 00:30:00 to 2014-02-28 09:15:00) after which readings resumed.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_347, timestamp 2014-12-18 12:45:00 (line 138964) | MT_347 last positive value: 7.36 kW; locator values: 13.5; 1,293
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_347, timestamp 2012-12-07 00:30:00 to 2014-02-28 09:15:00 (lines 67779-110822) | MT_347 longest interior zero run: 43044 rows
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column MT_347, timestamp 2012-01-01 00:15:00 (line 35042) | MT_347 first positive value: 7.36 kW
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 3, sentence 2 to sentence 3 | Some clients were created after 2011. In these cases consumption were considered zero.
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## f622b025-c963-4750-bd59-080f3e41a6bd

No. The first timestamp is 2011-01-01 00:15:00 and the last is 2015-01-01 00:00:00, so 2015 has a single row. Because the series starts at 00:15, each label marks the end of its quarter-hour, so the 2015-01-01 00:00:00 row closes the last quarter-hour of 2014; the 2015 year label covers no 2015 consumption period.

### Evidence
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, column timestamp, lines 2 and 140257 | first 2011-01-01 00:15:00, last 2015-01-01 00:00:00
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## f6242c9d-7cd8-4d83-b10a-0774d0976844

Central Library's current rating went from C2 in 2023 to D2 in 2025, and its electricity intensity rose from 158.34 to 259.07 kWh/m²/yr, a change of 100.73 kWh/m²/yr (+63.62%). No, the rating alone cannot tell us the amount of energy used: it is a band label the files do not define, and an amount needs the floor area (2,013 m²) times the intensities, which gives a heating-plus-electricity proxy of 555,608.13 kWh/yr in 2023 and 878,493.33 kWh/yr in 2025.

### Evidence
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Central Library (line 12), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Central Library 2025: D2, 2,013 m², heat 177.34, elec 259.07; locator values: 878,493.33; … 158.34 -> 259.07 kWh/m²/yr, change 100.73 kWh/m²/yr (+63.62%); heating intensity 117.67 -> 177.34, change 59.67 kWh/m²/yr (+50.71%); heating-plus-electricity proxy 555,608.13 -> 878,493.33 …
- SRC_132890ec7ad3 | certificates-2023.csv, Building=Central Library (line 12), Current Rating, Total m², Heating, Electricity, kgCO2 indicator | Central Library 2023: C2, 2,013 m², heat 117.67, elec 158.34; locator values: 555,608.13

## f66e1f41-d46a-44e1-861e-b8002e9ebc36

The raw maximum DSM-DTM difference in the Eastern blocks study is 415.25 m, and 2,148 of its 1,498,523 selected pixels fail the 0-30 m admissibility rule (2,145 below 0 m and 3 above 30 m). For the Eastern blocks study, after that filter, the admissible 95th percentile of DSM-DTM (0 to 30 m inclusive, 1,496,375 pixels, NumPy linear) is 11.56 m.

### Evidence
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study polygon geometry, EPSG:27700; locator values: 11.56; 415.25; 2,145; 2,148; 1,496,375; 1,498,523
- SRC_6341327af7f5 | surface.tif, band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | raw max 415.25 m; 2,148 pixels outside 0-30 m; DSM-DTM values for p95
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | terrain values subtracted for Eastern blocks study
- SRC_4d4d5999b8ba | Analysis.md, paragraph 4 ('Raw height differences retain...') | admissible statistics retain 0 <= DSM-DTM <= 30 m inclusive, with no clipping or repl

## f6c07c4f-204b-498f-864b-52a584c1dd63

2008/2009 has the largest recorded maximum kVA in this file, 1,897,005 kVA. Maximum kVA is a peak (apparent) power value measured in kVA, not energy; energy sold is a separate quantity measured in kWh.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells B32 and A32 | maximum kVA 2008/2009 = 1,897,005 kVA
- SRC_fc4cf6b1c950 | data-dictionary-for-electricity-usage-file.pdf, page 1, entry 'Maximum kVA' | definition of 'Maximum kVA'

## f6c2f79b-cab0-4b48-b1f4-885331caf0c6

Treating the 4 returned parcel pieces of CG81TDJ17AXG as non-overlapping, their bdg_cover_ratio values sum to 0.998268 = 99.83% coverage, which leaves (1 - 0.998268) x 4,002.485 m² = 6.93 m² of its 4,002.49 m² (4,002.485 m² at three decimals) projected EPSG:2154 footprint outside them.

### Evidence
- SRC_19befa46a111 | Buildings.geojson, feature id=CG81TDJ17AXG, geometry | CG81TDJ17AXG footprint 4,002.49 m² (4,002.485 m² at three decimals) in EPSG:2154; locator values: 0.998268; 6.93; 99.83
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=CG81TDJ17AXG].plots | 4 plots; largest 59350000MP0409 ratio 0.9772
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=CG81TDJ17AXG].plots[id=59350000MP0409].bdg_cover_ratio | bdg_cover_ratio = 0.9771725492677168
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=CG81TDJ17AXG].plots[id=59350000MP0359].bdg_cover_ratio | bdg_cover_ratio = 0.014402573377287268
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=CG81TDJ17AXG].plots[id=59350000MP0360].bdg_cover_ratio | bdg_cover_ratio = 0.0051510169170609155
- SRC_73c107c36dd2 | BuildingDetails.json, [rnb_id=CG81TDJ17AXG].plots[id=59350000MP0361].bdg_cover_ratio | bdg_cover_ratio = 0.0015422380379971053
- SRC_e0d7a21e2e5b | SourceGuide.txt, paragraph 3, sentence 6 | "bdg_cover_ratio is the share of the building covered by that parcel, not the share of parcel area built on."

## f7150f4c-4be0-4fdd-9a80-3ed1371bf09e

No. The supplied workbooks hold energy, maximum demand, loss and customer-count fields plus FBE claims, but no revenue, tariff or price field, so actual billing revenue for 2018/2019 cannot be calculated; one concrete missing input is the electricity tariff for 2018/2019 (the price per kWh, by customer category). The catalogue lists 'EThekwini electricity use and revenue (1996 - 2019)' (electricity-customers-and-revenue.xlsx) and 'EThekwini Electricity Tariff Booklet 2018_2019.pdf' (electricity-tariff-booklet-2018_2019.pdf), but those files are not supplied.

### Evidence
- SRC_2c00a653a45a | electricity-use-ethekwini.xlsx, sheet Sheet1, cells A1:K1 | header row: no revenue, tariff or price column
- SRC_e7bcea2ef31f | CatalogueRecord.json, resources[2].description (EThekwini electricity use and revenue (1996 - 2019)) | catalogue resource 'EThekwini electricity use and revenue (1996 - 2019)'
- SRC_e7bcea2ef31f | CatalogueRecord.json, resources[5].description (EThekwini Electricity Tariff Booklet 2018_2019.pdf) | catalogue resource 'EThekwini Electricity Tariff Booklet 2018_2019.pdf'
- SRC_a33bc3a02572 | SourceGuide.txt, inventory note, sentence 5 | A resource mentioned in catalogue metadata is not necessarily a supplied file.

## f73f91fd-304f-443f-a1bb-34e790d015d5

Grouping by X1 to X5 gives 12 distinct templates, each containing 64 configurations (4 orientations in X6 x 16 glazing area/distribution pairs in X7 and X8).

### Evidence
- SRC_5d3e57420268 | ENB2012_data.xlsx, sheet Φύλλο1, rows 2 to 769, columns A:E | 12 distinct X1..X5 templates
- SRC_ef090e9a42da | SourceGuide.txt, paragraph 2 | variable definitions; no compass legend or unit; simulation alternatives

## f7fd9ad1-01d5-40ab-8432-285d4a67a741

In the 2021 v200 map, 4,492,815 cells inside the City of Cape Town boundary are labelled Tree cover, covering 320.0 km². That is a count of 10 m map cells, not of individual objects: ProductNotes says class codes are not individual-object counts, and a Tree cover cell only means tree cover of at least 10%, so one cell can contain many trees or only part of one.

### Evidence
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10): 4,492,815 cells, 320.00 km²
- SRC_c0bd49744fb1 | ProductNotes.txt, section 2 (Classification values) | Codes identify classes; they are not probabilities or individual-object counts.
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## f8dc0d2c-c554-4528-9993-e1fc36189b24

No. The workbook (AR_Ruum sheet, row 12) requires the room area 120_Pindala as Base Quantities NetFloorArea of type IfcAreaMeasure, but none of the model's 285 IfcSpace entities has an IfcElementQuantity, and the export header shows 'IFC Base Quantities: Off'. The area is supplied only as the custom property AR_Ruum.120_Pindala, an IfcLabel text value with a decimal comma (for example '63,8' on space 119).

### Evidence
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, row 12 (B12:F12) | 120_Pindala: Base Quantities / NetFloorArea / IfcAreaMeasure, example 20
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, header FILE_DESCRIPTION, 'Option [IFC Base Quantities]' | IFC Base Quantities: Off
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #7653 AR_Ruum of IfcSpace #7627 '119', property 120_Pindala | 119 120_Pindala = '63,8' (IfcLabel)

## f9e5f375-f345-43f4-b72e-9c70d9980903

There are 104 distinct address IDs among the 105 supplied address rows, so the postage bill is 104 x €2.40 = €249.60. One letter per address row would cost 105 x €2.40 = €252.00, so deduplicating saves €2.40 (repeated address ID: 59350_9427_00059).

### Evidence
- SRC_c49f7085fa41 | Records.json, all objects, addresses[].id | 105 address rows, 104 distinct address ids; locator values: 00059; 9427; 59350; Postage, one letter per distinct address ID: 104 x €2.40 = €249.60; One letter per address row would cost 105 x €2.40 = €252.00; deduplicating saves €2.40 (1 letter(s))

## fa8d0b7d-6bb4-484c-8274-e10e3678c3a8

No. The dictionary defines Date_Releve as the date of the latest DHP (diameter) measurement and Date_Plantation as the planting date 'when available', so Date_Releve records when the tree was last measured, not when it was planted. In current.csv, Date_Plantation is blank in 134,303 of 336,295 records (134,198 of them have a Date_Releve), and where both dates exist Date_Releve falls on the planting day in only 83,120 of 201,957 records (and before planting in 229), so filling the blanks with Date_Releve would make trees look younger than they are; leave those ages unknown instead.

### Evidence
- SRC_0de361fa3c73 | current.csv, columns Date_Releve and Date_Plantation | Date_Plantation blank 134,303; Date_Releve blank 140; locator values: 83,120; 134,198; 201,957; 336,295
- SRC_38ac8a9325e9 | dictionary.pdf, page 3, Dictionnaire des données, field Date_relevé | Date_relevé: La date de la dernière prise du DHP.
- SRC_38ac8a9325e9 | dictionary.pdf, page 3, Dictionnaire des données, field Date_plantation | Date_plantation: Date de la plantation de l’arbre, lorsque disponible.

## fab66d3f-c69a-4a7c-968c-88f2d79ef392

No. Room 3-1's AR_Ruum.125_Turvatsoon value is 'Undefined', the same as on 284 of 285 spaces, which means no security zone has been assigned, not that access is unrestricted or public. The requirements workbook says the zone is assigned according to the building's security concept, and no security concept or access policy is supplied, so public access cannot be inferred.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 120_Pindala, 115_Kategooria, 125_Turvatsoon, 722 | 3-1: area label '25,2', flat '3'
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcPropertySet #10620 AR_Ruum of IfcSpace #10599 '3-1', property 125_Turvatsoon | 3-1 125_Turvatsoon = 'Undefined'; same on 284 of 285
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, row 13 (F13, L13) | 125_Turvatsoon example 'Punane', set by security concept

## fbb9044e-eacf-45b8-b467-931f7df885af

On Tuesday 3 November 2026, the first scheduled departure from Nilai Sentral to KLIA2 is the 04:45 N57 from Nilai Sentral (NS_NS), arriving KLIA2 at 05:05, and the last is the 23:25 N57 from Nilai Sentral (NS_NS), arriving KLIA2 at 23:45. There are 57 trips in that direction; buses going the other way are excluded.

### Evidence
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705003_T1, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 04:45 NILAI SENTRAL, arr 05:05 KLIA2
- SRC_625739440a7f | seremban_a.zip, stop_times.txt, trip_id=R1705003_T57, stop_sequence 1 (NS_NS) to 21 (KLIA2_KLIA2) | N57 dep 23:25 NILAI SENTRAL, arr 23:45 KLIA2

## fc2b729f-aba4-4fc7-8a38-ade17fa97fd3

The minimum elevation, -732.61 US survey feet (-223.30 m), belongs to a class 7 (Low Noise) record that carries the withheld flag. No, it is not evidence of an underground structure: it is a low noise return flagged as withheld (to be ignored), far below the class-2 ground range of 5.94 to 31.59 US survey feet, so it should be excluded rather than put on the planning map.

### Evidence
- SRC_43a81f2c544c | Survey.laz, public header block min Z; point record with min Z (classification, withheld) | min Z -732.61 ftUS, class 7, withheld True; locator values: 223.30
- SRC_43a81f2c544c | Survey.laz, point records, classification = 2, Z field | class 2 Z 5.94 to 31.59 ftUS
- SRC_736da2a3bcf3 | ReadingGuide.md, paragraph 'USGS minimum classification definitions' | USGS minimum classification definitions:1 processed but unclassified;2 bare earth;7 l
- SRC_ba4d4f7707e8 | SurveyMetadata.xml, lidar/lasinfo/laswheld and lasclass 7 | class 7 = Low Noise; withheld bit used

## fc83f7cb-562a-4927-a1aa-dc6aafc52016

The nonblank postal codes in the supplied address links are 59000, 59160, 59260 and 59800 (1 address row has a blank postal code). All 105 address links record commune INSEE code 59350.

### Evidence
- SRC_c49f7085fa41 | Records.json, all objects, addresses[].city_zipcode | nonblank postal codes 59000, 59160, 59260, 59800; locator values: 59350
- SRC_c49f7085fa41 | Records.json, all objects, addresses[].city_insee_code | city_insee_code 59350

## fd1d8d3c-851e-4ed2-8450-144f1d0ccf25

No. The date in the PVGIS 6 section is when the ICTB approved the modernisation project (July 2024), and mid-2025 is only the goal for releasing PVGIS 6 (PDF page 20). The working API is a web-API running on a development server (PDF page 23), which shows progress, not a launched public service.

### Evidence
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 20 (printed p. 18), section 5 Modernising the PVGIS Code and Launching PVGIS 6, sentence 'This is now being implemented, with the ...' | ...now being implemented, with the goal to release the new version (PVGIS 6 in mid-202...
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 20 (printed p. 18), section 5 Modernising the PVGIS Code and Launching PVGIS 6, sentence 'In July 2024 the ICTB approved the ...' | In July 2024 the ICTB approved the project to completely modernise the PVGIS code.
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 23 (printed p. 21), section 6 Summary and Conclusions, sentence 'The main functionalities for calculating energy production ...' | ...ing energy production are now available via a web-API running on a development serv...
- SRC_bcf6d961527d | PVGIS_Status_Report_2024.pdf, PDF page 21 (printed p. 19), section 5.7 Next Steps and Outlook, sentence 'One of the important remaining issues is ...' | One of the important remaining issues is to finalise the structure of the input dat...

## fdad4079-fa70-40d3-96af-74e2a70a3483

No. 'No missing values' only means there are no blank cells: the publisher fills zeros for clients created after 2011 and for the 01:00 to 02:00 hour of the March clock-change day. So many zeros are placeholders rather than observed zero load (for example the leading zero blocks of MT_003 before its first positive value at 2012-01-01 00:15:00, MT_057 before its first positive value at 2012-01-01 00:15:00, MT_125 before its first positive value at 2012-01-01 00:15:00, MT_347 before its first positive value at 2012-01-01 00:15:00 and MT_370 before its first positive value at 2013-01-01 00:15:00), and the file has no flag that separates them from genuine zero readings.

### Evidence
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 1, sentence 1 | Data set has no missing values.
- SRC_c895480d4a54 | EightClients_CompletePeriod.csv, columns MT_003, MT_057, MT_125, MT_162, MT_200, MT_279, MT_347, MT_370, all rows (lines 2-140257) | zero rows per client: MT_003 35650, MT_057 35673, MT_125 35052, MT_162 45, MT_200 16, MT_279 96, MT_347 107424, MT_370 70329
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 3, sentence 2 to sentence 3 | Some clients were created after 2011. In these cases consumption were considered zero.
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 4, sentence 3 | Every year in March time change day (which has only 23 hours) the values between 1:00 am
- SRC_320634154ffe | PublisherMetadata.json, data.additional_info.summary, line 2, sentence 1 to sentence 2 | Values are in kW of each 15 min. To convert values in kWh values must be divided by 4.

## fddfb6e4-dae0-4c2e-baa6-3396c8ea424d

Within the City of Cape Town boundary, 1,536,061 cells valid in both editions are newly labelled Tree cover in the 2021 v200 map (another class in 2020), and 548,425 cells stopped being labelled Tree cover (Tree cover in 2020, another class in 2021). Their balance is +987,636 cells, which matches exactly the net change in cells labelled Tree cover, from 3,505,179 in 2020 to 4,492,815 in 2021 (+987,636).

### Evidence
- SRC_64eab3416b2b | cape_town_2020.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10) in 2020: 3,505,179 cells; 548,425 stopped being labelled in 2021; locator values: 987,636; 1,536,061; 4,492,815
- SRC_1c7414e9a264 | cape_town_2021.tif, band 1, 8379x10646 window, cells with centre inside City of Cape Town boundary (all_touched=False), value 10 | Tree cover (10) in 2021: 4,492,815 cells; 1,536,061 newly labelled vs 2020
- SRC_c0bd49744fb1 | ProductNotes.txt, section 1 (Product editions and spatial grid) | Different classification algorithms were used for the two editions, so a change in map...
- SRC_58d3e1c9a361 | ReadingGuide.md, paragraph 5 | Numerical convention: use native pixels selected by Rasterio/GDAL all_touched=False.; Area is the sum of WGS84 geodesic pixel areas, not a nominal constant 100 m² per cell.

## fe1de9b3-8097-41f9-9c42-d796263f620e

No, building 0503100000004563 was not built in 2024: use its original construction year 1928 (oorspronkelijkbouwjaar). The 2024 date is tijdstipregistratie 2024-01-03T09:07:50Z, the administrative registration of record version 2, which has been valid since 2023-12-29 (begingeldigheid/documentdatum), not a construction date.

### Evidence
- SRC_535ab8cab643 | 3dbag_page_a.json, features[1] (Building NL.IMBAG.Pand.0503100000004563), attributes oorspronkelijkbouwjaar, begingeldigheid, documentdatum, tijdstipregistratie, voorkomenidentificatie, status | oorspronkelijkbouwjaar = 1928, begingeldigheid = 2023-12-29, documentdatum = 2023-12-29, tijdstipregistratie = 2024-01-03T09:07:50Z, voorkomenidentificatie = 2, status = Pand in gebruik

## fe8da8d5-69d4-4083-8393-fba82b976649

Of the 1200 records with a known planting year in both layers, 57 were planted from 2020 through 2025 inclusive, i.e. 4.75% (park 18 of 805, street 39 of 395).

### Evidence
- SRC_3b4b65dd8e3d | strassenbaeume.gml, all 395 wfs:member features, pflanzjahr | 39 of 395 known pflanzjahr in 2020-2025; locator values: … not null) were planted from 2020 through 2025 inclusive = 4.75%
- SRC_05a9394d05c7 | anlagenbaeume.gml, all 838 wfs:member features, pflanzjahr | 18 of 805 known pflanzjahr in 2020-2025

## fed2222d-b0c1-48e5-848a-475ab4457404

87,139 of the 150,129 inventory records (58.04%) have no planting year (pflanzjahr is null). They are all 72,900 TLM3D_ points, which are derived automatically from laser and aerial data and carry no planting record, plus 14,239 BK_ records from the tree register whose year is not recorded. No. An unknown planting year does not mean a newly planted tree: the null only says the year was not recorded (known years run from 1665 to 2022), and it must be kept as a native null without filling it, as the reading guide says.

### Evidence
- SRC_2af3e1e5670c | inventory.geojson, properties.pflanzjahr is null | 87,139 of 150,129 records lack pflanzjahr; locator values: 58.04
- SRC_2af3e1e5670c | inventory.geojson, properties.pflanzjahr null, grouped by baumnummer prefix (BK_ / TLM3D_) | missing planting years split by ID namespace; locator values: 14,239; 72,900; Among the known planting years the range is 1665 to 2022
- SRC_9695810b87c3 | inventory-metadata.json, result.notes, sentence 'Das Modell beinhaltet aus Laser- und ...' | TLM3D points are derived automatically from laser and aerial imagery, so they carry no p
- SRC_d4e2d2d292c6 | ReadingGuide.txt, paragraph 1, sentence 'Use native nulls without filling them. ...' | Use native nulls without filling them

## fed8e8e3-8121-471d-8eb7-3cdfbf2c979f

Civic Offices has ID 935 in certificates-2022.csv, 852 in certificates-2023.csv and 935 in certificates-2025.csv. The ID column is not a stable building key across snapshots, and Civic Offices is the only building whose ID changes: no snapshot gives these IDs to any other building, so an ID join fails to link the 2023 Civic Offices row to the other years, and any other building that appears in its place is an artefact of the join, not of the data. Join on the exact Building name instead, which Analysis.md defines as unique within each snapshot and uses for the common cohort.

### Evidence
- SRC_7001d790487c | certificates-2022.csv, Building=Civic Offices (line 2), column ID and SEAI Number | Civic Offices 2022: ID 935, SEAI 800862146
- SRC_132890ec7ad3 | certificates-2023.csv, Building=Civic Offices (line 2), column ID and SEAI Number | Civic Offices 2023: ID 852, SEAI 800917668
- SRC_cbb06cd08102 | certificates-2025.csv, Building=Civic Offices (line 2), column ID and SEAI Number | Civic Offices 2025: ID 935, SEAI 801080581
- SRC_965feae5515b | Analysis.md, paragraph 1, sentence 2 | Building names are exact unique strings within each supplied certificate snapshot.

## ff20fcab-3ff6-460c-a58d-88f853131a59

Combining '50 or less m²' (1,709,135 dwellings, mean 6,235.3 kWh) and '51 - 100 m²' (9,816,053 dwellings, mean 9,634.2 kWh) by their dwelling counts gives a mean of 9,130.2 kWh for the 2024 England and Wales gas sample. That combined mean represents 11,525,188 homes.

### Evidence
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Table_1, cells B27, M27, C27, N27 | 2024 gas counts and means for 50 or less, 51 - 100; locator values: 6,235.3; 9,130.2; 9,634.2; 1,709,135; 9,816,053; 11,525,188
- SRC_7b50b79b250d | Consumption_headline_EW_2024.xlsx, sheet Notes, cell B4 | Note 1: Properties with a floor area over 200 square metres were split into '201 to 250' and 'Over 250'. Due to small sample sizes these t
- SRC_68eec9486ea6 | SourceGuide.txt, line 2 | ODS and XLSX are alternative publisher representations of the corresponding tables.

## ff512123-f4eb-4a1b-bd56-6c3a4d001742

The file declares schema IFC2X3, with millimetre as the project length unit and square metre as the area unit. No, area values should not be converted from square millimetres just because coordinates use millimetres: the area unit is declared separately as square metres, and only lengths and coordinates need the millimetre-to-metre conversion.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, header FILE_SCHEMA | schema IFC2X3
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, IfcSIUnit #13 and #14 (IfcUnitAssignment) | length unit millimetre; area unit square metre

## ff5faa73-fa03-42b8-bab8-a3e7ed94cdc8

Inspect CSV line 6944 first: it has the lowest full-precision Energy_Use_Intensity of the 20,342 shortlisted simulation rows, with a reported Energy_Use_Intensity of 11.154206487744563 (11.15 kWh/(m2*year) rounded to two decimals).

### Evidence
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, line 6944, column Energy_Use_Intensity | Energy_Use_Intensity = 11.154206487744563; locator values: 6944
- SRC_e962e3fc4df4 | urban_building_stock_datasets_21022024.csv, filter Wall_Insulation_U-Value <= 0.35, HVAC_Efficiency >= 3.5, Weather_File == Historical, Building_Type == Terraced, Renewable_Energy_Usage == Yes | 20,342 rows meet the shortlist

## ffb2961c-a827-4658-9eda-729a96df4e2e

The excluded hole in the Eastern blocks study has a geometric area of 2,366.19 m² (interior ring, EPSG:27700). Filling it would raise the raw DSM-DTM >= 6 m area from 15,779.44 m² (exactly 15,779.4375 m²) to 15,782.13 m² (exactly 15,782.125 m²), overstating the result by 2.69 m² (exactly 2.6875 m², 43 pixels), because only hole pixels whose height difference is >= 6 m add to it.

### Evidence
- SRC_6341327af7f5 | surface.tif, band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | raw DSM-DTM values incl. hole pixels; locator values: 2.6875; 15,779.4375; 15,782.125
- SRC_157f7bbe36d1 | StudyAreas.geojson, feature id=34b39390-5589-4174-9cd2-af6fdd4d796e (properties.name=Eastern blocks study) | Eastern blocks study interior ring (hole), area 2,366.19 m²; locator values: 27700
- SRC_d6fbb6c886a0 | terrain.tif, band 1, rows 212-1581, cols 2459-3943 (pixels centred in Eastern blocks study) | terrain values subtracted for Eastern blocks study
- SRC_4d4d5999b8ba | Analysis.md, paragraph 3 ('For raster analysis, read...') | include a pixel when its centre is on or inside the selected polygon, excluding hole

## ffb8fe3f-a83d-4243-bc17-19e06adb1ca9

No. This is a static GTFS schedule: stop_times.txt gives only planned arrival and departure times, and the snapshot has no real-time, delay or service-alert data. pathways.txt lists lifts with fixed traversal times but has no field saying whether a lift is working, and the reading guide says model routes are not physical-accessibility or real-time guarantees.

### Evidence
- SRC_d06cdc5bef2e | stop_times.txt, columns arrival_time, departure_time | scheduled times only
- SRC_4777e72e4288 | pathways.txt, columns pathway_id, from_stop_id, to_stop_id, pathway_mode, is_bidirectional, traversal_time | no operating-status field for lifts
- SRC_acc30d17ad8d | ReadingGuide.txt, Study assumptions, sentence 4 | Model routes are not physical-accessibility or real-time guarantees.

## ffcb628e-fb8e-4c6b-bde3-06702144b19f

The model's 285 IfcSpace entities divide by Pset_SpaceCommon.Category as Residential and Recreation 260, Communication & Access 13, Office 5, Other Usage 4 and Technical Equipment 3. These are counts of modelled spaces (rooms), not apartments.

### Evidence
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, Pset_SpaceCommon.Category on every IfcSpace | 285 spaces: 260 Residential and Recreation, 13 Communication & Access, 5 Office, 4 Other Usage, 3 Technical Equipment
- SRC_9d189c949620 | 1807_EP_AR_v18.ifc, AR_Ruum.722_Eluruumi_number on every IfcSpace | 285 IfcSpace; 80 distinct flat labels, 40 '-'
- SRC_2b362a842800 | Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx, sheet AR_Ruum, row 16 (L16) | Korteri (eluruumi) number (mitteeluruumi vms korral "-") [vastavalt Määrus 57-le
