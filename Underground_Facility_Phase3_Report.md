# Underground Facility - Phase 3: Room 01

Completed and saved in the existing `/Game/Maps/Underground_city_lvl` on 29 October 2026.

## Room 01 construction

- Added a circular research dais, floor grate, segmented alloy rim and central instrument. The dais rises 12 cm above the original floor, below the player's 45 cm maximum step height.
- Added four scientific workstation bays with desks, drawer pedestals, monitors, keyboards, analysers, chairs and glass specimen displays. Eight illuminated sample vessels provide a laboratory landmark along the walls.
- Added four archive cabinets, two electrical panels, ventilation ducts, exposed pipe runs, transverse ceiling beams and four reinforced perimeter pillars.
- Added industrial luminaires, cold blue task lighting, red emergency lighting, warning and room signage, floor drains, equipment cases and scattered documents.
- Finished 16 Room 01 wall sections with a world-space aged-concrete material, including low-level moisture staining. Other rooms retain their Phase 2 materials.
- Framed the main corridor and research annex entrances with security portals and visibly retracted door panels. These are fixed-open architectural pieces; they do not add new door interaction logic or access restrictions.
- Reused existing box, cylinder, torus, chair and Starter Content materials. Created eight missing reusable material assets. All geometry is editable 3D in Unreal; no image backdrop or replacement map was used.

## Lighting and circulation

Only the 12 existing Room 01 point lights were retuned. Seven local lights were added: four task lights, two red emergency lights and one central fill. Global exposure, rendering settings and all other rooms' light settings were left unchanged.

The room keeps the existing stair geometry, elevations, floor, ceiling, landscape and connections. Major equipment is placed along perimeter bays. The central instrument has an open circulation route around it, and the two security portals retain approximately 8.1 metres of stair clearance with 3.5 metres of clear height.

The visual result uses modular, constructed laboratory equipment and existing Starter Content, rather than purchased photoreal laboratory props. Sample displays and documents are environmental dressing, not inventory pickups. The remaining 17 rooms were not dressed in this phase.

## Verification

- Compared all 1,521 pre-phase actors against the pre-phase editor snapshot: none missing and no transform changes.
- Added 386 Room 01 actors; final map contains 1,907 actors.
- Checked every new static-mesh actor's vertical bounds: all fit between the existing floor at Z=720 cm and ceiling at Z=1220 cm.
- All eight new materials compiled without errors.
- All 31 floor areas remain reachable from the player-start area with complete navigation paths.
- Ran the actual `BP_Player` in Play mode through six movement routes: main corridor stairs, research annex stairs, west workstation, east workstation, north archive and a crossing around the central instrument. All six passed with collision enabled and no jumping or bypass of the existing movement system.
- Saved the map, reopened it from disk and repeated actor preservation and navigation checks. No map package remained dirty after the final save.
- This phase checks movement and layout, not a full performance benchmark or guard chase simulation.

## Assets and recovery

Map: `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap`

New materials in `/Game/Maps/Underground_City_Geometry`:

- `M_Lab_Equipment_Charcoal`
- `M_Lab_Brushed_Alloy`
- `M_Lab_Status_Cyan`
- `M_Lab_Light_Diffuser`
- `M_Lab_Emergency_Red`
- `M_Lab_Safety_Yellow`
- `M_Lab_Document_Paper`
- `M_R01_Aged_Concrete`

Additions are organized under `Underground_City/Room_01` in the Outliner.

Pre-phase saved-map backup: `C:/Users/vk285/Documents/New folder/Facility_Phase3_Backup_20261029/Underground_city_lvl.umap`.

Evidence beside this report: `phase3-preparation.json`, `phase3-construction.json`, `phase3-refinement.json`, `phase3-editor-validation.json`, `phase3-player-traversal.json`, `phase3-final-validation.json`, and `phase3-reload.json`.

Inventory, health, pickup UI, existing door Blueprints, guard logic, project defaults and `LVL_Facility` were not modified. Phase 4 covers Rooms 02-05, one room at a time.
