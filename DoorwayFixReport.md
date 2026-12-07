# Guard doorway chase fix

Updated the existing `/Game/Maps/LVL_Facility` navigation configuration. No new gameplay asset, C++ code, door interaction system or guard behaviour was added.

## Cause

The level's RecastNavMesh used Static generation. After a door animated open, its original closed position still blocked the AI's navigation route. This was reproduced on all four placed doors: they visibly reached90 degrees, but navigation continued routing around their closed positions.

The default19 cm navigation voxels were also too coarse for the roughly90 cm door opening after accounting for the existing35 cm navigation radius and the open door panel. Dynamic generation alone did not resolve the clearance problem. A5 cm grid improved it but still sent one reverse route around the frame. The final2.5 cm grid resolved all tested routes.

## Saved change

Existing `RecastNavMesh-Default` in `LVL_Facility`:

- Runtime Generation: **Dynamic**.
- Resolution cell sizes: Low10 cm, Default2.5 cm, High2.5 cm.
- Existing10 cm vertical cells,35 cm step height and35 cm navigation radius retained.
- Existing guard capsule, door meshes, physical collision, opening timelines, keycard rules, chase logic and closed-door blocking retained.

Only the existing level was changed. Door and guard Blueprints needed no graph changes. The editor automation scripts are authoring/validation tools outside the game; they are not runtime dependencies.

## Verification

- All four open doors now have a direct navigation path through their opening.
- **16/16 movement checks passed:** the existing guard walked to the other side and crossed inside the opening for all four doors in both directions.
- **8/8 chase/regression checks passed:** existing sight/detection entered chase, the running Behaviour Tree drove the guard through an actual doorway, and all four doors blocked the direct route again after closing.
- Play mode was stopped, preserving the editor's original door/player/guard state.

Evidence in this folder:

- `doorway-static-paths-before-fix.json`
- `doorway-guard-movement-tests.json`
- `doorway-chase-regression-tests.json`
- `doorway-fix-save.json`

Backups: `Doorway_Backup_20261029` contains the pre-change map and existing door asset. No packaged build was produced. A manual chase through the level's actual room layout is a useful final visual check.
