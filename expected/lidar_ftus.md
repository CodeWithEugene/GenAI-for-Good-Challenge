# lidar_ftus: expected answers (review checklist, not read by the pipeline)

Files: `Survey.laz` (USGS 3DEP WA_KingCounty_2021_B21 tile King_2282, LAS 1.4 PDRF 6, 6,373,072 records, scale 0.01, X 1,264,500.00-1,268,999.99, Y 220,500.00-224,999.99, Z -732.61-848.75, all US survey feet; compound WKT NAD83(2011) / Washington North (ftUS) EPSG:6597 + NAVD88 height (ftUS) EPSG:6360, Geoid18), two organiser teaching rasters (452 x 452 cells of 10 ftUS, NaN nodata, tag "Organiser teaching aggregate, not an official USGS DEM/DSM"), `SurveyMetadata.xml` (FGDC, project-wide), `LidarQualityReport.txt` (LazQC over all 1,294 project tiles), `CatalogueItem.json`, `ReadingGuide.md`. 1 ftUS = 1200/3937 m. Classes in the tile: 1 = 1,123,896 (14,870 withheld), 2 = 419,634, 7 = 20,748 (all withheld), 9 = 2,662,683, 18 = 2,143,054 (all withheld), 20 = 3,057. Withheld total 2,178,672. The supplied max grid is reproduced exactly from eligible points when cell edges follow the raster transform (top edge 225,010, i.e. ymax taken as 225,000, not the header 224,999.99 the guide formula implies).

## Case returns-and-density

### 09b82bdd-6c34-444b-8f24-46f380627272
The header x/y extrema give a 4,499.99 x 4,499.99 ftUS rectangle = 20,249,910.00 ftUS² = about 1,881,285.72 m² (188.13 ha); 6,373,072 records / that area = 3.39 records per m². This is a mean of all point records (every return, including 2,178,672 withheld noise records and many water returns) over a bounding rectangle, not a uniform pulse density; the XML's NPS 0.5 m / 4 ppsm and ANPS 0.30 m / 10.98 ppsm are project-level figures.
Evidence: Survey.laz, public header min/max X Y and number of point records; SurveyMetadata.xml, lidar/ldrinfo.
Confidence: medium (m² value hand-computed to the cent; confirm with the rendered retrieval; reference might use observed point extrema, which equal the header here).

### 891eeaf0-e4e6-47ce-9ae4-947adaac1d09
6,321,269 records have return number 1, i.e. 99.19% of the 6,373,072 records in the tile. It is a share of returns (records), not of ground objects.
Evidence: Survey.laz, return number field; public header number of points by return.
Confidence: high.

### 917d20c9-3708-4254-b7d0-399679c22ee0
6,369,670 records are a first or a last return when each record is counted once. Adding the totals (6,321,269 first + 6,321,209 last) double counts the 6,272,808 single-return records that are both first and last (return 1 of 1).
Evidence: Survey.laz, return number and number of returns fields.
Confidence: high.

## Case teaching-grid-masks

### 260fc976-4d30-495c-8875-3cf11eb8f533
189,376 cells have a maximum-grid value but no class-2 value; at 100 ftUS² = 9.290341 m² per cell that is about 1,759,367.65 m² = 175.94 ha. No: a blank class-2 cell means no eligible bare-earth record fell in it (much of the tile is water, class 9); the grids are not gap-filled, missing is NaN, not zero elevation.
Evidence: eligible_max_elevation_ftUS.tif and class2_min_elevation_ftUS.tif, band 1 all cells; ReadingGuide.md, Teaching grids paragraph.
Confidence: medium (hectares hand-computed; check retrieval).

### ce6bdea1-87d3-4dc1-a773-3396a8583816
12,985 cells have both grid values; in 974 of them max eligible Z minus min class-2 Z is at least 30.00 ftUS (compared at 0.01-ft precision; raw float comparison gives the same count). Cells missing either value are excluded, not filled with zero.
Evidence: both rasters band 1; ReadingGuide.md, "Subtraction uses only jointly valid cells".
Confidence: high.

### da7eabdb-9533-4cca-8234-a28f4f4997bf
No. The rasters are organiser teaching aggregates (their own GeoTIFF tag and the guide say they are not official USGS DEM/DSM products, tree heights or reconstructions of individual objects); the official derived DEMs/DSMs listed in the XML are different products. Their per-cell difference (highest eligible return minus lowest ground return in a 10-ftUS cell, valid in only 12,985 cells) mixes buildings, bridges, water and vegetation; class 1 is unclassified, so it is not an individual-tree height inventory.
Evidence: raster tags (derivative); ReadingGuide.md Teaching grids paragraph; SurveyMetadata.xml abstract.
Confidence: high.

### e4482190-43fb-48bb-9a7b-7d239e295bc4
The cell size is 10 US survey feet, so one cell is 100 ftUS² = 100 x (1200/3937)² = 9.29 m² (9.290341 m²), not 100 m²; side 3.048 m.
Evidence: raster transform and CRS unit (US survey foot); ReadingGuide.md, "10-US-survey-foot cell".
Confidence: high.

## Case units-and-provenance

### 2f7e8409-c799-4e6c-9b61-1cf5204527aa
Horizontal: NAD83(2011) / Washington North (ftUS), EPSG:6597 (Lambert Conformal Conic, State Plane zone 4601, US survey feet). Vertical: NAVD88 height (ftUS), EPSG:6360, using Geoid18. The LAS stores them as a compound WKT with no single EPSG code.
Evidence: Survey.laz WKT VLR; LidarQualityReport.txt horizontal/vertical CRS sections; SurveyMetadata.xml spref.
Confidence: high.

### b5196d31-f17e-4555-9098-0bd7b069c6b9
No. 18 November 2021 is the catalogue publication date; the project metadata gives an acquisition window of 1 April 2021 to 15 April 2021 (rngdates 20210401-20210415), and this tile's GPS timestamps fall on 14 April 2021.
Evidence: SurveyMetadata.xml idinfo/timeperd/rngdates; CatalogueItem.json publicationDate; Survey.laz gps_time.
Confidence: high (note the project-wide QC report's GPS max of 24 Aug 2021 is wider than the XML window).

### c3724348-95af-4eba-95ba-0859f965c6fe
X and Y are projected State Plane coordinates (NAD83(2011) / Washington North, EPSG:6597) in US survey feet, and Z is NAVD88 (Geoid18) elevation in US survey feet, stored at 0.01-ft resolution. They cannot go straight onto a longitude/latitude map; they must be reprojected first (the tile is around 122.36-122.34 W, 47.59-47.61 N).
Evidence: Survey.laz header and WKT VLR; SurveyMetadata.xml plandu/altunits; CatalogueItem.json boundingBox.
Confidence: high.

### e7c1c500-77ec-47b5-8a13-79633b11c80a
848.75 ftUS x 1200/3937 = 258.70 m. No: it is an elevation above NAVD88, not height above ground, and that record is a withheld class-1 (unclassified) return; the highest non-withheld, non-noise record is 340.06 ftUS (103.65 m), and the file has no building class.
Evidence: Survey.laz header max Z and that record's classification/withheld flag; WKT VERT_CS.
Confidence: high.

## Case quality-filter

### 69df102e-4242-4f81-b38a-0916e9bd8076
2,178,672 records are removed and 4,194,400 remain. Adding withheld (2,178,672) + class 7 (20,748) + class 18 (2,143,054) = 4,342,474 double counts 2,163,802 records, because every class-7 and class-18 record in this tile is also withheld; the removal is the union.
Evidence: Survey.laz, withheld flag and classification field; ReadingGuide.md ("Point flags and classifications are separate fields").
Confidence: high.

## Case records-and-classification

### 8d950ba0-a72d-42cf-8802-b14d47ff390e
There are 419,634 class-2 (bare earth ground) records, none withheld, with elevations from 5.94 ftUS (1.81 m) to 31.59 ftUS (9.63 m), NAVD88.
Evidence: Survey.laz, classification = 2, Z; SurveyMetadata.xml lasclass 2.
Confidence: high.

### 9215659b-3154-43a2-9be4-9ad6c0f675b0
The tile has 6,373,072 point records. That is not a building count: records are laser returns (several per pulse, many per surface), they include withheld noise and water, the class list has no building class, and the guide says this is not a building or tree inventory.
Evidence: Survey.laz header number of point records; ReadingGuide.md first paragraph.
Confidence: high.

### eb520e72-c648-428a-9d46-975f26d62b66
1,123,896 records are class 1 (14,870 of them withheld). Class 1 is "Processed, but Unclassified", and the class list has no vegetation class, so the classification does not support calling them trees.
Evidence: Survey.laz classification = 1; SurveyMetadata.xml lasclass 1; ReadingGuide.md class definitions.
Confidence: high.

### fc2b729f-aba4-4fc7-8a38-ade17fa97fd3
The minimum, -732.61 ftUS (-223.30 m), is a class 7 (Low Noise) record carrying the withheld flag. It is a noise return, not evidence of an underground structure, and should be excluded from the planning map (class-2 ground here is 5.94 to 31.59 ftUS).
Evidence: Survey.laz header min Z and that record's classification/withheld flag; SurveyMetadata.xml lasclass 7 and laswheld.
Confidence: high.
