# Underground Facility - Phase 4: Rooms 02-05

Completed and saved in the existing `/Game/Maps/Underground_city_lvl` on 29 October 2026. Each room was built, inspected, checked for navigation and vertical clearance, and saved before constructing the next room.

## Completed rooms

| Room | Contents | Preview |
|---|---|---|
| 02 Experimental containment | Two raised containment units with glass observation panels, pressure vessels and reservoirs; a research console; chemical cabinets; overhead fluid pipes; shutdown panel; dropped instruments and a disconnected hose; red and cool industrial lighting. | [Room 02](Room02_Phase4_Preview.png) |
| 03 Animal observation laboratory | Six individual empty steel enclosures, observation panes, monitoring displays, two examination tables, supply storage, a workstation, drainage, overhead services, bedding, bowls and abandoned records. A wide central lane and side access routes remain open. | [Room 03](Room03_Phase4_Preview.png) |
| 04 Small storage | Two four-tier shelving bays, chemical drums, cardboard supply boxes, barrels, medical crate, toolbox, broom and bucket, electrical panel and damaged packaging. Warm room lighting and a clear central aisle. | [Room 04](Room04_Phase4_Preview.png) |
| 05 Animal holding | Four larger steel holding cages with framed gates and locks, observation panes, feed and water bowls, bedding, transport crates, cleaning equipment, drains and pipework. One enclosure has missing and bent bars, a damaged lock, loose latch and scrape marks. Local red emergency lighting marks the exits. | [Room 05](Room05_Phase4_Preview.png) |

No suitable animal assets were available, so the enclosures are empty with evidence of previous occupancy, as specified in the brief. No improvised animal models or creature characters were added.

The cages, scientific equipment, monitors, shutdown controls and supplies are environmental dressing. Cage gates and control panels do not introduce new interaction logic, inventory items, live camera feeds or experiment gameplay. Existing player, inventory, guard and door Blueprints were not changed.

## Reuse and organization

Reused the existing modular box mesh, Starter Content cylinders and the material library from earlier phases. One missing material was created: `/Game/Maps/Underground_City_Geometry/M_Lab_Cardboard_Brown`, derived from the existing paper material with a brown cardboard finish. It compiled without errors.

Additions are organized in `Underground_City/Room_02` through `Room_05`. All props remain editable 3D pieces in Unreal. This is constructed modular equipment using existing assets, not a purchased photoreal laboratory pack or a rendered-image backdrop.

Room-local lights and the observation hall's wing/recess lights were retuned. Room 01, the other rooms' lighting, global rendering/exposure settings, project defaults and existing gameplay logic were preserved.

## Verification

- Original actors at the start of Phase 4: 1,907. Missing original actors: 0. Original location, rotation or scale changes: 0.
- Added actors: Room 02: 105; Room 03: 573; Room 04: 86; Room 05: 366. Total additions: 1,130. Final map: 3,037 actors.
- Every new static-mesh piece fits between its room's original floor and ceiling. Existing stairs, floors, walls, landscape and level connections remain unchanged.
- Individual room checks passed: Room 02 had four complete routes, Room 03 five, Room 04 four and Room 05 five. No partial paths or out-of-height meshes were found.
- All 31 existing floor areas remain reachable from the player-start area, with complete navigation paths.
- Ten tests with the actual `BP_Player` passed in Play mode, using ordinary movement and collision without jumping: Room 02 console and return to main hall; Room 03 central aisle and west enclosures; Room 04 stairs up and down; Room 05 south stairs down and up, west cage access and east cage access.
- Saved the map, reopened it from disk and repeated original-actor preservation, new-mesh height and whole-level navigation checks. All passed. Final save succeeded with no dirty map packages.
- Exported and visually inspected the four room previews after reopening the map.

These are layout, collision and movement checks. No performance benchmark or guard chase simulation is claimed.

## Files and recovery

Changed map: `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap`.

New material: `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_City_Geometry/M_Lab_Cardboard_Brown.uasset`.

Pre-phase saved-map backup: `C:/Users/vk285/Documents/New folder/Facility_Phase4_Backup_20261029/Underground_city_lvl.umap`.

Evidence beside this report: `phase4-preparation.json`, the four `phase4-roomXX-construction.json` and `phase4-roomXX-validation.json` files, `phase4-refinement.json`, `phase4-player-traversal.json`, `phase4-final-validation.json` and `phase4-reload.json`.

Phase 5 covers Rooms 06-08: security/control, infected-water laboratory and research workshop. Those rooms were not dressed during Phase 4.
