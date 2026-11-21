# sepa_lidar: expected answers (review checklist, not read by the pipeline)

Conventions (Analysis.md): float64 DSM minus DTM, valid-mask intersection (all 16,000,000 pixels valid), pixel selected when its centre is on or inside the polygon (hole interiors excluded; checked identical to GDAL centre-in rasterisation for all six studies), pixel area 0.0625 m², thresholds inclusive, admissible = 0 <= d <= 30 m (drop, no clipping), NumPy linear percentiles, points on/inside polygon.

## Case 614abd90 (Eastern blocks)

**01711f46** Inside Eastern blocks, with the hole excluded, 252,471 selected pixels have raw DSM-DTM >= 6 m, which is 15,779.44 m² (exactly 15,779.4375 m²). That is 16.85% of the 93,657.69 m² selected support.
Evidence: StudyAreas.geojson feature id=34b39390-... (Eastern blocks study); surface.tif / terrain.tif band 1 window; Analysis.md paragraph 3. Confidence: high.

**53949fcf** For Eastern blocks, the p95 of code-2 point Z is 9.859 m (1,648,477 code-2 records), and the admissible raster DSM-DTM p95 is 11.56 m (11.5560). They are not both heights above ground. Point Z is an elevation above the vertical datum (Newlyn). Only DSM minus DTM is a height above terrain.
Evidence: survey.laz Z/classification in the polygon; surface/terrain band 1; Analysis.md ("distinguish point Z from surface-minus-terrain height"). Confidence: medium. "Admissible raster height difference" is read as the admissible p95.

**f66e1f41** The raw maximum DSM-DTM in Eastern blocks is 415.25 m (415.246787). 2,148 selected pixels fail the 0-30 m admissibility rule (2,145 below 0 m and 3 above 30 m). The admissible p95 after the filter is 11.56 m (raw p95 is 11.55 m).
Evidence: surface/terrain window; feature 34b39390; Analysis.md paragraph 4. Confidence: high.

**ffb2961c** The hole (interior ring) has a geometric area of 2,366.19 m² (54.9 m x 43.1 m), and 37,840 pixels are centred in it (2,365.00 m²). Filling the hole raises the >= 6 m area from 15,779.4375 m² to 15,782.125 m², so it overstates the result by only 2.69 m² (43 pixels).
Evidence: StudyAreas.geojson feature 34b39390 interior ring; surface/terrain window; Analysis.md paragraph 3. Confidence: high.

## Case e0e1798f

**045f80fd** In Southern jetty, 11,490 of 1,386,248 selected pixels are >= 6 m, which is 0.83% of the selected support (718.13 m²; exactly 718.125). It cannot be called tree-canopy cover. A raw DSM-DTM height marks any raised surface (structures, vessels, vegetation, noise), the packet carries no land-cover class, and the area is hypothetical geometry.
Evidence: feature f8cafa06; surface/terrain window; Analysis.md. Confidence: high.

## Case f1872566 (North quay)

**0c038a49** For North quay, the mean raw DSM-DTM is 2.9065 m (1,300,914 pixels). The admissible mean (0-30 m, 1,297,509 pixels) is 2.9143 m. Raw minus admissible is -0.0078 m, computed before rounding.
Evidence: feature 95c4250e; surface/terrain window; Analysis.md paragraph 4. Confidence: high. The sign depends on which value is subtracted from which.

**2d348a43** The North quay polygon area is 81,306.89 m². The selected-pixel support is 1,300,914 x 0.0625 = 81,307.13 m² (exactly 81,307.125). The difference is 0.235 m², which shapely float arithmetic rounds to 0.23 (0.24 from the exact decimals). It is not necessarily a projection mistake: both areas are in EPSG:27700, and centre selection of whole pixels is a discretisation difference (Analysis: "different measurements").
Evidence: feature 95c4250e; surface.tif grid; Analysis.md paragraph 3. Confidence: high. The last decimal of the difference is ambiguous.

**da72f4f8** 314,470 selected pixels in North quay are >= 6 m, which is 19,654.38 m² (exactly 19,654.375) and 24.17% of the 81,307.13 m² support.
Evidence: feature 95c4250e; surface/terrain window. Confidence: high.

**ee3dff0a** North quay selects 3,050,313 point records (boundary included). Of these, 1,152,209 (37.77%) have classification code 2.
Evidence: survey.laz X/Y/classification; feature 95c4250e; Analysis.md paragraph 4. Confidence: high.

## Case 2d72a55e (audit, budget 23,000)

Costs (AuditCosts.csv, all equal 5,000 + 0.08 x the polygon area): North quay 11,504.55; Eastern blocks 12,492.46; Harbour-crossing 14,443.56; Southern jetty 11,931.29; Inspection corridor 6,034.33; Northern pocket 7,353.73.

**1253846b** The best affordable pair is North quay + Northern pocket (see the retrieval run): total cost 18,858.28. Distinct >= 6 m area: 19,872.56 m² (the two studies do not overlap, so 19,654.375 + 218.1875 = 19,872.5625). North quay + Inspection corridor is also affordable (17,538.88), but it adds only the part of the corridor outside North quay. The retrieval run gives the exact union; check the final pair there.
Evidence: AuditCosts.csv rows for both feature_ids; surface/terrain. Confidence: medium. The winner depends on the NQ+IC union, which the run confirms.

**3c58d4ae** No. North quay (11,504.55) + Eastern blocks (12,492.46) = 23,997.01, which is 997.01 over the 23,000 budget.
Evidence: AuditCosts.csv rows 95c4250e and 34b39390. Confidence: high.

## Case ccc3352c

**191501a2** 727,810 point records carry code 21 (3.03% of 24,049,593). You cannot confidently rename the class "trees". The packet does not define the codes, Analysis.md says not to infer a semantic label for an unexplained code, and 21 is not a standard ASPRS LAS 1.2 class.
Evidence: survey.laz classification field; Analysis.md paragraph 4. Confidence: high.

**6705ba92** Across all 24,049,593 records, code 2 has 9,270,522 records and code 9 has 5,169,935. Code 2 is 38.55% of all point records.
Evidence: survey.laz classification field. Confidence: high.

## Case 30aee590 (tile)

**29d0ff6c** 54,562 valid paired pixels have DSM-DTM < 0, which is 0.34% (0.3410125%) of 16,000,000 valid pairs. They are retained as negative values, not set to zero (the minimum is -4.67 m).
Evidence: surface/terrain full grid; Analysis.md paragraph 4. Confidence: high.

**8dfeceb1** The header declares 24,049,593 point records (LAS 1.2, point format 1). It has no embedded CRS: the only VLR is the laszip record. EPSG:27700 is assigned from the download provenance (Analysis.md).
Evidence: survey.laz header point count and VLRs; Analysis.md paragraph 1. Confidence: high.

**ac280272** No. The actual maximum recorded Z is 661.574 m (equal to the header Max Z), and it belongs to a classification-code-7 record (in the ASPRS LAS spec, low point / noise). That is an elevation above the datum, not a building height above ground, and it exceeds the DSM maximum of 423.76 m. The tile also has Min Z -108.362 m in the same code, so it is an outlier.
Evidence: survey.laz header Max Z and the point record; surface.tif max. Confidence: high.

**b0c7ef9d** One pixel is 0.25 m x 0.25 m = 0.0625 m² exactly (EPSG:27700, metre units). The 4000 x 4000 grid covers 1,000,000 m².
Evidence: surface.tif / terrain.tif geotransform. Confidence: high.

**c7c8644a** The survey was flown between June and September 2019 (metadata temporal coverage 2019-06-07 to 2019-09-21, carried out by Bluesky). 22 November 2019 is the LAS header File Creation date, not the flight date. The packet gives no exact flight day for the tile.
Evidence: publisher_metadata.json result.temporal_coverage-from/to and result.notes; survey.laz header creation date. Confidence: high.

**e386822f** Density is 24,049,593 records / 1,000,000 m² = 24.05 records per m² (23.03 first returns per m²). That does not prove the nominal 16 ppm wrong. 16 ppm is the survey-wide capture specification, while this tile's record count includes multiple returns, noise records and overlapping flight strips (6 point_source_id values).
Evidence: survey.laz header point count and points by return; publisher_metadata.json result.notes. Confidence: high.

## Case 65b1f712

**539eea94** Harbour-crossing selects more code-9 point records: 712,739, against 282,068 for Northern pocket (430,671 more). These are record counts, not areas.
Evidence: survey.laz classification within both features. Confidence: high.

**97eb78f5** No, the two areas cannot simply be added. The naive sum is 19,654.375 + 3,752.50 = 23,406.88 m², but the correct union is smaller because the corridor overlaps North quay (union and overlap: see the retrieval run).
Confidence: medium until the run's union value is copied here.

**c55d7801** Inspection corridor has the highest share: 29.02% of its selected support is >= 6 m, a qualifying area of 3,752.50 m². North quay is next at 24.17%, but it has the largest area (19,654.38 m²).
Evidence: feature d9e2f1c3; surface/terrain. Confidence: high.

**f1a37565** Eastern blocks has the higher admissible p95 (11.56 m vs 10.31 m for North quay). North quay has the larger raw >= 6 m area (19,654.38 m² vs 15,779.44 m²).
Evidence: features 95c4250e and 34b39390; surface/terrain. Confidence: high.

## Case a380f914

**9a1a2f89** 3,752.50 m² (60,040 pixels, 29.02% of the corridor's support) is >= 6 m in the Inspection corridor. That is not enough to call the route obstructed. The DSM shows top surfaces, not clearance beneath; raw values include outliers; and the corridor is hypothetical geometry, not an official road alignment.
Evidence: feature d9e2f1c3 properties.scope; surface/terrain. Confidence: high.
