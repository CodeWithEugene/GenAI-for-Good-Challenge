# liverpool_tpo: expected answers (review checklist, not read by the pipeline)

Files: `tpo-trees.csv` (1,571 points, WKT in EPSG:27700, refs like TPO527.T3), `trees.gpkg` (layer `ezytreevcurrenttpotrees`, 1,571 points, EPSG:27700, reference only), `tpo-groups.csv` (713 MultiPolygons in EPSG:27700, refs like TPO165.A1; TPO165.A1 has malformed WKT `524 393"`), `zones-2026-06-23.geojson` (727 polygons in EPSG:4326, refs like 1912/A1; 4 invalid: 1640/G7, 1767/G12, 2037/A1, 1554/G1), `trees-2026-06-23.geojson` (1,643 points in EPSG:4326, refs like 1/T6), `trees-dataset-2026-06-23.csv` (450 order rows, one null reference). The CSV/GPKG points, the groups CSV and the GeoJSON files use different reference schemes; only the order number (TPO###) is shared.

## Case 2e8b724a-562c-5ef1-8c20-50f9de6ab460

### 06ffb5b9-30b6-43e1-a4c5-ebbc9303402b
Zone 1912/A1 (Area zone of TPO089, Hayman's Green, West Derby) has an area of 3.48 ha (34,803.12 m²), calculated from its valid published polygon in zones-2026-06-23.geojson projected to British National Grid (EPSG:27700) metres, without repairing the boundary.
Evidence: zones-2026-06-23.geojson, properties.reference=1912/A1.
Confidence: high (independent shoelace check after pyproj transform agrees to 0.01 m²).

### 1bbb3964-4f4a-4f94-b78f-a722f8a3e14a
The reference sets match: all 1,571 references in tpo-trees.csv are in trees.gpkg and vice versa, so there are no CSV-only or GeoPackage-only references, and neither file contains duplicate (or null) reference values.
Evidence: tpo-trees.csv, reference column; trees.gpkg, ezytreevcurrenttpotrees.reference.
Confidence: high.

### 1d78cef6-83c0-4e41-8e92-6bc9b8857e41
TPO453 was made on 20 April 2018 and confirmed on 25 May 2018, so 35 calendar days elapsed, excluding the starting day.
Evidence: trees-dataset-2026-06-23.csv, reference=TPO453, made_date and confirmed_date.
Confidence: high.
