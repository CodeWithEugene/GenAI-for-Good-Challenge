# ifc_esplanaad: expected answers (reviewer checklist, not read by the pipeline)

Numbers come from an ifcopenshell exploration run made before the no-local-execution rule. Two storey sums (marked PENDING) still need the notebook `show` output.

| ID | Answer | Evidence | Confidence |
|---|---|---|---|
| 01258147 | Corridor 119 footprint = 63.84 m² (63.8409), so 63.8409 x €12 = €766.09. An €800 budget is enough, with €33.91 to spare. | IFC IfcSpace #7627 Body | high |
| 104a966e | Yes, it overstates. The bounding rectangle is 288.42 m² against a footprint of 63.84 m², so it is about 351.8% larger (the space is not rectangular). | IfcSpace #7627 Body | medium: check the exact % in show |
| 17c8a8c6 | No. There are 285 IfcSpace entities, which are rooms, and 80 distinct flat labels excluding "-" (40 spaces carry "-"). Flat labels are an indicative count only: label 1 also covers corridor 105. | AR_Ruum.722 on all spaces; workbook AR_Ruum L16 | high |
| 190c08e7 | 285 spaces are heated (720_Köetav_pind = True) and 0 are explicitly unheated. This is a design flag, not metered use. | AR_Ruum.720; workbook AR_Ruum row 14 | high |
| ffcb628e | Residential and Recreation 260, Communication & Access 13, Office 5, Other Usage 4, Technical Equipment 3 (total 285 spaces, not apartments). | Pset_SpaceCommon.Category | high |
| 29bf25fc | No. The files hold only heated and room-temperature flags and area labels: no kWh, metering or rating data. SourceGuide says neither file is an operational certificate. | AR_Ruum.720/721; SourceGuide | high |
| 67693a5a | No. IfcProject.Phase is 'Eelprojekt' (preliminary design, the EP column in the workbook), exported 2021-12-01. It is not as-built. | IfcProject #68 Phase; workbook AR_Ruum G7:K7; SourceGuide | high |
| fab66d3f | No. 'Undefined' is the unset value on every space. The workbook says the zone is assigned from the building's security concept (example 'Punane'), and no such concept is supplied. | AR_Ruum.125 of #10599; workbook AR_Ruum row 13 | high |
| 2fba2039 | No. The IfcSite placement sits at Z = 14300 mm (14.30 m), and storey elevations are relative to it. Units are declared explicitly (length mm, #13). | IfcSite #89 placement #83; IfcBuildingStorey #7340 | high |
| b6131c7d | (13400 - 0) mm = 13.40 m above 1.korrus. | IfcBuildingStorey #279276, #7340 | high |
| dbfb57b5 | Room 3-1 body: Z min 14.30 m, Z max 17.30 m, span 3.00 m. | IfcSpace #10599 Body | high |
| e825044e | 5 of the 7 storeys (1.korrus to 5.korrus) have IfcSpace children. Vundament and Katus have none. Katus still contains 208 elements, including 2 IfcRoof, so an empty space list does not mean there is no roof. | IfcRelAggregates; IfcBuildingStorey #339235 containment | high |
| ff512123 | IFC2X3. Length is millimetre (#13), area is square metre (#14). Areas are already in m²; only lengths need the mm to m conversion. | FILE_SCHEMA; IfcSIUnit #13, #14 | high |
| 4b82882b | Flat label 1 with Residential and Recreation: 1-1 (25,2) + 1-2 (5,1) + 1-3 (5,8) = 36.10 m². Without the category filter the selection also includes corridor 105 (Communication & Access, 78,4), for a total of 114.50 m². | AR_Ruum.722 = '1' | high |
| 85253c5b | 1-1, 1-2, 1-3 and 105 (KORIDOR). A name-prefix filter misses 105. | AR_Ruum.722 = '1' | high |
| 6e23617a | No. The workbook has '720_Köetav-pind' (hyphen, AR_Ruum B14) and the model has '720_Köetav_pind' (underscore). Normalise the names and join on the code plus the property set, then review the matches. | workbook AR_Ruum B14; model AR_Ruum pset | high |
| 9a2e8722 | For 3-1, Pset_SpaceCommon.Category is 'Residential and Recreation' and AR_Ruum.115_Kategooria is 'elutuba/köök'. They are different values, so do not merge them (the workbook maps 115 to Pset_SpaceCommon.Category). | psets #10604, #10620; workbook row 11 | high |
| bd0240c9 | No. 20 is the example ('Näide') value in workbook AR_Ruum F12. Corridor 119's own label is '63,8' (63.80 m², geometry 63.84 m²), and the IFC export should answer this question. | workbook F12; AR_Ruum #7653 | high |
| f8dc0d2c | No. The workbook requires 120_Pindala as Base Quantities / NetFloorArea / IfcAreaMeasure. The model has no IfcElementQuantity on any space (header: IFC Base Quantities Off), only an IfcLabel text '63,8'-style value. | workbook B12:F12; header option; AR_Ruum | high |
| 79c5834d | They do not touch. The shortest separation is 0.12 m (likely a wall). A straight-line distance is not a walking route, since no doors or space boundaries are used. | IfcSpace #10599, #18843 Body | high |
| c6ae47a0 | Footprint 25.25 m². The source label stays '25,2' (25.20 m²). | #10599 Body; AR_Ruum #10620 | high |
| 94fee40c | No. 2.korrus valid-entry subtotal = PENDING (59 valid of 60). 23-2 has the invalid label '18-5', which prevents a complete total. | 2.korrus spaces, AR_Ruum.120 | medium: subtotal awaiting show |
| b9fe0353 | No. The footprint is 18.50 m² (18.5013), but the label '18-5' stays invalid. Geometry is a separate computed value and does not correct the source data. | #166558 Body; AR_Ruum #166579 | high |
| bfd1e592 | 1.korrus sum of valid labels = PENDING (48 valid of 50). 108 and 109 carry '0.000' placeholders, which add nothing. This is indicative only, not a certified NFA. | 1.korrus spaces | medium: sum awaiting show; '0.000' treated as invalid |
