# zurich_trees: expected answers (review checklist, not read by the pipeline)

All 32 questions are Test (no reference answers). Numbers computed from the frozen files; planar measures in EPSG:2056 (x/y order), two decimals.

## native-coding-and-denominators

**0296d851** (empty uuid_tlm3d). No. 77,229 of 150,129 inventory rows have a null uuid_tlm3d, and every one of them is a BK_ record (from the Baumkataster); all 72,900 TLM3D_ rows have a uuid. The null just means "no swissTLM3D source object", and native nulls must be kept, not used to delete rows.
Evidence: inventory.geojson, properties.uuid_tlm3d null by baumnummer prefix; inventory-metadata.json, notes (Baumkataster + TLM3D); ReadingGuide.txt para 1 (native nulls). Confidence: high.

**5fe569fc** (ausserhalb Stadtgebiet). 1,568 register records have quartier = 'ausserhalb Stadtgebiet'; excluding them leaves 79,574 of 81,142. This is an attribute filter, not a boundary overlay: no city-boundary polygon is supplied, and the catalogue scope is "Stadt Zürich und angrenzende Gemeinden".
Evidence: register.geojson, properties.quartier='ausserhalb Stadtgebiet'; register-metadata.json, result.spatialRelationship. Confidence: high.

**be0c72a6** (kategorie vs status). kategorie = 'Strassenbaum': 23,264 records; status = 'Strassenbaum' exactly: 23,257. The 7-record gap is the status 'Strassenbaum (A)', which sits inside kategorie Strassenbaum but fails an exact status match.
Evidence: register.geojson, properties.kategorie='Strassenbaum'; properties.status='Strassenbaum'; kategorie x status cross-tab. Confidence: high.

**fed2222d** (inventory without planting year). 87,139 of 150,129 inventory records (58.04%) have a null pflanzjahr: all 72,900 TLM3D_ points plus 14,239 BK_ records. Unknown does not mean newly planted: TLM3D points are derived automatically from laser and aerial data and carry no planting record, and nulls are just unrecorded years.
Evidence: inventory.geojson, properties.pflanzjahr null (by prefix); inventory-metadata.json, notes (automatisch abgeleitete Punktdaten); ReadingGuide.txt (native nulls). Confidence: high.

## coverage-and-time

**05ac854c** (two totals). Register 81,142 records, inventory 150,129, difference 68,987. Not trees planted since: the bigger file is the older derived inventory (datenstand 2021-07 to 2022-12, Baumkataster input Datenstand 2021); its extra records come mainly from the 72,900 TLM3D_ swisstopo points added to 77,229 BK_ records, and the counts are records, not physical trees.
Evidence: both files' feature counts; inventory.geojson baumnummer prefixes and datenstand; inventory-metadata.json Datengrundlage. Confidence: high.

**4aae90b2** (register scope). No. The Baumkataster records the city trees in street space managed or maintained by Grün Stadt Zürich, supplemented by the fruit-tree inventory, selected public green spaces and some private trees; full coverage of green-space trees is only planned step by step. It is limited to city-maintained trees, and even the inventory covers the city area excluding forest (excl. Wald).
Evidence: register-metadata.json notes (sentences 1 and 2), sszBemerkungen (flächendeckende Erfassung); inventory-metadata.json notes (limitiert auf die städtisch unterhaltenen Bäume; excl. Wald). Confidence: high.

**5a7896d5** (download date vs observation date). No. The inventory's datenstand values run from 2021-07-06 to 2022-12-15 (catalogue dateLastUpdated 15.12.2022); the inputs to mention are Baumkataster Datenstand 2021, swissTLM3D Datenstand 2021 (positions) and cantonal LiDAR Datenstand 2018 (heights).
Evidence: inventory.geojson properties.datenstand; inventory-metadata.json sszBemerkungen "Datengrundlage". Confidence: high (medium on whether the reference also cites datenstand 2022).

**e6b7d302** (recent planting: which source). Start with the current register (dateLastUpdated 30.08.2026, weekly updates, continuous maintenance). The inventory is a derived 2022 product built on the 2021 register and is bigger only because it adds TLM3D_ points; the register has 9,065 records planted 2022 or later versus 1,341 in the inventory.
Evidence: register-metadata.json dateLastUpdated/updateInterval; inventory.geojson datenstand; inventory-metadata.json Datengrundlage. Confidence: high.

## three-dimensional-representation

**0b24a2ac** (only Stamm in 3D file). All 200 features of tree-parts-view.geojson have baumteil = 'Stamm'. That does not show that the full service lacks crowns: the file is a bounded native subset, the 3D metadata says each tree model is split into Stamm and Krone, and the service hits count is 300,258 = 2 x 150,129.
Evidence: tree-parts-view.geojson properties.baumteil; inventory-metadata.json (Stamm und die Krone); tree-parts-count.xml numberOfFeatures; ReadingGuide.txt (do not extrapolate). Confidence: high.

**52e3a554** (3D crown width for clearance). No. The 3D parts are standard 1 m models scaled to the total-height attribute Hoehe, and the metadata says the resulting width "did not come from measurements"; heights come from 2018 LiDAR. A clearance decision needs a field measurement.
Evidence: inventory-metadata.json sszBemerkungen (3D-Daten paragraph). Confidence: high.

**6a3f0926** (BK_WD-10651 Stamm span). The Stamm geometry spans Z 426.9168 to 431.4168, so max(Z)-min(Z) = 4.50 m; the whole-tree height attribute hoehe_baum_total (and inventory hoehe) is 20.00 m, so the trunk part is 15.50 m shorter (22.50% of the tree height). The part's extent is not the tree height.
Evidence: tree-parts-view.geojson feature bauminventar_3d.2 (baumnummer=BK_WD-10651, baumteil=Stamm); ReadingGuide.txt (height extents). Confidence: high.

**d2df0ea3** (300,258 vs 150,129). No. 300,258 / 150,129 = 2.00 exactly: each inventory tree is modelled as two 3D parts (Stamm and Krone), and the XML is a hits count of features, not a census of trees.
Evidence: tree-parts-count.xml numberOfFeatures; inventory.geojson count; inventory-metadata.json (Stamm und Krone). Confidence: high.

## irchel-cohort

**10441392** (most common genus). Among the 2,045 register records with strasse 'Uni Irchel, Winterthurerstr. 190', the most common baumgattunglat is Quercus with 323 records (next Acer 299, Betula 292).
Evidence: register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190', baumgattunglat counts. Confidence: medium. "Native genus" is read as the genus value as coded in the source; if it meant indigenous species, Quercus still leads.

**b3951964** (share planted 2000+). 629 of 2,032 records with a known planting year = 30.95% (13 records with no year are excluded).
Evidence: same strasse filter, properties.pflanzjahr >= 2000. Confidence: high.

**c63a9596** (biological age, fill zeros). No. pflanzjahr is a planting year, not a germination date (trees are planted as nursery stock of unknown age, and 52.85% of the known Irchel years are round decades), so it cannot give biological age. The 13 missing years must stay null: filling them with zero invents values.
Evidence: register.geojson strasse filter, pflanzjahr; ReadingGuide.txt (native nulls). Confidence: medium (the reference may cite only the null rule).

**e92d0290** (count and missing years). 2,045 register records; 13 have no planting year.
Evidence: register.geojson, properties.strasse='Uni Irchel, Winterthurerstr. 190', pflanzjahr null. Confidence: high.

## hypothetical-neighbourhood

**19c14448** (x/y vs lon/lat). No. x/y are Swiss LV95 (EPSG:2056) metres, and the GeoJSON coordinates are WGS84 lon/lat degrees. Transform the geometry from EPSG:4326 to EPSG:2056 (x/y order) before taking Euclidean metres; doing so reproduces x/y to within about 0.06 m.
Evidence: inventory.geojson feature bauminventar.1 (coordinates vs x/y); ReadingGuide.txt (transform with x/y order). Confidence: high.

**1d1103b2** (records within 75 m of WD-10651). 12 register records, anchor included (farthest 70.99 m; the next record lies at 117.77 m, so the boundary is not sensitive).
Evidence: register.geojson, baumnummer=WD-10651 and the 12 records by EPSG:2056 distance. Confidence: high.

**538aff5b** (2000+ in that circle). 4 of the 12 selected records (WD-10646 2000, WD-10654 2005, WD-11616 2004, WD-11614 2004) = 33.33%.
Evidence: as above, pflanzjahr. Confidence: high.

**dab8e25e** (nearest to WD-10651). WD-10650 (Alnus glutinosa, Blindschleichenweg) at 4.93 m planar Euclidean distance in EPSG:2056.
Evidence: register.geojson baumnummer=WD-10650 and WD-10651. Confidence: high.

## cross-source-record-linking

**3347be93** (register-only / inventory-only keys). After removing only 'BK_': 10,234 keys occur only in the register and 6,321 only in the inventory BK_ group (70,908 in both). They cannot be labelled planted and felled: 2,779 register-only keys have a pflanzjahr before 2022 or none, and an inventory-only key could be removed, renumbered or recoded; the sources record no felling.
Evidence: inventory.geojson baumnummer BK_; register.geojson baumnummer. Confidence: high on the counts, medium on the exact caveat wording.

**35914c48** (objectid join). Not valid: objectid 1 is nn-1851 (a walnut fruit tree) in the register but SE-5521 in the crown drawing, and SE-5521 is register objectid 33334. objectid is a per-layer sequence; join on baumnummer (all 200 crown baumnummer values occur in the register).
Evidence: register.geojson objectid=1; crown-drawing-view.geojson objectid=1; register.geojson baumnummer=SE-5521. Confidence: high.

**4561842e** (BK_ / TLM3D_ namespaces). BK_ 77,229 and TLM3D_ 72,900 (TLM3D_EB 66,888, TLM3D_GF 6,012). Not interchangeable: BK_ comes from the GSZ Baumkataster, and TLM3D_ from swisstopo's swissTLM3D (Einzelbäume / Gehölzflächen), with different genauigkeit coding; the metadata gives Baumkataster information more weight.
Evidence: inventory.geojson baumnummer prefixes and genauigkeit; inventory-metadata.json Datengrundlage. Confidence: high.

**842e0d30** (keys in both). 70,908.
Evidence: inventory.geojson baumnummer (BK_ stripped) vs register.geojson baumnummer. Confidence: high.

## drawing-analysis

**69b883f7** (invalid crown polygon). WD-13735 (objectid 69, objid 171668) fails validation in EPSG:2056 with a ring self-intersection. Do not quietly drop it: report it, and either stop or state the exclusion explicitly (do not repair or silently drop).
Evidence: crown-drawing-view.geojson feature baumkataster_kronendurchmesser.69; ReadingGuide.txt. Confidence: high.

**a2173b58** (largest crown footprint). WD-6294 has the largest planar area at 139.83 m² (WO-5718 73.93 m², SE-5521 41.64 m²).
Evidence: crown-drawing-view.geojson features .1, .2, .3. Confidence: high.

**ae2a9995** (WD-6294 minus SE-5521). 139.8317 - 41.6420 = 98.19 m².
Evidence: same features. Confidence: high.

**e6e3b713** (summed area as city canopy). No. The 200 polygons sum to 18,277.81 m² (18,276.64 m² for the 199 valid ones, with WD-13735 invalid), but the file is a bounded subset whose service-wide bbox does not widen its scope, and the circles are drawn from estimated crown diameters (8 m default when missing), not measured canopy.
Evidence: crown-drawing-view.geojson bbox and features; ReadingGuide.txt (bbox does not override scope); register-metadata.json (Kronendurchmesser geschätzt; 8 m default). Confidence: high.

## geometry-and-source-meaning

**af51e25c** (geometrie_gdo empty). No locations are lost: geometrie_gdo is null in all 81,142 register features, but every feature has a Point geometry in the GeoJSON geometry member.
Evidence: register.geojson properties.geometrie_gdo and geometry. Confidence: high.

**e55bfe8f** (Unbekannte Qualität). 4,162 register records. No: the label means the positional quality is unknown, so they cannot be treated as surveyed. Only tachymetric surveys (since 2001) reach <1 cm to 30 cm; green-space and private trees are mostly 0.5 to 2 m.
Evidence: register.geojson genauigkeit='Unbekannte Qualität'; register-metadata.json Datenerfassung. Confidence: high.

**eaa5b884** (position circles). They are CAD symbols with a 10 cm radius (BAUMSTANDORTE_K: "Kreis (10cm Radius) für den CAD-Export"), the same for every tree, so they are not a measured trunk radius. Measured in EPSG:2056 they come out at about 0.10 to 0.14 m because of coordinate rounding.
Evidence: register-metadata.json sszBemerkungen BAUMSTANDORTE_K; position-symbol-view.geojson. Confidence: high.

**f317182a** (8 m crown diameter). No. Register crown diameters are incomplete, irregularly updated and only estimated, and 8 m is the default drawn when no diameter exists (13,815 register records carry 8).
Evidence: register-metadata.json BAUMKATASTER_KRONENDURCHMESSER; register.geojson kronendurchmesser=8. Confidence: high.
