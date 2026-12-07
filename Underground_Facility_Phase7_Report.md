# Underground Facility - Phase 7: Rooms 13-16

Completed and saved in the existing `/Game/Maps/Underground_city_lvl` on 29 October 2026.

## Completed areas

| Area | Contents | Preview |
|---|---|---|
| 13 Utility / maintenance | Generator-like machinery on mounting plinths, circulation pump, electrical cabinet, overhead feed and riser, valve wheel, ventilation, cable tray, maintenance bench and tool rack. Warm industrial illumination with a localized warning light. | [Room 13](Room13_Phase7_Preview.png) |
| 14 Workshop / tool room | Two purpose-arranged workbenches, drawers, hammer and ring-tool racks, drill-like repair equipment, vise, parts shelves and labelled bins, spare bearings and a task lamp. Existing surgery stairs and gate approach remain clear. | [Room 14](Room14_Phase7_Preview.png) |
| 15 Main security corridor | Repeating overhead frames, pipes, cable trays, wall lights, access displays, drains, route labels and limited edge debris across the two upper links, lower crossing and extended stair landing. Added one unlocked metal checkpoint door using the existing Blueprint. | [Room 15](Room15_Phase7_Preview.png) |
| 16 Damaged service corridor | Damaged panel overlays, exposed pipework, hanging cable segments, broken light fixtures, static leak streaks and wet patches, fallen ceiling pieces and red guide lights along the main lower spine and narrow utility spine. | [Room 16](Room16_Phase7_Preview.png) |

The existing extended landing already connects the lower crossing to the service spine. Its repaired geometry was retained rather than replaced or realigned. Repeating fittings stay within their assigned corridor segments, and damage/debris remains near the sides of the walking routes.

## Checkpoint behavior

The checkpoint is a new level instance of the existing `/Game/Blueprints/Doors/BP_Door`, with its established interaction and opening logic. Its clear opening is approximately 200 cm wide and 280 cm high. Door/frame materials and component sizes are instance overrides; the Blueprint asset and existing door instances were not edited.

The door is saved **closed and unlocked**. A navigation query across it is blocked while closed, which is expected for its collision. The runtime crossing was tested after opening it through its existing `OpenDoor` function: it reached a 90-degree open pivot and the player crossed successfully.

Whole-level navigation was checked in Play mode with this checkpoint open. All 31 floor areas then had complete paths from the player-start area. This result does not claim that AI can path through a physically closed door. No guard chase simulation was performed.

## Reuse and assets

Reused the existing modular box, cylinder and torus meshes, Starter Content and the material library from earlier phases. Only one missing project material was created:

`/Game/Maps/Underground_City_Geometry/M_Service_Damp`

It provides the dark, low-roughness finish for static service-corridor leak marks. These are environmental wet patches, not a fluid simulation or new flooded area. Machinery, tools and access displays are environmental dressing, not new repair, power, inventory or access-control gameplay.

All additions remain editable 3D pieces under `Underground_City/Room_13` through `Room_16`. No replacement level or image backdrop was used.

## Verification

- Pre-phase actors: 3,939. Original actors missing: 0. Original location, rotation or scale changes: 0.
- Added actors: Room 13: 46; Room 14: 90; Room 15: 314; Room 16: 37. Total additions: 487. Final level: 4,426 actors.
- Room 13 and 14 local route checks passed before corridor work. Room 15's closed-door checks validated its approach and the other corridor connections; the crossing was separately validated with the door opened. Room 16 checks covered both service spines and the office, washroom, utility and workshop branches.
- Every new static-mesh piece fits within its assigned room/corridor footprint and below its original ceiling. No added pipes extend into unrelated rooms.
- Twelve tests with the actual `BP_Player` passed: utility entry; utility-to-service route; workshop north entry; repair-bench access; checkpoint crossing; upper eastern link; lower crossing; original basin stairs/extended landing; main service spine; office branch; washroom branch; surgery/workshop connection.
- Runtime navigation audit: 31 complete floor-area routes, no partial paths, with the checkpoint open. Room 07 continues to be tested at its dry perimeter because the basin is intentionally excluded from navigation.
- The checkpoint was restored by ending Play mode, and its saved editor state was verified as closed and unlocked with a zero-degree pivot.
- Saved and reopened the map, then repeated actor preservation, room-boundary and saved-door-state checks. The utility label was also moved above its vent to avoid overlap, and saved again.
- The new material asset exists on disk and passed its creation-time compilation assertion. The final save succeeded with no dirty map packages.
- Exported and visually inspected all four area previews.

These are layout, collision, player movement and navigation checks. No performance benchmark or new AI door behavior is claimed.

## Files and recovery

Changed map: `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap`.

New material: `C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_City_Geometry/M_Service_Damp.uasset`.

Pre-phase saved-map backup: `C:/Users/vk285/Documents/New folder/Facility_Phase7_Backup_20261029/Underground_city_lvl.umap`.

Evidence beside this report: `phase7-preparation.json`, each area's construction and validation JSON, `phase7-door-verification.json`, `phase7-checkpoint-closed.json`, `phase7-player-traversal.json`, `phase7-runtime-navigation.json`, `phase7-final-validation.json`, `phase7-reload.json` and `phase7-signage-adjustment.json`.

Original stairs, landscape, existing rooms and level connections, gameplay Blueprints, `LVL_Facility`, project defaults and global rendering settings were preserved. Phase 8 covers Rooms 17-18: isolation/quarantine cells and the lower exit/security gate.
