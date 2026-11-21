# The problem

## Task

Answer 600 Test questions about municipal source files in three domains (transport, buildings and energy, urban greenery). Each answer is short English prose plus an evidence list that points to the original page, cell, record, feature or model element. One Markdown file holds all 600 answers.

## Inputs

All files are in `2.data/` (not in git). See `README.md` for byte counts and hash checks.

| File | Rows | Columns |
| --- | --- | --- |
| `Train.csv` | 9 | `ID`, `Case_ID`, `Domain`, `Question`, `Context`, `Source_IDs`, `Answer`, `Evidence` |
| `Test.csv` | 600 | the same without `Answer` and `Evidence` |
| `SourceManifest.csv` | 188 | `Source_ID`, `File`, `Source_Set`, `Original_File`, `Publisher`, `Licence`, `Licence_URL`, `Source_URL`, `Attribution`, `Derivation`, `SHA256`, `Bytes`, `Rights_Notes`, `Archive` |
| `AllowedDatasets.csv` | 34 | dataset families and permitted use |
| `sources/` | 188 files | 22 Train, 166 Test |

1. `Source_IDs` is a JSON list. The same original filename can occur under several Source IDs (`records.csv`, `Analysis.md`, `SourceGuide.txt`, `DatasetMetadata.json`), so files must be addressed by Source ID, not by name alone.
2. The Context column fixes the snapshot, CRS, rounding and calculation conventions. It can differ between cases of one family.
3. `Test.csv` and `SampleSubmission.md` list the IDs in the same order; the submission must keep that order.

## Source formats

Test sources by extension: 31 JSON, 30 TXT, 26 CSV, 16 MD, 12 GeoJSON, 8 XLSX, 8 PDF, 7 GeoTIFF, 6 XML, 4 HTML, 2 each of GML, LAZ, ZIP, JPG, XSD, DOCX, GPKG and ODS, 1 SQLite, 1 IFC. The largest are a 163 MB SQLite graph, 136 MB and 133 MB CSV files, a 92 MB LAZ point cloud and two 80 MB rasters.

## Source families

A family is a set of source files that questions share. The pipeline has one toolkit per family (`5.scripts/mqa/families/`).

| Family | Domain | Questions | Cases | Main sources |
| --- | --- | --- | --- | --- |
| rnb_lille | buildings | 32 | 8 | French building register cohort, GeoJSON and JSON |
| ifc_esplanaad | buildings | 24 | 8 | IFC building model and requirements workbook |
| sepa_lidar | buildings | 24 | 8 | Scottish LiDAR point cloud, surface and terrain rasters, study areas |
| durban_electricity | buildings | 24 | 8 | eThekwini electricity workbooks, dictionary PDF |
| uci_enb2012 | buildings | 24 | 8 | UCI energy efficiency workbook and CSV |
| ubem_stock | buildings | 24 | 6 | 136 MB building-stock simulation CSV and dictionary |
| uci_load_diagrams | buildings | 24 | 6 | 15-minute load readings for eight clients |
| dublin_certificates | buildings | 18 | 6 | Dublin display energy certificate snapshots |
| pvgis_report | buildings | 16 | 3 | one PDF report |
| tombstone | buildings | 15 | 4 | two scanned images |
| uk_consumption | buildings | 12 | 1 | UK consumption workbooks in XLSX and ODS |
| grdf_climate | buildings | 10 | 1 | GRDF open data records and a French PDF |
| transit_reports | transport | 36 | 9 | Accra, Burgos and Kenya reports in PDF and HTML |
| vic_gtfs | transport | 32 | 8 | Victoria GTFS schedule |
| bike_sharing | transport | 24 | 6 | UCI bike sharing day and hour tables |
| dft_road_casualty | transport | 24 | 6 | UK road casualty tables and guides |
| helsinki_graph | transport and buildings | 24 | 6 | CityGML and OSM graph in SQLite |
| seremban_3dbag | transport | 22 | 6 | Seremban GTFS zips and 3DBAG pages |
| kenya_road_safety | transport | 12 | 1 | scanned PDF excerpt with a page map |
| netex_stations | transport | 5 | 5 | NeTEx XML snapshots and station CSV files |
| dublin_trees | greenery | 36 | 9 | Dublin City and Dún Laoghaire tree JSON |
| trees_gml | greenery | 32 | 8 | tree cadastre as GML, GeoJSON and GeoPackage |
| zurich_trees | greenery | 32 | 8 | Zürich tree register and inventory |
| worldcover | greenery | 28 | 4 | land-cover rasters and municipal boundaries |
| montreal_trees | greenery | 24 | 6 | 133 MB tree inventory CSV and dictionary |
| lidar_ftus | greenery | 16 | 5 | LiDAR survey in US survey feet |
| records_greenery | greenery | 6 | 1 | Toulouse greenery records |
| liverpool_tpo | greenery (Train) | 3 | 1 | Liverpool tree preservation orders |
| dft_bus | transport (Train) | 3 | 1 | DfT bus statistics ODS workbooks |
| hsy_energy | buildings (Train) | 3 | 1 | Helsinki region energy workbook |

Question files per family, for development, are generated into `dev/questions/` (not in git).

## Metric

An LLM judge compares each answer with a checked reference. Each required answer element gets correctness c and evidence support e, each 1, 0.5 or 0.

`element score = 0.8 × c + 0.2 × c × e`

Question score is the mean over elements. Scores average within a case, across cases within a domain, and equally across the three domains. The public leaderboard uses a hidden subset; the final rank uses the better full-Test score of two selected submissions.

Consequences:

1. Every case has the same weight inside its domain, whatever its size.
2. A wrong unit or scope makes a matching number incorrect.
3. Unsupported or contradictory statements cost correctness, so extra claims are a risk.
4. Evidence earns nothing on a wrong element.

## Output format

```md
# Submission

## <Test ID>

<answer in natural English>

### Evidence
- SOURCE_ID | locator | supported claim
```

The writer in `5.scripts/run_pipeline.py submit` checks the ID order, one Evidence block per ID, and a 250,000 byte cap.
