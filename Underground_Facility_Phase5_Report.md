# Underground Facility - Phase 5: Rooms 06-08

Completed and saved in the existing `/Game/Maps/Underground_city_lvl` on 29 October 2026. Each room was built and inspected, then its routes and vertical clearances were checked before moving on to the next room.

## Room 06 - Security and control

Added two operator desks and computers, chairs, radio equipment, six wall-mounted camera-status displays, two server cabinets, an emergency control panel, overhead cable management, room signage and abandoned logs. Existing local lights were retuned and two blue monitor fills added.

The six camera displays use inexpensive static emissive surfaces with `SIGNAL LOST` channel labels. They are not live SceneCapture feeds. The emergency switches are visual room dressing; no new facility shutdown gameplay was introduced.

[Room 06 preview](Room06_Phase5_Preview.png)

## Room 07 - Infected-water experiment chamber

Built a separate raised industrial basin on the existing room floor. Its foundation, walls, water plane, decks, railings and stairs are independently editable actors. No original floor was cut, moved or replaced, and no water was placed in surrounding rooms.

Added perimeter metal walkways, supports, inner and outer safety rails, two four-step access stairs, treatment storage tanks, a pump, inlet/outlet pipework, valve wheels, chemical drums, pump controls, warning signs and waterline debris. Room lighting uses teal fills and localized red warnings.

Key dimensions:

- Basin outer footprint: 1,300 x 1,050 cm.
- Water surface: 1,200 x 950 cm, at Z=247 cm.
- Original room floor: Z=180 cm; raised walkway: Z=280 cm.
- Walkways: 140-150 cm wide; safety rail height: approximately 105 cm.
- Each new access stair: four 25 cm risers, 45 cm treads and 160 cm width.

Created one missing water material instance, `/Game/Maps/Underground_City_Geometry/MI_R07_Infected_Water`, using the existing Starter Content `M_Water_Lake` parent. Its dark teal color override was verified by readback. The existing water shader provides the surface appearance and reflections.

The water surface has no collision. Inner railings protect the basin edge, and a dedicated `NavArea_Null` modifier excludes the basin interior from navigation. Projection onto the basin floor returns no navigable point, including after reopening the saved map. AI navigation remains on the dry floor and decks.

This is an environmental water basin. It does not introduce swimming, fluid simulation, infection damage or water gameplay.

[Room 07 preview](Room07_Phase5_Preview.png)

## Room 08 - Research workshop

Added a long laboratory bench with drawers and reagent jars, a research computer and chair, an instrument bench with a compact centrifuge and analyser, chemical storage, specimen cold storage, three wall shelves with instrument cases, service pipework and wall-mounted experiment/evacuation records. Loose papers and an abandoned sample case suggest a hurried evacuation. Existing room lights were retuned and two blue instrument fills added.

No suitable microscope asset existed to reuse, so no improvised microscope was added. Instruments, refrigerator, glassware and documentation are visual equipment, not new inventory or research mechanics.

[Room 08 preview](Room08_Phase5_Preview.png)

## Verification

- Original actors at the start of Phase 5: 3,037. Original actors missing: 0. Original location, rotation or scale changes: 0.
- Additions: Room 06: 107 actors; Room 07: 176; Room 08: 104. Total additions: 387. Final level: 3,424 actors.
- Reused existing meshes and the earlier material library. The water instance was the only new project asset. Existing gameplay Blueprints were not edited.
- All new static-mesh pieces fit between their room's original floor and ceiling. Existing stairs, landscape, geometry and room connections remain unchanged.
- Room-level navigation checks passed: four routes in Room 06, seven in Room 07 and five in Room 08.
- All 31 floor areas retain complete dry navigation access from the player-start area. Room 07 is checked at its dry west perimeter because its original floor centre is now deliberately inside the excluded basin.
- Twelve tests with the actual `BP_Player` passed in Play mode: control aisle; connecting control/workshop door; workshop aisle; workshop south stairs; Room 07 dry perimeter; north basin stair up and down; west walkway; full deck circuit to the east walkway; south basin stair down and up; existing north stairs into Room 07.
- The existing control/workshop door was opened through its existing Blueprint function for the runtime crossing test. No door logic, lock rules or Blueprint assets were changed.
- Saved and reopened the map, then repeated original-actor preservation, new-mesh height, whole-level navigation and basin exclusion checks. All passed. Final save succeeded with no dirty map packages.
- Exported and visually inspected the three final room previews.

These are collision, layout and player movement checks. No guard chase simulation or performance benchmark is claimed. Room-specific equipment is constructed from editable modular pieces using existing assets, rather than a purchased photoreal laboratory pack.

## Files and recovery

Map: `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap`.

Water instance: `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_City_Geometry/MI_R07_Infected_Water.uasset`.

Pre-phase saved-map backup: `C:/Users/vk285/Documents/New folder/Facility_Phase5_Backup_20261029/Underground_city_lvl.umap`.

Additions are organized under `Underground_City/Room_06`, `Room_07` and `Room_08`.

Evidence beside this report: `phase5-preparation.json`, each room's construction/validation JSON, `phase5-water-instance-probe.json`, `phase5-basin-safety.json`, `phase5-player-traversal.json`, `phase5-basin-stair-recheck.json`, `phase5-final-validation.json` and `phase5-reload.json`.

Rooms 01-05, the remaining rooms, existing gameplay systems, `LVL_Facility`, project defaults and global rendering settings were preserved. Phase 6 covers Rooms 09-12: office/records, dormitory, bathroom/showers and surgery/autopsy.
