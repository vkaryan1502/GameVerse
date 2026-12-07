# Underground Facility — Phase 8

Phase 8 dresses the existing isolation cells (Room 17) and lower exit/security gate (Room 18) in `/Game/Maps/Underground_city_lvl`.

## Environment changes

- Room 17: four reinforced, operable isolation doors with small observation windows; cell IDs, monitoring panels, emergency controls, red warning lights, sparse cots and abandoned equipment. One cell has minor damaged/abandoned details. The cross-passage stays clear.
- Room 18: a reinforced security gate, concrete supports, hazard markings, red warning lamps, access display, electrical panel, overhead feeders, floor grates and exit signage. The gate connects to the existing exterior stairs and landscape.
- Added 143 placed actors: 73 in Room 17 and 70 in Room 18. Reused existing meshes/materials and the existing BP_Door Blueprint. Created one missing reinforced observation-door mesh by merging existing geometry. No new gameplay was added.
- New doors are saved closed and unlocked. No win trigger, keycard requirement or new interaction system was added.

## Validation

Validation results and previews accompany this report. Existing actor transforms, new mesh bounds, saved door states and integrated observation-door mesh persistence are checked before and after reopening the map. Runtime checks open the existing unlocked doors through their Blueprint function and use the actual player character for cell entries, passage crossings, gate traversal, exterior stairs and a continuous main-hall-to-exterior walk. The navigation audit covers all 31 existing floor areas with doors open. The reinforced observation-door mesh is assigned to the existing moving DoorMesh component. This avoids an attachment-transform issue found and fixed during reopen validation.

Phase 9 remains the separate final environment/performance pass.

## Artifacts

- `phase8-final-validation.json`: final saved-map checks.
- `phase8-player-traversal.json`: player movement results.
- `phase8-runtime-navigation.json`: 31-area navigation and four integrated observation-door checks.
- `phase8-regional-validation.json`: new geometry bounds and approaches.
- `Room17_Phase8_Preview.png`, `Room18_Phase8_Preview.png`: saved editor previews.
- `Facility_Phase8_Backup_20261029/Underground_city_lvl.umap`: pre-phase map backup.


Final result: all ten player traversal tests passed; all 31 floor-area paths were complete with doors open; all four integrated observation doors opened correctly. All 4,426 pre-phase actors retain their original transforms. Final map: 4,569 actors, no new mesh bounds errors, five new doors saved closed/unlocked, no dirty map packages. The observation-door mesh and appearance were verified after reopening before the final runtime tests.

