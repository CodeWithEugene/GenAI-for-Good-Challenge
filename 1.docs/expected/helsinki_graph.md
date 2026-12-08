# helsinki_graph: expected answers (review checklist, not read by the pipeline)

Source: helsinki_graph.sqlite (tables nodes, edges), SourceGuide.md, SourceProjection.json, Attribution.md.

## Case faf1c589 (transport, OsmRoad inventory)

**19aaa756-f839-4c0a-b5e9-74e3f468d757** No. The 20,666 OsmRoad records are OSM elements, not roads: one street such as Hämeentie is split into 159 separate way records, and 5,277 records are point nodes (e.g. 2,231 street lamps, 1,871 crossings) plus 91 relations.
Evidence: nodes with exact label OsmRoad grouped by osm_type; OsmRoad osm_type=way name=Hämeentie; SourceGuide.md paragraph 2 (exact labels).
Confidence: medium (the reference may use a different concrete counterexample; any split street or a node record is a valid one).

**459ba5de-4725-4d39-81fc-162853319778** OsmRoad = 20,666 records: 5,277 nodes, 15,298 ways and 91 relations.
Evidence: nodes with exact label OsmRoad, properties_json.osm_type. Confidence: high.

**b7a8ef8c-d345-4244-a4ec-52efaa54875c** 2,231 OsmRoad node records carry highway=street_lamp in this extract; that is a snapshot count of mapped OSM records (extract finland-260704), not a census of working streetlights.
Evidence: OsmRoad, osm_type=node, osm_highway=street_lamp; Attribution.md (not a current city census). Confidence: high.

## Case 0a46a3d2 (buildings_energy, BID_d3926519..., Lautatarhankatu 10)

**2a8b8787-8241-471b-8632-719c37740344** No. 27.52 is the stored HighestRoof (also LowestRoof and BREC_BuildingHeightNN), a roof elevation on the same vertical scale as GroundLevel 3.39. The recorded height above ground is measured_height = 24.13 m (27.52 - 3.39).
Evidence: nodes original_id=BID_d3926519-85df-4b0f-9382-b717628195bb, measured_height, highestroof, groundlevel; SourceGuide.md paragraph 3 (heights are separate values). Confidence: high.

**500b8f3b-c95a-498f-ac8a-94fde998e5f8** Stored centre E 25498468.916, N 6675083.217 in EPSG:3879 is longitude 24.972404, latitude 60.188577 in WGS84. The location field's srid 7203 "cartesian" is Neo4j's generic cartesian point type; its numbers are the same EPSG:3879 metres, not degrees.
Evidence: same node, center_x, center_y, location; SourceProjection.json coverage.original_properties; SourceGuide.md paragraph 4. Confidence: high (checked with pyproj in both axis conventions).

**bf4885d2-a29b-44d3-841f-c0b69a775fc2** Shared, not exclusive: the record links (ENRICHED_BY, match_type 1:n, is_primary false, Jaccard 0.21) to OSM relation 4126 "Trooli", which 3 CityGML Building records point to (Lautatarhankatu 10, Työpajankatu 7 as primary, Työpajankatu 9).
Evidence: edges ENRICHED_BY ending at osm:relation/4126; Building properties osm_shared=true, osm_match_type=1:n. Confidence: high.

**d04f0ac0-82ea-4bff-9434-c49fe2572435** No. The recorded completion date (Valmistunut) is 2002-05-23. The 2016 dates are creation_date 2016-05-23 and integration_date 2016-10-28, which are record processing dates.
Evidence: same node, valmistunut, creation_date, integration_date; SourceGuide.md paragraph 3. Confidence: high.

**ded0a7ba-148b-419e-92e7-e599850b1da1** Describe it as six-storey from the CityGML attribute Kerroksia = 6.0. The 7 is osm_building_levels from the OSM enrichment, which comes from OSM relation 4126 shared by 3 buildings, a separate source.
Evidence: same node, kerroksia, osm_building_levels; ENRICHED_BY edges to osm:relation/4126. Confidence: medium (reference may prefer to report both values without picking one).

## Case 2baaf3b9 (buildings_energy, building inventory)

**3fb0bfdb-6b77-47a2-a447-648f0f81a17e** 2,980 Building records; 2,919 distinct original CityGML IDs (source_gml_id when present, otherwise id). 61 records carry a synthesized id with source_gml_id that repeats another record's id.
Evidence: nodes with exact label Building, properties id and source_gml_id. Confidence: high.

**48fc0042-3f5d-4c6b-9990-6f74fc9ad0b2** 2,476 of 2,980 Building records (83.09%) have at least one ENRICHED_BY link; the 3,011 links are a separate count.
Evidence: edges relationship_type=ENRICHED_BY, distinct start_node_id. Confidence: high.

**509b3d77-2779-4b59-acf8-6651158deb64** 3,011 links (edges), 2,476 distinct CityGML Building records and 2,484 distinct OSM objects (2,712 links to OsmBuilding, 299 to OsmPOI).
Evidence: edges ENRICHED_BY, count, distinct start and end nodes. Confidence: high.

**6a453029-bb63-428b-99a3-d53c19ba7cd7** Mean measured_height = 13.59 m over the 2,972 records that have it; 8 records have no height and are excluded.
Evidence: Building nodes, properties_json.measured_height; SourceGuide.md paragraph 3 (missing is not zero). Confidence: high.

**eb209d73-d2fa-4fa5-931e-88af42ce631f** No. The Dataset bbox spans only about 6.05 m x 8.47 m (x 25497748.5 to 25497754.549, y 6676278.095 to 6676286.565) and contains only 1 of 2,980 building envelopes. The records actually span x 25497159.751 to 25500291.207, y 6672444.921 to 6676865.235.
Evidence: Dataset node bbox_* properties; Building nodes bbox_min/max. Confidence: high.

## Case fa50a0da (buildings_energy, BID_ec83e3e5..., LoD2 roof)

**6644b254-578e-45bc-958b-82afa3a42abb** 148.7158 m² x 60% x 200 Wp/m² = 17.85 kWp (about 17.8 kWp) hypothetical peak capacity, not a generation forecast.
Evidence: RoofSurface ring pos_list for faces 14a39745 and b9470154. Confidence: medium (reference may round to 17.8 or 17.85).

**84a433c1-06b2-4a0e-ad6b-ef618e766cfd** Both roof planes tilt about 40.0° (39.95°) above horizontal. Do not copy roofpitch: the stored value is 50.0 for both, which is 90° minus the tilt (it appears to be measured from vertical).
Evidence: RoofSurface nodes, roofpitch and ring pos_list. Confidence: high.

**9a369e5e-aaa3-422c-85a5-5b45d3012909** 148.7 m² of roof surface from the 3D coordinates (74.36 + 74.36 m²), against 148.8 m² from adding the rounded area fields (74.4 + 74.4).
Evidence: RoofSurface ring pos_list for both faces; stored area fields. Confidence: high.

**a106b266-075d-4e01-a9f0-9565d5c81f99** Plan area 114.0 m², which understates the 148.7 m² sloping area by 34.7 m², or 23.3% of the sloping area.
Evidence: RoofSurface ring pos_list. Confidence: medium (if the reference expresses it relative to plan area it is 30.5%).

## Case 4726d820 (urban_greenery, OsmVegetation)

**714cbc1b-8f9f-40ac-bf99-5ec7b136a61f** Relation 76186 is tagged natural=wood with access=yes (plus hoitoluokitus_viheralue=C1, a maintenance class). That is an OSM access permission, not legal protection: no protection designation tag is recorded, so protected status cannot be established.
Evidence: nodes original_id=osm:relation/76186, other_tags; SourceGuide.md paragraph 3. Confidence: high.

**d786546b-73ee-4896-a77c-05cfed583358** 1,264 OsmVegetation records (1,246 ways, 18 relations, 0 nodes), which are mapped vegetation areas (scrub, forest, park, wood, heath), not individual trees. Individually mapped trees (natural=tree) are 5,161 OsmFurniture nodes.
Evidence: nodes with exact label OsmVegetation by osm_type; OsmFurniture osm_natural=tree. Confidence: high.

**eedab589-9360-484b-ad87-5480cc248aaf** No. The record only has leisure=park and operator=Korkeasaaren eläintarha (the Korkeasaari zoo), with no access, fee or opening_hours tag, so unrestricted public access cannot be established from it.
Evidence: nodes original_id=osm:relation/64489; SourceGuide.md paragraph 3 (missing is not negative). Confidence: high.

**efd50e33-9875-4550-a8a3-32819f631a73** Bounding rectangles in EPSG:3879: relation 64489 is 821.80 m x 519.53 m = 42.70 ha, and relation 76186 is 248.21 m x 293.83 m = 7.29 ha. These are envelopes, not actual green-space areas.
Evidence: bbox_min/max properties of both relations. Confidence: high.

## Case 916bd8b6 (transport, bicycle parking osm:relation/14189463)

**76114296-9a50-4c3f-b5b6-508671a9a4d3** 539.3 m straight-line between stored centres (EPSG:3879). It is not a walking distance: routes follow streets and paths and are normally longer.
Evidence: center_x/center_y of osm:relation/14189463 and BID_d3926519-85df-4b0f-9382-b717628195bb. Confidence: high.

**932968c4-46a9-496e-bce8-7f3bf19ccabe** Capacity: meets (capacity=20 stands is at least 12, but that is recorded capacity, not live free spaces). Free of charge: meets (fee=no, which describes no fee, not availability). Covered: fails (covered=no).
Evidence: osm:relation/14189463 other_tags; SourceGuide.md paragraph 3 (fee=no). Confidence: high.

**c86fc038-81d4-468f-8a56-9febb3f4d6fc** No. matched=false / no_containing_building is enrichment match metadata (no CityGML building contains it); it does not mean the parking does not exist. The OSM record still carries amenity=bicycle_parking with its tags, so check it on the ground or in current OSM rather than deleting it.
Evidence: osm:relation/14189463 matched and unmatched_reason; SourceGuide.md paragraph 3. Confidence: high.
