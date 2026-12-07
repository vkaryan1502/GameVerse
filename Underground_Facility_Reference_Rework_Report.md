# Underground Facility — Reference Comparison and Visual Rework

Existing level: `/Game/Maps/Underground_city_lvl`, in `C:\Users\vk285\Documents\Shadow_Escape\ShadowEscape.uproject`.

Reference: [Underground Research Facility Level Map](<C:/Users/vk285/Downloads/Underground Research Facility Level Map.png>).

## What was wrong with the previous result

The previous version established room functions and a playable route, but its smooth grid materials, primitive furniture, glowing placeholder screens and sparse ceiling services did not meet the reference's visual detail. Passing navigation tests did not establish visual similarity.

This rework changes the actual editable Unreal environment. The room layout, stair geometry, landscape and gameplay systems are retained.

## Comparison by area

| Area | Reference feature targeted in this rework | Updated level preview |
|---|---|---|
| 01 Central hall | Flat circular research-floor landmark instead of a tall instrument; warm floor practicals, equipment banks, textured metal and concrete, ceiling services | [Room 01](<C:/Users/vk285/Documents/New folder/Room01_ReferenceRework_Preview.png>) |
| 02 Research chamber | Examination pads and restraints inside the existing two containment units; pipework, practical lighting and textured equipment | [Room 02](<C:/Users/vk285/Documents/New folder/Room02_ReferenceRework_Preview.png>) |
| 03 Observation lab | Six reinforced observation-glass fronts, cool enclosure lighting, equipment fasteners and retained central aisle | [Room 03](<C:/Users/vk285/Documents/New folder/Room03_ReferenceRework_Preview.png>) |
| 04 Storage | Horizontal chemical vessel between the shelves, bands and supports, warmer industrial lighting and worn surfaces | [Room 04](<C:/Users/vk285/Documents/New folder/Room04_ReferenceRework_Preview.png>) |
| 05 Animal holding | Textured metal cages, corrected overhead pipe direction, flanges, ventilation and caged practical lights | [Room 05](<C:/Users/vk285/Documents/New folder/Room05_ReferenceRework_Preview.png>) |
| 06 Control | Detailed static telemetry displays, opposing control desks and chairs; console split to keep the lab doorway clear | [Room 06](<C:/Users/vk285/Documents/New folder/Room06_ReferenceRework_Preview.png>) |
| 07 Water lab | Restrained teal accents, textured basin/walkway surfaces, services and warmer perimeter practicals; dry access routes retained | [Room 07](<C:/Users/vk285/Documents/New folder/Room07_ReferenceRework_Preview.png>) |
| 08 Research workshop | Central laboratory island, sample containers and instrument tray, recognizable microscope, detailed displays and service runs | [Room 08](<C:/Users/vk285/Documents/New folder/Room08_ReferenceRework_Preview.png>) |
| 09 Office | Worn concrete/metal, workstation knee openings, warm practicals, detailed monitor surfaces and overhead services | [Room 09](<C:/Users/vk285/Documents/New folder/Room09_ReferenceRework_Preview.png>) |
| 10 Dormitory | Rounded mattress/pillow/blanket geometry, industrial wall lighting and overhead trays around the existing bunk layout | [Room 10](<C:/Users/vk285/Documents/New folder/Room10_ReferenceRework_Preview.png>) |
| 11 Washroom | Actual hollow washbasin geometry replaces box rims; ceramic material, pipework, lighting and ceiling tray | [Room 11](<C:/Users/vk285/Documents/New folder/Room11_ReferenceRework_Preview.png>) |
| 12 Surgery | Multi-lens surgical light, textured stainless equipment, detailed monitors, tray and service details | [Room 12](<C:/Users/vk285/Documents/New folder/Room12_ReferenceRework_Preview.png>) |
| 13 Utility | Machinery surfaces, flange connections, fasteners, ventilation, caged practicals and overhead cable trays | [Room 13](<C:/Users/vk285/Documents/New folder/Room13_ReferenceRework_Preview.png>) |
| 14 Workshop | Textured work surfaces and equipment, practical wall lamps and denser overhead services | [Room 14](<C:/Users/vk285/Documents/New folder/Room14_ReferenceRework_Preview.png>) |
| 15 Security corridors | Textured concrete, directional overhead light, wall practicals, service runs and trays; checkpoint operation retained | [Room 15](<C:/Users/vk285/Documents/New folder/Room15_ReferenceRework_Preview.png>) |
| 16 Service corridors | Repeating overhead trays and pipe connections; existing damage/clutter and clear walking route retained | [Room 16](<C:/Users/vk285/Documents/New folder/Room16_ReferenceRework_Preview.png>) |
| 17 Quarantine | Operable barred isolation doors with lock plates, industrial light strips replacing editor spheres, wall fixtures and monitoring | [Room 17](<C:/Users/vk285/Documents/New folder/Room17_ReferenceRework_Preview.png>) |
| 18 Exit | Reinforced operable grille gate, metalwork, warning lighting, nearby services and retained exterior connection | [Room 18](<C:/Users/vk285/Documents/New folder/Room18_ReferenceRework_Preview.png>) |

## Shared construction changes

- Rebuilt existing wall, floor, ceiling, charcoal equipment and brushed-alloy materials using verified Starter Content textures and normal maps with world-aligned projection. Reduced excessive emissive clipping.
- Replaced 162 suitable box-shaped equipment components with a reusable beveled mesh. Reused original materials and transforms except where a deliberate furniture or landmark redesign required a change.
- Added reusable caged wall fixtures, cable trays, pipe flanges, clamps, ventilation grilles and equipment fasteners throughout the 18 areas.
- Corrected overhead pipes from earlier phases that extended outside their rooms.
- Replaced the 111 broad architecture point lights with downward spotlights. Added localized practicals, retained the project's rendering configuration and did not force Nanite onto low-poly props.
- Replaced the previous round surface-wear overlays with textured architecture. Removed obsolete screen-readout bars so the new display graphics remain visible.
- New geometry is organized under each room's `Reference_Rework` folders. The existing door Blueprint assets and gameplay graphs were not edited; visual door components are per-instance changes in this map.

## New assets

Ten missing assets were created and reused: seven static meshes (beveled equipment box, caged sconce, isolation door, exit grille, cable tray, padded furniture, hollow washbasin), one telemetry texture and two materials (telemetry display and porcelain). `reference-new-assets.txt` records the exact asset filenames.

Original map and geometry/material assets were backed up to `Facility_Reference_Rework_Backup_20261029` before editing.

## Validation

The first traversal pass detected that the opposing control console blocked the direct control-to-lab doorway. The console was divided into two sections around the opening. A fresh final pass then passed all 29 actual-player movement tests, including that doorway, the laboratory island, all four isolation cells, stairs, the grille gate and the continuous main-hall-to-exterior route. All 31 existing floor-area navigation paths were complete with doors open.

The final saved-map audit verifies all 18 room groups, unchanged protected floor/wall/ceiling/stair/partition transforms, architecture collision, resolved meshes/materials and eight doors saved closed and unlocked. The map was reopened and audited again. Detailed results are in `reference-final-validation.json`, `reference-player-traversal.json` and `reference-runtime-navigation.json`.

The editor crashed once while starting a later play test. Saved work was recovered, and the final successful tests ran in a fresh editor session. The desktop helper also lost its window connection; the supported editor startup scripting interface restored validation. No engine plugin or project security setting was disabled.

Five-second measured Play-in-Editor samples after warmup, with editor overhead and a roughly 60 FPS cap:

| View | Mean frame time | Approximate FPS | 95th percentile frame time |
|---|---:|---:|---:|
| Hall | 17.11 ms | 58.45 | 19.86 ms |
| Water chamber | 16.79 ms | 59.55 | 16.83 ms |
| Quarantine | 16.67 ms | 59.98 | 16.68 ms |

These are editor measurements, not packaged-build or standalone GPU benchmarks. Background CPU throttling was temporarily disabled for measurement and restored afterward.

## Remaining visual differences

This is a substantial material, lighting, geometry and dressing rework, but it is not a one-to-one reproduction of the reference's bespoke model detail. Many laboratory/medical props still use procedural construction. The reference's animals, organic clutter, fine damage decals and dense unique equipment are not fully reproduced. The reference uses cutaway illustration views; the previews here show the actual playable environment.

No Fab pack was purchased or imported. A potential detailed-equipment source located during research is [Realistic Lab. Laboratory Equipment by Jaime Perez](https://www.fab.com/listings/7ed23e9c-653b-4166-a962-89533605812f), whose listing describes 31 objects including a microscope, centrifuge and glassware. Current price, license suitability and explicit UE 5.8 support were not verified, so it is not included in this project or counted as completed work.

## Before and after

[Previous central hall](<C:/Users/vk285/Documents/New folder/Room01_Phase9_Preview.png>) → [Reworked central hall](<C:/Users/vk285/Documents/New folder/Room01_ReferenceRework_Preview.png>)

[Previous quarantine passage](<C:/Users/vk285/Documents/New folder/Room17_Phase9_Preview.png>) → [Reworked quarantine passage](<C:/Users/vk285/Documents/New folder/Room17_ReferenceRework_Preview.png>)


The final cleaned map contains 5,939 actors. Temporary profiling settings were restored, no dirty map/content packages remained, and the project was reopened without the temporary startup scripting flag.

