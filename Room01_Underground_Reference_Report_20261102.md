# Room 01 — Industrial Containment Hall

Updated `/Game/Maps/Underground_city_lvl`, following the user's explicit map confirmation. The Room01–04 layout in LVL_Z13_ContainmentHall was not revised.

## Inspection and recovery

Read the supplied brief and studied its reference image. Inspected the saved Room01 floor, walls, ceiling, stair, portals, equipment and central landmark, then captured the actual starting interior. The existing hall measures approximately 25.8 × 35.4 m, with floor Z720 and roof underside Z1220. Its front stair is approximately 810cm wide and its east stair connects to the existing Room02. These established dimensions and routes were preserved rather than forcing a 20 × 20 m shell across connected architecture.

Recoverable pre-change backup: `Underground_Before_Room01_20261102.umap` in this workspace. All map edits used Unreal Editor APIs; the backup is a file copy, not a binary map edit.

## Changes

- Replaced the oversized offset circular marker with a layered mechanism centred at (-1530, -5310), the midpoint of the existing hall. Its outer diameter is approximately 13.24m, proportional to the existing wider footprint. It includes concentric steel frames, segmented annular deck, circular grilles, clipped inner hatch slats, cross braces, hazard ring and eight recessed light housings. Decorative surfaces are nonblocking above the original continuous floor.
- Added two framed glass containment chambers symmetrically against the far wall, each approximately 440cm wide. Added examination platforms, restraints, cool interior lights, different status indicators, research desks and control displays. Empty examination pads are the permitted specimen fallback.
- Added paired front research consoles, dual monitors, chairs, research papers, low perimeter cables, recessed wall panels, structural piers and warm wall fixtures.
- Added two sealed red-lit side-door landmarks flanking the existing central front staircase. They are placed against existing solid wall and do not falsely open into missing rooms. Added a sealed central rear service-door landmark between the chambers.
- Retained the broad original staircase and added industrial rail posts and handrail segments. Retained the existing roof, ceiling structure, ducts, trays, perimeter equipment and Room02 portal.
- Disabled superseded central marker pieces and their collision while retaining them for recovery. Cleared the navigation debug presentation and reviewed the final interior in game view, with the roof intact.

Existing materials, glass, Poly Haven desks/chairs and existing SketchFab displays were reused. Four missing merged static meshes were created under `/Game/Maps/Underground_City_Geometry`, prefixed `SM_R01_RefMatch_`: Annular_Dark_Deck, Concentric_Steel_Frames, Circular_Grilles and Safety_Ring. Repeated grille/ring details are combined into these meshes instead of hundreds of separate actors. There are 198 new room actors. No new Blueprints, C++, downloads, audio or global rendering changes were added.

## Validation performed

The map saved and reopened successfully. A protected-actor audit found no missing or moved original floor, wall, ceiling, stair or Blueprint actors. The final interior capture was visually reviewed against the reference's central ring, paired far chambers and perimeter composition. The roof was never removed or hidden for capture.

Actual Play-mode movement tests used the existing player character and runtime navigation paths. All three paths were complete and the player reached each destination:

| Route | Result | Movement time |
|---|---|---|
| Hall central route | Walked successfully | 4.44 s |
| Across circular mechanism | Walked successfully | 3.22 s |
| East stair connection into Room02 | Walked successfully | 4.42 s |

Tests temporarily froze guards and set the player's speed to 600cm/s in PIE only. Stopping PIE reverted that temporary state. PIE was confirmed stopped afterwards. The level was saved again.

## Remaining differences and limits

This is a revision toward the reference, not an exact reproduction. The existing connected hall remains rectangular and larger than the concept's suggested square room; the original broad stair remains. The containment pads are empty. Bespoke creature models, dense lab clutter, specific blood decals and the concept's detailed surface wear are not reproduced. The intact roof prevents capturing the same cutaway top-down angle, so the final comparison uses an elevated interior view.

The Play session reported the existing BP_ShadowEscapeGameInstance SpawnSound2D/FadeIn error at startup. HUD StaminaReference/InventoryReference teardown warnings also appeared when stopping PIE. These unrelated Blueprint functions were not modified. The movement tests passed despite those errors, but the session is not reported as error-free.

Target RTX3050/4GB performance was not benchmarked, and no target frame-rate claim is made. The new ring/grille geometry is merged, glass is limited to the two focal chambers, and small accent lights have short attenuation ranges with shadows disabled.

Evidence: `r01-live-route-progress.json`, `r01-new-reference-polish-result.json`, `R01_NewReference_Before.png`, and `R01_NewReference_After.png` in this workspace.
