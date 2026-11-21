# trees_gml: expected answers (review checklist, not read by the pipeline)

All 32 questions use the same 11 sources (both layers in GML, GeoJSON and GeoPackage, two XSDs, capabilities.xml, publisher_csw.xml, SourceGuide.txt). The three formats of each layer are identical record for record (gisid sets, attribute values, nulls, coordinates). Park = anlagenbaeume (838 records), street = strassenbaeume (395 records), 1,233 in total. CRS is EPSG:25833, with coordinates as easting then northing.

## Case berlin-biodiversity-summaries

**00805c1a-1788-4690-a5e5-6bcb182447d9**
Tilia is the most common Latin genus: 438 of 1,233 returned trees (264 park + 174 street) = 35.52%. Next are Acer (214) and Aesculus (165).
Evidence: anlagenbaeume.gml and strassenbaeume.gml, all wfs:member features, gattung.
Confidence: high.

**0df244bf-c3f1-41e6-ab44-56cfe5df630c**
No. Tilia is 264 of 838 park records (31.50%) but 174 of 395 street records (44.05%), a gap of 12.55 percentage points.
Evidence: anlagenbaeume.gml / strassenbaeume.gml, gattung.
Confidence: high.

**2e6b0310-f051-44c2-bfc8-6950df0cff75**
There are 94 distinct art_bot labels and 36 distinct gattung labels across both layers. The art_bot count is not a species count: art_bot is "Baumart (Botanisch)", and its labels include 25 cultivar or trade-name labels (e.g. Acer platanoides 'Crimson King'), 10 genus-only "spec." labels and some hybrids.
Evidence: both GML layers, art_bot and gattung; anlagenbaeume.schema.xsd element art_bot.
Confidence: medium. The 94/36 counts are certain, but the reference may word the caveat differently or count the label types another way.

**4440035f-dba6-4aa4-a40a-64da859133b5**
No. The simple average (31.50% + 44.05%) / 2 = 37.78% gives both layers equal weight. The pooled share is 438 / 1,233 = 35.52%, which weights each layer by its record count (838 park vs 395 street).
Evidence: both GML layers, gattung.
Confidence: high.

## Case berlin-decisions-and-documentation

**0193ab0c-74a8-402c-9ade-314c7b6d27ea**
Am Zwirngraben, with 7 Tilia of 16 street-tree records = 43.75%. There is no tie. Nine streets have at least 10 records and a Tilia share of 50% or less.
Evidence: strassenbaeume.gml, strname and gattung.
Confidence: high.

**38845aa6-21e5-40ac-848b-7713c8fe646f**
The licence is Datenlizenz Deutschland – Zero – Version 2.0 (dl-de/zero-2-0), https://www.govdata.de/dl-de/zero-2-0, as declared in the publisher CSW use constraints and in the WFS capabilities Fees element.
Evidence: publisher_csw.xml gmd:useConstraints/gmd:otherConstraints; capabilities.xml ows:Fees.
Confidence: high.

**41f0526b-765c-4914-8059-b8c09d1561f6**
Spandauer Straße has 55 of the 395 returned street-tree records. This is not a whole-street Berlin total: it covers only the frozen bbox query window (391000,5819500,392000,5820500 in EPSG:25833).
Evidence: strassenbaeume.gml strname; SourceGuide.txt paragraph on the frozen WFS query.
Confidence: high.

**90267fa9-7b1f-4c84-b5d3-37986bb3fd53**
Yes. Park tree 00008100_0022a4bf has no gattung_deutsch element (null), but its Latin gattung is Prunus (art_bot Prunus domestica, art_dtsch Pflaume).
Evidence: anlagenbaeume.gml, wfs:member gml:id=anlagenbaeume.00008100_0022a4bf.
Confidence: high.

## Case berlin-crown-modelling

**1ae0ebbd-e58a-4b76-8d0b-ca3981eea2c0**
Both trees have a 22 m crown diameter (radius 11 m), and their centres are 8.92 m apart. The circles overlap, and the area covered by both (the lens) is about 189.39 m².
Evidence: anlagenbaeume.gml members 00008100_0029b9f2 and 00008100_0029b9f6 (kronedurch, gml:pos).
Confidence: high (cross-checked with shapely buffers).

**7ebfcde9-f954-44b1-bcc0-6890102a40c3**
kronedurch = 7 m, so the radius is 3.5 m and the disc area is π × 3.5² = 38.48 m².
Evidence: anlagenbaeume.gml member 00008100_0014f10e, kronedurch; XSD "Krone Durchmesser in m".
Confidence: high.

**d91eaaf6-a65d-4245-a5eb-92e0f1b0bdde**
The union is 380.13 + 380.13 − 189.39 = 570.88 m² (unrounded 570.876). The plain sum of 760.27 m² would double-count the shared 189.39 m².
Evidence: same two park members.
Confidence: high.

**f27784c0-7359-4cbc-8975-f580db5b978e**
No. The geometries are single tree points (gml:PointPropertyType), not crown polygons, and kronedurch is one recorded crown diameter. A circle built from it is a hypothetical footprint, not measured noon shade. SourceGuide says question-defined circles are hypothetical, not actual canopy polygons or measured shade.
Evidence: anlagenbaeume.schema.xsd elements geom and kronedurch; SourceGuide.txt.
Confidence: high.

## Case berlin-projected-geometry

**2d756935-26c9-4eca-9350-06fd05f9c543**
8 points, all park trees, including the centre tree. No street points fall within the radius, and no point lies near the 20 m boundary (the farthest included point is at 19.30 m).
Evidence: anlagenbaeume.gml member 00008100_0014f10e gml:pos; EPSG:25833.
Confidence: high (geopandas cross-check).

**a964c39a-7142-40e8-9064-a6a6f4353fad**
No. The centres are 6.72 m apart and the radii are 1.75 m and 3.0 m (sum 4.75 m), so the circles do not overlap. The gap between their nearest edges is 1.97 m.
Evidence: anlagenbaeume.gml 00008100_00229d31 and strassenbaeume.gml 00008100_0015058f.
Confidence: high.

**c13d0d1b-150b-42cb-9cbe-e496116e36f3**
Park tree 00008100_00229d31 and street tree 00008100_0015058f are 6.72 m apart (6.7185 m). Only one record is excluded by the crown-diameter rule: 00008100_00229f65, with kronedurch 0.
Evidence: those two GML members.
Confidence: high (sjoin_nearest cross-check).

**cf900a74-9cb5-4fb4-86ef-812b8c1f32fc**
The native GeoJSON declares urn:ogc:def:crs:EPSG::25833 (ETRS89 / UTM zone 33N, metres, easting/northing), not lon/lat. Transformed to WGS84, tree 00008100_0014f10e plots at longitude 13.407758, latitude 52.521232.
Evidence: anlagenbaeume.geojson top-level crs; features[id=anlagenbaeume.00008100_0014f10e].geometry.coordinates.
Confidence: high.

## Case berlin-identity-and-provenance

**3f951fa1-cc97-46b1-8f3f-21b4eaeaec31**
The eigentuemer field is "Land Berlin" in all 1,233 returned records (838 park + 395 street). This is the register's recorded owner label (XSD "Eigentümer"), not a legal ownership determination.
Evidence: both GML layers, eigentuemer; XSD eigentuemer.
Confidence: high.

**4283d79d-c385-4c7d-8837-e5e72a14db36**
No. 13:02:07.609+01:00 is 12:02:07.609 UTC, so the two timestamps are 0.046 seconds apart. The apparent hour is only the time-zone offset notation.
Evidence: anlagenbaeume.gml wfs:FeatureCollection @timeStamp; anlagenbaeume.geojson timeStamp.
Confidence: high.

**d649ef35-58ef-4115-b2e7-40e86462cf5d**
395 fid values occur in both GeoPackages (park fid 1–838, street fid 1–395). None of them is the same tree: no matched pair shares a gisid, and the layers share no gisids at all. fid is a per-file row number; gisid is the technical key.
Evidence: anlagenbaeume.gpkg and strassenbaeume.gpkg, columns fid and gisid; SourceGuide.txt ("row numbers are not automatically cross-file record keys").
Confidence: high.

**e84cd432-4729-4742-8034-cc081527d6ff**
No. 9 park records have standortnr exactly "7", spread over 9 different objects (kennzeich/namenr). standortnr is "Baum Nr." (optional), and the documented technical key is gisid ("Technischer Schlüssel", minOccurs=1, nillable=false).
Evidence: anlagenbaeume.gml standortnr; anlagenbaeume.schema.xsd element gisid.
Confidence: high.

## Case berlin-missing-and-zero-values

**43f6db7e-701c-4a06-9b90-34becebb1cdd**
18 German genus labels (gattung_deutsch) are null (8 park + 10 street, all Prunus), but 0 Latin gattung fields are null, so none of these is an unknown genus.
Evidence: both GML layers, gattung_deutsch and gattung.
Confidence: high.

**585a7a0d-238a-44eb-bd98-155733aa2f78**
The record is 00008100_00229f65 (park, Monbijou Park, Acer pseudoplatanus, stammumfg 35, pflanzjahr 2007). No: zero crown and height do not establish removal. SourceGuide says not to reinterpret zero measurements as a removal event, and the schema has no removal or status field.
Evidence: anlagenbaeume.gml member 00008100_00229f65; SourceGuide.txt.
Confidence: high.

**ae027518-96d1-4db0-b370-6ace78f4a9bf**
33 records have no planting year (pflanzjahr null) and 29 have no stored age (standalter null). All of them are park records; 29 lack both.
Evidence: anlagenbaeume.gml / strassenbaeume.gml pflanzjahr, standalter (absent elements; same counts in GeoJSON nulls and GPKG NULLs).
Confidence: high.

**e6c6b765-b2f8-4f8c-98e7-81d848e73596**
4 records (all park) have a null pflanzjahr but a stored standalter, and that stored age is 0 in every case. No: the planting-year field stays null and must not be back-filled from the age.
Evidence: anlagenbaeume.gml, records 00008100_002a3fce, 00008100_003847e0, 00008100_003847e2, 00008100_003847e3; SourceGuide.txt ("Do not silently fill nulls").
Confidence: high.

## Case berlin-coverage-and-boundaries

**4b3ce667-6def-49fa-af78-1792f43e0ad4**
Street tree 00008100_00150580 (Oranienburger Straße), at northing 5820500.3848, crosses the north edge (northing 5820500) by 0.38 m (0.3848 m).
Evidence: strassenbaeume.gml member 00008100_00150580 gml:pos; SourceGuide.txt (strict point-in-rectangle).
Confidence: high.

**92a82540-a8ca-427f-980b-517453b015f4**
838 park and 394 street records remain (1,232 in total), and 1 record is removed (street tree 00008100_00150580).
Evidence: both GML layers gml:pos.
Confidence: high.

**b32503dd-7eca-49b9-b530-bd6094570ea0**
No. The extract is one 1 km × 1 km query window (bbox 391000,5819500,392000,5820500, EPSG:25833) with 1,233 records. The declared scope is street trees and only part of the park trees ("Die Daten umfassen Straßenbäume und einen Teil der Bäume in Grünanlagen"), and forests are not covered. It supports only window-level counts of street trees and of the registered park trees.
Evidence: SourceGuide.txt; publisher_csw.xml abstract (also capabilities.xml abstract).
Confidence: high.

**df8a0d48-bb57-404e-9085-c1d51c255fac**
There are 1,233 distinct registered trees: 838 park and 395 street. The GML, GeoJSON and GeoPackage files carry identical gisid sets, so counting all three downloads would wrongly give 3,699.
Evidence: anlagenbaeume.gml / strassenbaeume.gml numberReturned and gisid; SourceGuide.txt ("multiple representations, not additional sampled trees").
Confidence: high.

## Case berlin-dates-and-measurement-units

**4e909e0b-34a7-4046-bc25-8e55cf2f88f7**
stammumfg = 100 cm is a circumference, so the diameter is 100 / π = 31.83 cm.
Evidence: anlagenbaeume.gml member 00008100_0014f10e stammumfg; XSD "Stamm Umfang in cm".
Confidence: high.

**b087f245-515f-40f9-97d6-c93cb4384426**
stammumfg is the trunk circumference in centimetres ("Stamm Umfang in cm"), not a diameter in metres. 100 cm = 1.00 m of circumference (equivalent diameter about 0.32 m).
Evidence: anlagenbaeume.schema.xsd element stammumfg; anlagenbaeume.gml member 00008100_0014f10e.
Confidence: high.

**d27370df-bd30-4577-89ee-eb86fd0487f0**
None of the 1,200 records with both fields present disagree: standalter equals 2026 − pflanzjahr in every case. Agreement does not reveal a measurement date, because the age is consistent with a calculation from the planting year and the schema has no survey or measurement date field.
Evidence: both GML layers, pflanzjahr and standalter; XSD (no date element).
Confidence: medium. The count is certain, but the reference may phrase the "measurement date" caveat differently.

**fe8da8d5-69d4-4083-8393-fba82b976649**
57 of 1,200 records with a known planting year were planted in 2020–2025 inclusive = 4.75% (park 18 of 805; street 39 of 395).
Evidence: both GML layers, pflanzjahr.
Confidence: high.
