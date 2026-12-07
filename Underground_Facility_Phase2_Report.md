# Underground Facility - Phase 2: Modular Architecture

Completed in the existing `/Game/Maps/Underground_city_lvl` on 29 October 2026.

## Changes

- Reused all existing floors, walls, ceilings, corridors and 11 repaired stair groups. All 728 original actors remain, with unchanged location, rotation and scale. Landscape, lighting, player start and mannequin reference remain in place.
- Applied architectural material overrides to 609 existing static-mesh actors. Added two missing reusable world-space concrete materials: `M_Facility_Floor_WorldScale` (100 cm tile grid) and `M_Facility_Wall_WorldScale` (200 cm panel grid). Their scale does not stretch with the large box actors. Both materials compile without errors.
- Added 734 modular steel crown/plinth strips and 48 corner supports using the existing box mesh and Starter Content steel material. Trim has no collision; structural supports have collision.
- Added two suite partitions: control room / research workshop in the left middle chamber, and tool workshop / lower exit in the lower central chamber. The latter uses an L-shaped boundary to preserve the southern entrance landing.
- Reused two instances of the existing `BP_Door`, including its interaction, indicator and opening logic. Both are unlocked for the architectural phase. Starter Content glass doors and frames are fitted to 240 cm wide, 280 cm high openings. No door Blueprint graph was changed.
- Added navigation bounds covering all elevations and the entrance, with a dynamic Recast navigation mesh. Reload verified radius 35 cm and the project-inherited agent height of 144 cm (the attempted per-actor 180 cm value is reset by the navigation system on map load); existing default resolution tiers remain 38/19/19 cm, cell height 10 cm and step height 35 cm. No global navigation or rendering settings changed.
- Organized additions under `Underground_City/Architecture` folders. Final level: 1,521 actors, including 793 additions. Static modular pieces remain individually editable.

## Validation

- Saved the map, reopened it from disk, and repeated the original-actor preservation and navigation audit.
- Original actors missing: 0. Original transforms changed: 0.
- Navigation reaches the other 30 floor areas from the upper main room; the 31st floor is the starting area. No partial paths in the final audit. Both new suite doors were closed for the final editor audit; alternate existing routes remain connected.
- Used the actual `BP_Player` in Play mode: capsule radius 35 cm, half-height 90 cm, movement step height 45 cm.
- Walked all 11 stair connections in both directions without jumping: 22 successful traversals. One initial automated endpoint extended beyond the left-middle landing onto the landscape; the corrected landing-to-room test passed in both directions. No original stair geometry was changed in response to that test setup issue.
- Opened both reused door instances through their existing `OpenDoor` function. Both reached 90 degrees and supported complete navigation paths through their openings.
- Walked the player through each new doorway in both directions: 4 successful traversals.
- Material compilation: no errors. Final map save succeeded; no dirty map packages remained.
- This validates player movement and navigation connectivity. No placed guard exists in this map, so this phase does not claim a guard chase playtest or a performance benchmark.

## Room allocation for later phases

| Room | Existing space / architecture |
|---|---|
| 01 Central hall / entrance | Upper main |
| 02 Research chamber | Upper right annex |
| 03 Observation / experiments | Central hall and recesses |
| 04 Small storage | Right upper nook |
| 05 Animal holding | Right upper chamber |
| 06 Control | West side of left middle chamber |
| 07 Infected-water lab | Right main chamber |
| 08 Research workshop | East side of left middle chamber |
| 09 Office / records | Lower right north |
| 10 Dormitory | Sleeping main |
| 11 Bathroom | Lower right south |
| 12 Surgery / autopsy | Lower west chamber |
| 13 Utility | Sleeping east vestibule and service space |
| 14 Tool workshop | West side of lower central chamber |
| 15 Corridor A | Main links and middle lower crossing |
| 16 Corridor B | Lower right and lower central spines |
| 17 Isolation | Four sleeping cells and cross-passage |
| 18 Lower exit | East lower central chamber and south entrance vestibule |

These are spatial allocations, not completed dressed rooms. Equipment, animals, water, room-specific lighting and props remain for their later phases. Phase 3 is Room 01 dressing and lighting.

## Files and recovery

Changed map: `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap`

New materials: `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_City_Geometry/M_Facility_Floor_WorldScale.uasset` and `M_Facility_Wall_WorldScale.uasset`.

Pre-phase backup: `C:/Users/vk285/Documents/New folder/Facility_Phase2_Backup_20261029/` (original map and original shared box mesh). The shared mesh asset itself was not edited.

Evidence in this report's folder: `phase2-final-validation.json`, `phase2-traversal.json`, `phase2-traversal-recheck.json`, `phase2-pie-door-validation.json`, `phase2-refinement.json`, `phase2-reload.json`, and `facility-phase2-preparation.json`.

Inventory, AI behavior, pickup UI, health, existing project Blueprints, `LVL_Facility`, project defaults and engine settings were not modified.

