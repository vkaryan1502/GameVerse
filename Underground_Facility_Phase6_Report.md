# Underground Facility - Phase 6: Rooms 09-12

Completed and saved in the existing `/Game/Maps/Underground_city_lvl` on 29 October 2026. Each room was built, visually inspected, checked for navigation and vertical clearance, and saved before moving to the next room.

## Completed rooms

| Room | Contents | Preview |
|---|---|---|
| 09 Scientist office / records | Two desks and computers, chairs, filing cabinets, bookcases with bound records, research papers, whiteboard, incident notices, desk lamp and archive box. Warm local lighting contrasts with the laboratories. | [Room 09](Room09_Phase6_Preview.png) |
| 10 Staff dormitory | Five two-tier metal bunk beds, ten mattresses with blankets and pillows, ladders and upper guards, personal lockers, staff cabinets, writing desk and chair, notebook, thermos, abandoned bag and emergency supply crate. | [Room 10](Room10_Phase6_Preview.png) |
| 11 Bathroom / showers | Three tiled shower stalls with trays, risers, arms, heads and valves; two washbasins with taps, waste pipes and mirrors; floor drains, overhead water main, a damaged fixture and restrained emergency lighting. | [Room 11](Room11_Phase6_Preview.png) |
| 12 Surgery / autopsy | Operating table with angled headrest, stainless autopsy workbench, suspended surgical light, two wheeled medical carts with monitors and specimen vials, storage cabinets, privacy screen, wash station, waste bin, abandoned tools and non-graphic surface wear. | [Room 12](Room12_Phase6_Preview.png) |

The office's incident review and unresolved water-sample notes imply that staff knew something was wrong. The dormitory uses bedding and personal belongings to read as accommodation. The medical room uses equipment and disorganization without graphic gore.

## Materials, scale and reuse

Reused existing modular meshes, Starter Content chairs, wood, metal and chrome finishes, and the earlier facility material library. Created only two missing project materials:

- `/Game/Maps/Underground_City_Geometry/M_Staff_Bedding`: a muted, rough bedding finish.
- `/Game/Maps/Underground_City_Geometry/M_Staff_Wet_Tile`: world-space 30 cm tiles with grout and subtle moisture-related color variation.

The bathroom floor received the tile material as a component override; its original mesh, collision and transform remain unchanged. New splashbacks and shower partitions use the same tile material. Mirrors use the existing reflective chrome finish rather than additional camera captures.

Bunk mattresses are approximately 98 x 200 cm, within adult human scale. Furniture and fixtures are independently editable 3D pieces. No replacement map or rendered-image backdrop was used.

The current project asset registry contains no suitable toilet mesh. The brief makes toilets conditional on suitable existing assets, so this phase builds the shower and wash area without inventing a poor toilet model.

Environmental desks, lockers, beds, medical equipment and documents do not add new inventory items, bed-climbing mechanics, medical gameplay or fixture interaction logic. Existing gameplay Blueprints were not modified.

## Validation and corrections

- Pre-phase actors: 3,424. Original actors missing: 0. Original location, rotation or scale changes: 0.
- Added actors: Room 09: 117; Room 10: 162; Room 11: 136; Room 12: 100. Total additions: 515. Final map: 3,939 actors.
- Individual navigation checks passed: four routes in Room 09, five in Room 10, four in Room 11 and five in Room 12.
- Twelve tests with the actual `BP_Player` passed in Play mode: office entry and bookcase access; dormitory aisle, bunk-side access and east passage; bathroom entry, shower tray and washbasins; dormitory-to-surgery stairs up and down; surgery circulation and its east exit.
- Final visual inspection caught a bathroom service pipe extending toward the office and shower arms pointing toward the wall. Corrected the orientations of the service pipe, shower arms/valves and tap spouts. These were decorative pieces with collision disabled, so the corrections did not alter the tested collision routes.
- Added a full horizontal and vertical bounds audit after that correction: every new static mesh fits inside its assigned room and below its original ceiling. No new plumbing extends into another room.
- All 31 existing floor areas retain complete dry navigation access from the player-start area. Room 07 continues to be checked at its dry perimeter because its basin interior is intentionally excluded from navigation.
- Both new material assets were saved and verified in the editor and on disk. Their creation-time compilation checks reported no errors.
- Saved and reopened the corrected map, then repeated original-actor preservation, room bounds and whole-level navigation checks. All passed. Final save succeeded with no dirty map packages.
- Exported and visually inspected the final four room previews from the saved level.

These are environment layout, collision and movement checks. No performance benchmark or guard chase simulation is claimed. The room equipment is constructed from editable modular pieces and existing assets, rather than a purchased photoreal furniture or medical pack.

## Files and recovery

Changed map: `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap`.

New materials:

- `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_City_Geometry/M_Staff_Bedding.uasset`
- `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_City_Geometry/M_Staff_Wet_Tile.uasset`

Pre-phase saved-map backup: `C:/Users/vk285/Documents/New folder/Facility_Phase6_Backup_20261029/Underground_city_lvl.umap`.

Additions are organized under `Underground_City/Room_09` through `Room_12`.

Evidence beside this report: `phase6-preparation.json`, each room's construction and validation JSON, `phase6-player-traversal.json`, `phase6-plumbing-alignment.json`, `phase6-asset-verification.json`, `phase6-final-validation.json` and `phase6-reload.json`.

Original stairs, landscape, room connections, Rooms 01-08, remaining rooms, existing gameplay systems, `LVL_Facility`, project defaults and global rendering settings were preserved.

Phase 7 covers Rooms 13-16: utility/maintenance, tool workshop and the two corridor types. Those areas were not dressed during Phase 6.
