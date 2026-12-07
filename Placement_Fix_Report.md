# Placement and door fixes — 30 October 2026

Updated `/Game/Maps/Underground_city_lvl` in the existing ShadowEscape project.

- Moved unsupported vent/grille/conduit assemblies from stair and corridor openings onto finite solid wall segments. Moved each assembly together.
- Seated wall sconces, panels and their associated parts against actual wall surfaces.
- Moved the four existing wall research bays and selected nearby storage cabinets flush to their walls; kept their attached equipment and small details together. Central furniture and room layout were preserved.
- Replaced the three instances using the old glazed Starter Content door with a solid industrial security door and simple metal frame. Existing BP_Door interaction, locking and hinge setup remain in use. Cell bars and the lower gate were preserved.
- Created only the two missing reusable door/frame meshes. No gameplay Blueprints or C++ were added.

Validation:

- All 29 actual player traversal checks passed, including stairs, doorways and the full facility exit route.
- All 31 floor navigation checks completed.
- All 105 adjusted groups have their rear bounds 0.2 cm from their selected supporting wall face; no unresolved placement groups.
- Three replacement doors block collision when closed and clear the doorway when rotated open in the editor collision probe. Runtime Blueprint opening reached 90 degrees and player passage succeeded.
- Reloaded the saved level and confirmed the replacement meshes and frames persisted.
- Actor count remained 5,938. No actor transforms changed outside the explicit placement list. No dirty map/content packages remained after saving.

Backup: `Facility_Placement_Fix_Backup_20261029/Underground_city_lvl.umap`.

Preview files: `Placement_03_Preview.png` (clear stair opening), `Placement_06_Preview.png` (door), `Room16_ReferenceRework_Preview.png` (wall-mounted service fixtures).

Detailed evidence: `placement-plan.json`, `placement-layout-validation.json`, `placement-final-validation.json`, `placement-player-traversal.json`, `placement-runtime-navigation.json`, `placement-door-probe.json`.
