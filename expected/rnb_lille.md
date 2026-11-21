# rnb_lille: expected answers (review checklist, not read by the pipeline)

Conventions: areas and distances are planar EPSG:2154 on the unchanged WGS84 source geometry (pyproj, always_xy), holes excluded; derived figures to 2 decimals, hectares to 5. Abbreviations: Rec = Records.json, Det = BuildingDetails.json, Geo = Buildings.geojson, Col = Collection.json, Guide = SourceGuide.txt.

## Case rnb-joins-and-map-export

**033363ff-9b6a-4855-86e9-d9ba08844a22**: X1MQXNXA5C4P has 3 address links and 2 ext_ids, so the flattened join gives 3 x 2 = 6 rows, all for 1 building.
Evidence: Rec [rnb_id=X1MQXNXA5C4P].addresses and .ext_ids. Confidence: high.

**380d7c9a-6313-4924-9a31-3accae777a09**: The marker (point field) is at longitude 3.106101287774778, latitude 50.628715222462205 (WGS84, GeoJSON order lon, lat). Use the shape field (the feature geometry in Buildings.geojson, a MultiPolygon) for the outline, not point.
Evidence: Rec [rnb_id=S9A8TZSDNXME].point and .shape; Guide paragraph 3. Confidence: high.

**aece4244-b798-4f63-8d1c-d7b0a12681f9**: Three buildings meet all three conditions: X1MQXNXA5C4P (585.45 m², 3 addresses, 2 parcels), CG81TDJ17AXG (4,002.49 m², 8 addresses, 4 parcels) and 46JPDFD7KW3E (987.18 m², 2 addresses, 2 parcels).
Evidence: Det addresses[] and plots[] for all objects; Geo geometry. Confidence: high.

**fc83f7cb-562a-4927-a1aa-dc6aafc52016**: The nonblank postal codes are 59000 (55 rows), 59160 (8), 59260 (6) and 59800 (35); one address (IMB/59350/C/5214) has a blank postal code. All 105 address links record commune INSEE code 59350.
Evidence: Rec addresses[].city_zipcode and .city_insee_code. Confidence: high.

## Case rnb-parcel-evidence

**05464cf6-dd3d-4f07-a50c-963b641b3f25**: No. The 14 plots for S9A8TZSDNXME are geometric cadastral intersections; the guide says they are "not ownership or fiscal assignments", and the package has no owner field.
Evidence: Det [rnb_id=S9A8TZSDNXME].plots; Guide paragraph 3. Confidence: high.

**2ce7e6d7-3a30-4861-9815-656821dacf41**: 14 parcel links were returned. Parcel 59350298AD0274 covers the largest share, a bdg_cover_ratio of 0.92089 = 92.09% of the building.
Evidence: Det [rnb_id=S9A8TZSDNXME].plots. Confidence: high.

**e65bfa59-eb8c-4f35-9f86-dabdbe1c5e08**: About 97.72% of CG81TDJ17AXG lies on parcel 59350000MP0409 (bdg_cover_ratio 0.97717). No: the ratio is the share of the building covered by the parcel, not the share of the parcel that is built on, and the package gives no parcel areas.
Evidence: Det [rnb_id=CG81TDJ17AXG].plots[id=59350000MP0409].bdg_cover_ratio; Guide paragraph 3. Confidence: high.

**f6c2f79b-cab0-4b48-b1f4-885331caf0c6**: The four ratios sum to 0.998268 = 99.83%. 4,002.49 m² x (1 - 0.998268) = 6.93 m² of the footprint is left outside the parcels.
Evidence: Det [rnb_id=CG81TDJ17AXG].plots; Geo feature CG81TDJ17AXG geometry. Confidence: high.

## Case rnb-address-identity

**0bdc7a8d-544d-4251-9b80-a37f83565790**: CG81TDJ17AXG has 8 address links, 5 from BAN and 3 from bdnb. 3 links have no ban_id: 59350_3411_00001, _00002 and _00004.
Evidence: Rec [rnb_id=CG81TDJ17AXG].addresses[].source and .ban_id. Confidence: high.

**108e75f2-6d91-40ab-9d74-e8f62b4e9b12**: Yes. Both are linked to building 46JPDFD7KW3E, as address IDs 59350_3312_00281 (281) and 59350_3312_00281_bis (281 BIS).
Evidence: Rec [rnb_id=46JPDFD7KW3E].addresses. Confidence: high.

**8037ac50-eaff-491a-836e-afcfa37e7507**: 19 buildings have no address at all. 17 buildings have at least one address but are missing at least one ban_id.
Evidence: Rec addresses = [] and addresses[].ban_id = null. Confidence: high.

**bfdf71bf-e4e9-48f4-bc0d-b2baa5e75dd7**: Address 59350_9427_00059 (59 Rue de la Drève) is linked to 9WPKDNWAN51G and SDDFJ7GK1S2X. The shared address is not enough to merge them: these are two RNB IDs with separate shapes (markers 23.79 m apart, footprints 16.64 m apart, no overlap), and an address link is only a known link.
Evidence: Rec addresses[id=59350_9427_00059] in both records; Geo geometries; Guide paragraph 3. Confidence: medium (the reference may word the reason differently).

## Case rnb-hypothetical-planning

**12899bc7-a928-41e5-8743-cd0985234912**: The best pair is CG81TDJ17AXG (4,002.49 m²) + 46JPDFD7KW3E (987.18 m²) = 4,989.67 m² (unrounded 4,989.665).
Evidence: Geo geometry for both features. Confidence: high.

**770b31bf-26e9-4f8b-8b77-bf5b3b5044a0**: 17 buildings have more than one address link, with 41 links in total. Budget = 17 x €120 + 41 x €40 = €2,040 + €1,640 = €3,680.
Evidence: Rec addresses[] for all objects. Confidence: high.

**8532ae9f-788c-4392-8df5-bfaaaf09d393**: 4,002.49 m² x 60% = 2,401.49 m² usable. Capacity = 2,401.49 x 0.20 = 480.30 kWp; generation = 480.30 x 900 = 432,268.38 kWh per year. This is a hypothetical rule on the 2D footprint; the package has no roof data.
Evidence: Geo feature CG81TDJ17AXG geometry; Guide paragraph 4. Confidence: high.

**f9e5f375-f345-43f4-b72e-9c70d9980903**: There are 104 distinct address IDs (105 rows; 59350_9427_00059 appears twice). Postage = 104 x €2.40 = €249.60, against €252.00 for one letter per row, a saving of €2.40.
Evidence: Rec addresses[].id. Confidence: high.

## Case rnb-snapshot-coverage

**17ec9b34-128e-422e-a46b-d7b2ec6dad1e**: Two buildings have a Point-only shape and need an outline: AFNXDGS3A76N and RPJ52H7SWNR2.
Evidence: Geo features AFNXDGS3A76N and RPJ52H7SWNR2, geometry.type = Point. Confidence: high.

**4278567c-fe61-4757-a2f1-b3c29654fb35**: There are 100 building records with 100 distinct RNB IDs, so no ID repeats. Det and Geo hold the same 100 IDs.
Evidence: Rec rnb_id of all objects. Confidence: high.

**5d428a4f-e736-430a-8969-024ecdfd7ce9**: 98 of 100 buildings (98.00%) have polygon shapes and can go in a footprint total. 2 (AFNXDGS3A76N, RPJ52H7SWNR2) are left out.
Evidence: Geo geometry.type. Confidence: high.

**76b2cf40-48e9-43a5-96e8-b289e6e33f61**: No. Collection.json records city_complete = false, random_sample = false and continuation_available = true; the selection was a consecutive API cursor prefix of 20 pages of 5 objects for INSEE 59350, deliberately stopped before completing the city. It supports a label such as "first 100 RNB records for Lille, acquired 2026-11-04".
Evidence: Col city_complete, random_sample, selection_method. Confidence: high.

## Case rnb-linked-reference-provenance

**1b8082c9-8205-47c8-b0b7-ddc9151a6852**: No. The guide says is_active concerns the RNB identifier and status describes physical state; all 100 records are is_active = true and status = constructed. The package adds no occupancy data.
Evidence: Rec is_active and status; Guide paragraphs 3 and 4. Confidence: high.

**289b4695-f1ec-41fd-85a7-6d55aa8fa619**: 10 buildings have a BDNB reference but no BD Topo reference: 9P9Q7A1KN78Z, SBSZGGYHDNFJ, AFNXDGS3A76N, CZ5GSPZNRB2T, WNP8P15PAA4H, V4EHWNB6TMTE, 6EPSJNF96AH7, 5VZKNY7G7FFG, GF5NDPT3BSQ3 and RPJ52H7SWNR2.
Evidence: Rec ext_ids[].source. Confidence: high.

**30262197-7679-4899-8ed2-2d3dc3ec6fd0**: created_at 2024-02-08T09:57:45.847973+00:00 is when the BD Topo external-ID link was created in RNB, not a construction date. The records have no construction-date field.
Evidence: Rec [rnb_id=CG81TDJ17AXG].ext_ids[id=BATIMENT0000000289807053]; Guide paragraph 3. Confidence: high.

**3e02362a-1e94-48ae-84a4-c308c3f7a6c2**: The BD Topo external ID is BATIMENT0000000289807053, with source_version bdtopo_2023_09.
Evidence: Rec [rnb_id=CG81TDJ17AXG].ext_ids. Confidence: high.

## Case rnb-footprint-measurement

**1c7bc3e3-d5a5-49dd-9a44-cca55bdcf537**: CG81TDJ17AXG has the largest measurable footprint, 4,002.49 m² (EPSG:2154).
Evidence: Geo feature CG81TDJ17AXG geometry. Confidence: high.

**47cc824c-55f1-4fae-b4a0-214a1035315b**: Mean = 17,085.10 m² / 98 polygon buildings = 174.34 m². The denominator is 98; the 2 Point shapes are excluded, not counted as zero.
Evidence: Geo geometry of all features. Confidence: high.

**6590af32-fc29-4938-af66-f2357003950b**: Filling the hole would overstate the footprint by 37.49 m² (unrounded 37.485): 362.88 m² filled versus 325.40 m² with the hole excluded.
Evidence: Geo feature 2NFE43TWFY9K geometry (interior ring). Confidence: medium (37.485 sits on a rounding boundary; the float is 37.4850000079, so both half-up and float rounding give 37.49).

**e3e2463b-4ce6-4e60-9577-922d07329f5a**: The 98 polygon footprints, holes excluded, total 17,085.10 m² = 1.70851 ha.
Evidence: Geo geometry of all Polygon/MultiPolygon features. Confidence: high.

## Case rnb-inspection-geography

**30da4003-e8d1-4a2e-80b1-f8321ca8d61e**: Three other markers lie within 400 m: 1ZCBVGT8J9B2 (244.70 m), 9P9Q7A1KN78Z (321.98 m) and F4MYKX9KMHRT (360.38 m). The next nearest is 585.25 m away.
Evidence: Rec point of all objects. Confidence: high.

**afeeafa0-72b7-491e-85df-697c8eac97c7**: The closest marker is 1ZCBVGT8J9B2, at 244.70 m in a straight line (EPSG:2154), not a walking distance.
Evidence: Rec points of CG81TDJ17AXG and 1ZCBVGT8J9B2. Confidence: high.

**be1abd2b-7e8a-4f34-8381-76c377303cd5**: The markers are 360.38 m apart. The shortest gap between the two building geometries is 242.06 m.
Evidence: Rec points; Geo geometries. Confidence: high.

**cefa5fad-9554-4632-8649-9349c1359585**: The markers of 9WPKDNWAN51G and SDDFJ7GK1S2X are 23.79 m apart. Their footprints do not overlap (0.00 m²; the gap is 16.64 m).
Evidence: Rec points; Geo geometries. Confidence: high.
