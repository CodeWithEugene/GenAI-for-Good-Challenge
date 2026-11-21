# worldcover: expected answers (review checklist, not read by the pipeline)

Convention used throughout (ReadingGuide.md numerical convention): native cells with centre inside the boundary
(rasterio geometry_mask, all_touched=False), nodata 0 excluded (none occurs inside either boundary), water 80 in the
denominator unless excluded, area = sum of WGS84 geodesic cell areas (pyproj.Geod on each cell's four corners).
Cross-checks: the closed-form ellipsoidal zone area (authalic latitude) agrees with Geod per row to 1e-9; a shapely
contains_xy test of cell centres gave 0 mismatches against the rasterio mask; the summed Cape Town cell area
(2,445.68 km²) matches the boundary polygon's geodesic area (2,445.67 km²).
Valid mapped area: City of Cape Town 34,324,760 cells = 2,445.7 km² (both editions); eThekwini (north tile)
27,459,382 cells = 2,044.2 km².

## Case e938ae60 (eThekwini, northern tile S30E030, 2021 v200)

**02b49f14-9564-4b95-9116-e1f35b18c45b** The northern tile covers 2,044.2 km² of the 2,555.9 km² eThekwini boundary = 79.98% (geodesic vector
areas, tile edge densified along the 30°S parallel); about 20.02% (511.7 km²) lies south of the window, so a
Durban-wide number cannot come from this tile alone.
Evidence: municipalities.geojson features[shapeName=eThekwini]; ethekwini_north_2021.tif bounds; ReadingGuide.md paragraph 3.
Confidence: medium. Un-densified Geod on the raw intersection gives 79.99%; an equal-area projection gives 79.98%.

**0c8afc53** Yes, Mangroves (95) occur: 5,469 cells = 0.41 km² (0.02% of the mapped area), so not zero; this
covers only the mapped ~80% of eThekwini.
Evidence: ethekwini_north_2021.tif band 1 value 95 inside boundary; TIFF legend tag.
Confidence: high.

**4400acff** Tree cover share: City of Cape Town 13.08% (320.0 km² of 2,445.7 km², 2021 v200) vs eThekwini
extract 46.46% (949.8 km² of 2,044.2 km², 2021 v200). It does not prove which whole city is greener: the eThekwini
figure covers only ~80% of the municipality (northern tile), Tree cover is a map class (≥10% tree cover), not
measured canopy, and "green" includes other classes.
Evidence: both TIFFs band 1 value 10; municipalities.geojson; ReadingGuide.md paragraph 2.
Confidence: medium (which Cape Town edition the reference used; 2020 v100 would give 10.21%).

**a5cef3fb** The gap is to the south (boundary reaches 30.27°S, window stops at 30°S); the additional tile is
S33E030 (30°E–33°E, 33°S–30°S), not a western tile.
Evidence: ProductNotes.txt section 1 (tile naming, adjacent tile to the south is S33E030); raster bounds; geojson.
Confidence: high.

**cb6085a2** Tree cover in the mapped part: 949.8 km² (12,757,918 cells) = 46.46% of the 2,044.2 km² valid mapped
area (water included); mapped part only (~80% of the municipality).
Evidence: ethekwini_north_2021.tif band 1 value 10.
Confidence: high.

**d63c8f87** Built-up: 382.4 km² (5,138,378 cells) = 18.71% of the 2,044.2 km² valid mapped area, water included.
Evidence: ethekwini_north_2021.tif band 1 value 50.
Confidence: high.

## Case 2f81e412 (transport, documentation questions)

**1372f704-3cc1-463f-bedf-146d8fe00b8a** No: the files contain no population/resident data, no park layer and no walking network; Built-up
explicitly excludes urban parks and sports grounds, and a land-cover raster cannot give walking times.
Evidence: municipalities.geojson properties (shapeName, shapeISO, shapeID, shapeGroup, shapeType); ProductNotes.txt section 2.
Confidence: high.

**1e0748e7** No: the supplied TIFFs are single-band categorical Map files with class codes only; no InputQuality
files are supplied, and InputQuality reports Sentinel-1/2 observation counts and invalid-observation percentages,
not per-cell class probabilities, so a 90% confidence filter is impossible.
Evidence: ProductNotes.txt section 3; TIFF band count.
Confidence: high.

**23183b3d** No: Built-up mixes buildings, roads and other constructed surfaces in 10 m area cells; there are no
road centrelines, so no network length can be derived (cells give area, not length).
Evidence: ProductNotes.txt section 2.
Confidence: high.

**4dfaccaa** No: 50 is the class code for Built-up in the legend; codes are categories, not probabilities or counts.
Evidence: TIFF legend tag; ProductNotes.txt section 2; ReadingGuide.md paragraph 3.
Confidence: high.

**8868f281** No: metadata.json says boundaryYearRepresented 2020; buildDate Dec 12, 2023 is the geoBoundaries
release build (source update Jan 19, 2023). They are ADM2 units (canonical "District municipality"); the subset
holds City of Cape Town and eThekwini; DERIVATION.json says "2020 boundaries".
Evidence: metadata.json boundaryYearRepresented/buildDate/boundaryCanonical; DERIVATION.json boundary_source.
Confidence: high.

**c2c73306** Say 2021: the October 2022 creation_time (2022-10-21) records file production; the 2021 v200 TIFFs'
reference period is 2021-01-01 to 2021-12-31 (the 2020 v100 Cape Town file was created 2021-10-12 for reference
year 2020).
Evidence: TIFF tags creation_time/time_start/time_end; ProductNotes.txt section 1.
Confidence: high.

## Case 3565a04c (Cape Town, 2021 v200 map in the 2020 boundary)

**14703786** The 100 m² shortcut is wrong: 4,492,815 tree cells x 100 m² = 449.28 km², but geodesic cell areas
(~71.2 m² each at ~34°S) sum to 320.0 km²; the shortcut overstates by 129.3 km² (40.4%).
Evidence: cape_town_2021.tif band 1 value 10; ReadingGuide.md paragraph 4 (geodesic, not 100 m²); ProductNotes.txt section 1.
Confidence: high.

**4c7b0f6d** Yes, as a historical map statistic: "Mapped Tree cover class area, ESA WorldCover 2021 v200 (10 m),
within the 2020 City of Cape Town boundary: 320.0 km² (13.08%)", not measured canopy or a current survey.
Evidence: cape_town_2021.tif value 10 and time tags; ProductNotes.txt section 2 (Tree cover ≥10%); metadata.json.
Confidence: medium (label wording is free-form).

**98596035** No: no population or resident figures are supplied; only the area (320.0 km² Tree cover, 2021 map)
can be given.
Evidence: municipalities.geojson properties; metadata.json.
Confidence: high.

**a672a8a9** Not "measured canopy area": Tree cover is a map class for areas dominated by trees with ≥10% cover
(other surfaces can lie beneath); call it "mapped Tree cover class area" (320.0 km², WorldCover 2021).
Evidence: ProductNotes.txt section 2.
Confidence: high.

**c402917d** There is no single green class. Natural vegetation classes (Tree cover 320.0, Shrubland 405.8,
Grassland 701.4, Herbaceous wetland 2.6 km²) = 1,429.8 km² = 58.46% of 2,445.7 km²; adding Cropland (farms,
438.0 km²) gives 1,867.9 km² = 76.37%. Cropland covers annual crops; perennial woody crops may sit in tree/shrub.
Evidence: cape_town_2021.tif values 10-90; ProductNotes.txt section 2.
Confidence: low (reference's definition of "green" unknown; tree-only 13.08% is also plausible).

**d1fcb9ea** No: the rectangle is a native-grid crop, not masked; it holds 89,202,834 valid cells versus
34,324,760 with centres inside the boundary (2,445.7 km²); counting the rectangle overstates heavily.
Evidence: TIFF tag DERIVATION; ReadingGuide.md paragraph 1; geojson.
Confidence: high (rectangle area in km² taken from the run output).

**e356b57c-4639-449c-a732-ed80bd5cb6c8** Non-crop vegetation (10, 20, 30, 90, 95, 100) = 1,429.8 km² = 58.46% of the valid mapped area
(mangroves and moss/lichen are 0 in Cape Town).
Evidence: cape_town_2021.tif values 10, 20, 30, 90, 95, 100.
Confidence: high.

**e49b1535** Built-up = 526.3 km² (7,391,654 cells) = 21.52%; it is constructed surface (buildings, roads, other
constructed surfaces), not roof area.
Evidence: cape_town_2021.tif value 50; ProductNotes.txt section 2.
Confidence: high.

**e9b4268e** Including water: 13.08% (320.0 / 2,445.7 km²); excluding water (20.4 km²): 13.19% (320.0 / 2,425.3);
yes, different, by 0.11 percentage points.
Evidence: cape_town_2021.tif values 10 and 80.
Confidence: high.

**f7fd9ad1-01d5-40ab-8432-285d4a67a741** 4,492,815 cells are labelled Tree cover (320.0 km²); that is a count of 10 m map cells, not trees.
Evidence: cape_town_2021.tif value 10; ProductNotes.txt section 2 (codes are not object counts).
Confidence: high.

## Case fab52e51 (Cape Town, 2020 v100 vs 2021 v200)

**170daeee** Tree cover 2020: 249.6 km²; 2021: 320.0 km²; 2021 is 70.4 km² larger = 28.21% of the 2020 figure.
Evidence: both TIFFs value 10.
Confidence: high.

**1f1d2109** 7,803,716 of 34,324,760 jointly valid cells = 22.73% have a different label in 2021.
Evidence: both TIFFs band 1 inside boundary.
Confidence: medium (cell-count share; area-weighted share is printed alongside).

**a1058c3d** No: the editions used different classification algorithms (v100 / V1.0.0 vs v200 / V2.0.0), so the
70.4 km² difference is a map-label difference, not demonstrated real tree gain.
Evidence: ProductNotes.txt section 1; TIFF tags algorithm_version.
Confidence: high.

**e634b339-4a59-4f8f-ba04-4cad27abf78b** 202,172 cells are Tree cover in 2020 and Built-up in 2021 = 14.4 km²; a label change, not verified
conversion.
Evidence: both TIFFs; ProductNotes.txt section 1.
Confidence: high.

**ec451de6** No resampling needed: same CRS (EPSG:4326), same 8,379 x 10,646 grid, same transform and the same
parent window (col_off 3686, row_off 5655); the algorithm change limits interpretation, not alignment.
Evidence: DERIVATION.json windows; TIFF transforms; ProductNotes.txt section 1.
Confidence: high.

**fddfb6e4** Newly tree-labelled: 1,536,061 cells; stopped being tree-labelled: 548,425; net +987,636, which
matches exactly the difference 4,492,815 − 3,505,179.
Evidence: both TIFFs value 10.
Confidence: high.
