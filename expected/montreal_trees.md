# montreal_trees: expected answers (review checklist, not read by the pipeline)

## outremont-import-and-geography

**0109ed59-5bcf-4936-a18b-0d8147675910**: No. DHP is never blank in outremont.csv (7,683 rows), but 3 rows hold `0,00`, so only 7,680 rows have a positive diameter. "Not blank" does not mean "positive".
Evidence: outremont.csv, column DHP (all rows). Confidence: high.

**42b16149-2be3-4d9f-99aa-bd3d340c10b4**: Decode the file as Windows-1252 (cp1252). The first invalid UTF-8 byte is 0xF4 ('ô' in "côté", byte 408, line 2), and cp1252 keeps the accents. The comma is a decimal separator, so `11,00` = 11.00 (DHP ranges 0 to 146), not 1,100. Read the value as text and replace the comma with a dot (or use decimal=','), and keep EMP_NO ('0000001') as a string.
Evidence: outremont.csv byte 408 / row 2 DHP; dictionary.pdf p.2 DHP. Confidence: medium (the reference may name latin-1 rather than cp1252; the file contains a 0x92 curly apostrophe, so cp1252 is the exact codec).

**73c301d2-20f9-4828-9f3a-56aafd6f5a8f**: No. INV_TYPE (H = hors rue, R = rue in the dictionary) is blank in all 7,683 Outremont rows, so INV_TYPE gives no split. Street names are no substitute: 1,552 Rue values name a park ("PARC ...").
Evidence: outremont.csv column INV_TYPE; dictionary.pdf p.2 Invent. Confidence: high.

**c937a180-04c7-4688-99ae-5893afa8fe8e**: Yes, projected coordinates are available. 0 rows have complete Latitude/Longitude pairs and 7,679 of 7,683 rows have complete Coord_X/Coord_Y pairs. These are NAD83 MTM zone 8 values with a decimal comma, which must be reprojected (EPSG:32188 to WGS 84) before mapping.
Evidence: outremont.csv Latitude/Longitude and Coord_X/Coord_Y; dictionary.pdf p.2 Projection. Confidence: high.

## measurement-history-and-identity

**0a6abad0-8a30-4929-9db5-8954c8208223**: Join history RAD_TYPE + RAD_EMP_NO to current INV_TYPE + EMP_NO, both as strings. The pair is unique in current.csv (336,295 rows) and matches 327,453 of the 375,064 history pairs. The Latin name is not enough: there are only 807 names across 336,295 rows, the most common covers 29,562 rows, and EMP_NO alone repeats across R and H (91,090 numbers). Use species only as a post-join check.
Evidence: history.csv header; current.csv INV_TYPE/EMP_NO; dictionary.pdf p.2 EMP_NO. Confidence: high.

**7dd4a2f7-5084-4ff9-afb1-2e9d9c00ca98**: No. The history has 375,064 pairs and current.csv has 336,295 rows (difference 38,769), but that net figure mixes 47,611 history-only pairs with 8,842 current-only rows. The scope also differs: the catalogue lists LaSalle and Saint-Laurent for the history file, and current.csv has Lachine instead. EMP_NO numbers locations, and the file has no removal or status field.
Evidence: history.csv / current.csv key columns; catalogue.json resources[1].description. Confidence: high.

**91aa028e-88bf-42ff-ac8c-37b7b44f2b43**: 811,555 measurement rows and 375,064 distinct RAD_TYPE/RAD_EMP_NO pairs (about 2.16 measurements per pair, up to 30; 4,877 exact duplicate rows). No, rows are DHP measurements, not trees, and the pairs identify locations.
Evidence: history.csv RAD_TYPE/RAD_EMP_NO; catalogue.json resources[1]. Confidence: high.

**ab426c4d-94cd-439b-ad31-e633554ba83d**: 876 history measurements have RAD_DHP at or below zero (all exactly 0; none negative). No, DHP is a trunk diameter at 1.4 m, and the file has no status or mortality field, so zero values do not count dead trees.
Evidence: history.csv RAD_DHP; dictionary.pdf p.2 DHP. Confidence: high.

## coverage-and-conflicting-documents

**20547dbd-ac17-4440-babf-6b5023697715**: No. coverage.csv (last modified 2020-05-01) marks Outremont (15) as not included and "données non disponibles", but the package contains outremont.csv with 7,683 records. The catalogue also lists the resource "Arbres publics - Outremont" (created 2025-09-26, modified 2026-07-20). The flag means "not in the unified file", not "no file".
Evidence: coverage.csv row 15; outremont.csv; catalogue.json resources[5], resources[2].last_modified. Confidence: high.

**5266a198-becd-4f58-b04d-0b6ed0d281e5**: No. coverage.csv gives L'Île-Bizard / Sainte-Geneviève code 22, while dictionary.pdf p.1 lists it as 24, the same code it gives Lachine. Check against the data before joining.
Evidence: coverage.csv row 22; dictionary.pdf p.1 Unité géographique. Confidence: high.

**5d9abeb5-baba-4125-8e96-42074f3559f2**: No. The catalogue and the dictionary describe municipally owned public-domain trees only (street trees and off-street trees in parks and public places), so private gardens are excluded. The catalogue's territory lists 14 boroughs, park trees are missing in some boroughs, and street trees are missing in others.
Evidence: catalogue.json result.notes, territoire; dictionary.pdf p.1 Description, p.3 Information complémentaire. Confidence: high.

**e85a4ad9-f6c9-4748-abb1-23c3f0378726**: No. current.csv has 0 rows for Anjou (ARROND 10) because coverage.csv marks Anjou as not included ("non", SIGMA, "données non disponibles"). Its count is unknown, not zero, so exclude or flag it in a comparison.
Evidence: coverage.csv row 10; current.csv ARROND. Confidence: high.

## montreal-nord-native-schema

**238b8e38-405e-4c37-85ba-0d6ad910cc3f**: No. The 155 distinct Essence_Latin labels include non-taxon placeholders (SANS REMPLACEMENT 600 rows, A CHOISIR 195, VACANT 78), plus genus-only labels, "SP." labels and cultivars. They reduce to roughly 86 genus + species epithets.
Evidence: north.csv Essence_Latin. Confidence: medium (the species-level count depends on the normalisation rule; the placeholder point is solid).

**458438b2-6ab8-4519-aee1-fe4db5ecdb88**: 11,158 rows and 11,009 distinct Arrond/Invent/No_empl combinations. Yes, the row count overcounts by 149: 129 keys repeat, across 278 rows.
Evidence: north.csv Arrond, Invent, No_empl. Confidence: high.

**4997f6a7-22f1-4bc1-9977-1587701bafb0**: 2,320 DHP values are blank, and 150 present values are zero (none negative).
Evidence: north.csv DHP. Confidence: high (note: 60 rows look shifted by a split decimal-comma DHP).

**7278acdc-d691-4adc-88fc-7019be3bd9a4**: No. X and Y are blank in all 11,158 rows, there are no lat/long fields, and the catalogue says positioning (XY or lat/long) is not available for Montréal-Nord. No bus-stop data are supplied either.
Evidence: north.csv X/Y; catalogue.json resources[4].description. Confidence: high.

## dictionary-and-meaning

**25902f49-b821-486a-979e-45bb375fe481**: No. The dictionary defines Coord_X/Coord_Y as x/y of the location centre in Québec MTM zone 8 (NAD83), a projected system. Longitude and latitude are separate WGS 84 fields.
Evidence: dictionary.pdf p.2 Coord_X/Coord_Y Projection; p.3 Longitude/Latitude. Confidence: high.

**6f153d11-7949-472b-8630-67ae37cf72d2**: H and R are the inventory type, not a height class: H = hors rue (off-street: parks and public places), R = arbre de rue (street tree). The counts are R 219,419 and H 116,876 in current.csv, and R 8,573 and H 2,585 in north.csv.
Evidence: dictionary.pdf p.2 Invent; current.csv INV_TYPE; north.csv Invent. Confidence: high.

**cd09af7f-4610-459d-9c99-324121cba342**: No. DHP is the trunk diameter at breast height, and 1.4 m is the height above the highest ground level where the diameter is measured, not the tree's height.
Evidence: dictionary.pdf p.2-3 DHP. Confidence: high.

**fa8d0b7d-6bb4-484c-8274-e10e3678c3a8**: No. Date_Releve is the date of the latest DHP measurement, and Date_Plantation is the planting date "when available". Date_Plantation is blank in 134,303 of 336,295 current rows, and the two fields can differ (Date_Releve is earlier than planting in 229 rows), so filling the gap would date measurements, not plantings.
Evidence: dictionary.pdf p.3 Date_relevé, Date_plantation; current.csv Date_Releve/Date_Plantation. Confidence: high.

## consolidated-inventory-quality

**283d15fb-fb85-4643-8cdf-1453355d1e27**: current.csv has 219,419 street-tree records (INV_TYPE R) and 116,876 off-street records (H), 336,295 records in total in this snapshot.
Evidence: current.csv INV_TYPE; dictionary.pdf p.2 Invent. Confidence: high.

**73266d38-1194-4260-9a05-5cd77e0cde03**: 140 blank DHP values and 383 values at or below zero (all exactly 0) in current.csv.
Evidence: current.csv DHP. Confidence: high.

**74b88ae4-e699-4ec5-8365-c2f57953b96b**: Yes, in this snapshot. 336,295 rows give 336,295 distinct INV_TYPE + EMP_NO pairs, with 0 duplicates.
Evidence: current.csv INV_TYPE, EMP_NO. Confidence: high.

**d9a580f4-d7dd-480e-b48c-c941165ef1cf**: No. current.csv has 0 rows with ARROND 13 (LaSalle) or 27 (Saint-Laurent), although coverage.csv marks both "oui". The codes present are 1-9, 12, 16, 24 and 25 (Lachine, 24, is present even though coverage marks it "non").
Evidence: coverage.csv rows 13 and 27; current.csv ARROND. Confidence: high.
