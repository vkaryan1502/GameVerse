# Shadow Escape — death, ground drops, keycards and ammunition

Completed 29 October 2026. Runtime changes are entirely in existing Blueprints. No C++ runtime module, duplicate inventory, replacement player, weapon system, new animation, or new pickup asset was created.

## Existing systems inspected

Project: `C:\Users\vk285\Documents\Shadow_Escape\ShadowEscape.uproject` (Unreal Engine 5.8).

- Player: `/Game/Blueprints/Characters/BP_Player`, with Health/MaxHealth, ApplyHealthDamage, Heal, Enhanced Input, flashlight, inventory, and interaction functions.
- Inventory: `/Game/Blueprints/Components/BPC_Inventory`; existing `ST_InventoryItem` struct and `E_ItemType` enum. Quantities, stacking and type capacities remain authoritative here. Ammo capacity is 10; battery capacity 2; medkit capacity 3.
- Existing item classes: BP_ItemBase, BP_Battery, BP_Medkit, BP_Ammo, BP_Keycard_Base and its Blue/Green/Red children.
- Keys are represented both as inventory entries and an OwnedKeycards enum array. Existing BP_Door checks the matching colour in ownership.
- Existing UI: WBP_Inventory, quantity drop dialog and WBP_GameplayHUD. Existing BP_ShadowEscapeGameState owns mission progression and defeat state.
- Guard: existing BP_Guard attack/damage, detection and living-player checks were reused. Its permanent graphs were not changed by this task.
- Player mesh: SKM_Quinn_Simple, skeleton SK_Mannequin, Animation Blueprint ABP_Player, physics asset PA_Mannequin.
- Six existing death sequences were inspected and their end poses sampled. No player firearm, magazine, reserve-ammo variable or reload implementation was found. Ammunition remains exclusively in inventory; reload validation is therefore not applicable to the current project.

## Actual drop problems

The old DropItemQuantity used the player's position with a fixed vertical offset. It checked a horizontal path but did not locate the supporting floor. The generic pickup used inherited potion visuals for different item types and a 0.2 scale for most drops. This could leave tiny, mismatched items floating or positioned incorrectly, particularly on another floor. The pickup actors did not have an intentional short lifespan or a BeginPlay cleanup that explained the symptom.

While validating the replacement, a live Blueprint array reference was also found to become invalid after removing the last stack entry. The new PreparedDropItem snapshot keeps the transferred data stable during the transaction.

## Player death

`CanPerformGameplay` requires positive health and IsDead=false. `ApplyHealthDamage` clamps health and calls the single `Die` function at zero. UpdateSurvivalSystems also catches non-positive health written by another existing path.

Die latches IsDead before other work, records DeathStartedAt, closes inventory and interaction prompts, stops sprint/jump/crouch/movement, disables movement and pawn gameplay input, ignores move/look input, switches the flashlight off, and stops the flashlight/survival timers. Existing action functions and inventory mutation entry points reject a dead player. Repeated damage or Die calls cannot restart the sequence.

Selected existing sequence:
`/Game/Characters/Mannequins/Anims/Death/MM_Death_Front_01.MM_Death_Front_01`

Its duration is approximately 1.10 seconds. It plays once through the player's mesh in single-animation mode, so ABP_Player cannot transition back to idle. Runtime pose sampling showed that the supplied clips did not contain a complete grounded fall on the current player. After 1.15 seconds, BeginDeathRagdoll uses the existing PA_Mannequin physics asset and Ragdoll collision profile to finish the collapse. Three seconds later, FinalizeDeathPose pauses animation and puts the simulated bone bodies to sleep. Capsule collision remains enabled; the player is not hidden or destroyed.

Observed final pelvis height was 34.47 cm and head height 31.34 cm on the test floor at 19.50 cm. The final pose stayed stable, with gameplay locked and stamina unchanged. No skeleton, physics asset, death sequence or Animation Blueprint asset needed modification.

Guard overkill was verified through the existing TryStartAttack, windup and damage path. The guard cancels its attack, clears its dead-player target and rejects another attack. Fresh Play sessions restore health100, IsDead=false, normal input and non-simulating player mesh defaults. No new restart menu or in-place revival API was added.

## Ground-aware drop transaction

DropItemQuantity now:

1. Rejects a dead owner, reentrant drop, invalid index/quantity and protected Quest items.
2. Snapshots the complete existing item struct before any inventory mutation.
3. Tries positions 140 cm forward, right, left and behind the player.
4. Uses a 24 cm sphere trace to reject an obstructed route.
5. Traces down for the supporting surface, requires a sufficiently upward-facing normal (Z >=0.65), and limits the support height difference from the player's feet to 120 cm.
6. Spawns an existing typed pickup. Unknown keycard identifiers safely fail rather than producing an incorrect card.
7. Transfers all nine struct fields and the requested quantity. ConfigureWorldDrop restores visibility, collision, collection state and unlimited lifespan. Meshes use query collision, without pickup physics.
8. Checks the configured mesh's actual world bounds with a box trace and clearance margin. An obstructed spawn is destroyed and another candidate is tried.
9. Removes inventory quantity only after a clear pickup exists. If removal fails, the spawned pickup is destroyed and the inventory remains intact.

Visuals reuse the imported battery body Object_4 (about18 cm), the health potion (about20 cm), the imported key mesh, and the existing engine cube as an ammo-box placeholder (20x12x8 cm). No new art assets were created. Mesh pivot offsets are accounted for in ConfigureWorldDrop. Grounded actors remain visible and collectible until accepted by the existing pickup path.

## Keycards and mission recovery

The quantity dialog and Drop button now allow keycards. The backend spawns the matching BP_Keycard_Blue, BP_Keycard_Green or BP_Keycard_Red, preserving ItemData and KeycardType.

Ownership is removed only after a successful drop and only when no inventory copy of that identifier remains. Recollection uses the existing keycard event and restores the appropriate OwnedKeycards entry. Doors still check the matching colour. An already-unlocked door retains its existing door behaviour; the test explicitly relocked the door to verify missing-card rejection.

When the active escape objective requires a card and the last owned card is dropped, RefreshMission returns the HUD to its acquisition objective. Recollection restores the exit objective. The card remains recoverable in the world. Other protected Quest items remain non-droppable.

## Ammunition

BP_Ammo's existing ItemData.Quantity is 5 and CanStack=true. Two existing standard BP_Ammo actors in LVL_Facility with legacy quantity1 overrides were updated to5. Custom quantities other than the standard legacy value were preserved.

The existing partial-pickup backend adds only what inventory capacity permits. At8/10, a five-unit box adds2 and retains3 in the world. A dropped quantity4 stays4 when collected again; drop configuration does not force every spawned ammo actor back to5. HUD totals come from the existing inventory store. There is no second reserve-ammo store and no invented reload system.

Battery UseValue50 and medkit UseValue25 found in the current project were preserved.

## Modified and saved existing assets

All paths below are relative to the project's Content directory:

| Asset | Change |
| --- | --- |
| Blueprints/Characters/BP_Player.uasset | Authoritative death, animation/physics finish and gameplay guards |
| Blueprints/Components/BPC_Inventory.uasset | Owner guard, stable drop data, typed spawn, floor/collision validation, keycard ownership |
| Blueprints/Items/BP_ItemBase.uasset | Visible, correctly sized and collectible world-drop configuration |
| Blueprints/Items/BP_Battery.uasset | Preserve consumable data and configure existing world visual |
| Blueprints/Items/BP_Medkit.uasset | Reuse shared world visual configuration |
| Blueprints/Items/BP_Ammo.uasset | Five-unit default and existing ammo-box visual configuration |
| Blueprints/Items/BP_Keycard_Base.uasset | Reuse shared key visual configuration |
| Blueprints/BP_ShadowEscapeGameState.uasset | Recoverable card objective progression |
| UI/WBP_Inventory.uasset | Enable keycard drops, retain quantity dialog and item details |
| UI/WBP_GameplayHUD.uasset | Validate stamina/inventory references during world teardown |
| Maps/LVL_Facility.umap | Two standard ammo quantity overrides and refreshed pickup configuration |

Pre-edit backups are in `C:\Users\vk285\Documents\New folder\DeathDrops_Backup_20261029_011828`. Existing user changes were retained. Only the exact temporary validation helper functions were removed; unrelated disconnected Blueprint nodes were not cleaned up.

## Validation evidence

Final runtime suites: **82/82 checks passed**.

| Evidence file in this report's folder | Final checks |
| --- | ---: |
| death-drop-runtime-tests.json | 37/37 — ammo capacity/remainders, quantities, consumables, all three keycard door/drop/recollection cycles |
| drop-geometry-runtime-tests.json | 12/12 — wall/furniture fallback, fully blocked failure, elevated and lower floors, persistence and delayed recollection |
| death-pose-runtime-tests.json | 17/17 — exact-zero death, input/action locks, repeated damage, grounded stable pose, collision and stamina |
| death-guard-restart-runtime-tests.json | 16/16 — fresh restart, actual pickup visibility traces, mission recovery, keycard UI, guard overkill and dead-target rejection |

The final save report is `death-drops-final-save.json`. All ten changed Blueprints compiled to BS_UP_TO_DATE, all ten Blueprint saves and the map save returned true, and the three temporary test functions were confirmed absent. Play mode was stopped after validation.

This was Blueprint compilation and in-editor runtime validation. A packaged/cooked build and standalone executable were not produced. Early test attempts exposed and corrected the last-stack data reference and incomplete fall. The editor also logged a Chaos zero-mass ensure during early imported-mesh reconstruction and editor-only fixture-edit warnings; these are not evidence of a successful packaged build. Final runtime suites had no recorded script errors and final StopPIE completed successfully after HUD reference guards.

## Remaining manual checks

No additional Blueprint wiring is required for the implemented features. Recommended visual/playthrough checks:

- Walk away from dropped battery, ammo, medkit and each key colour, return later, aim at them and collect with the normal interaction control.
- Repeat drops on the actual dungeon stairs, narrow corridors, sloped terrain, furniture and different storeys. Confirm the selected fallback feels natural.
- Die during sprinting, crouching, jumping and near walls/stairs. Review camera framing and ragdoll contact on those surfaces; the automated final-pose test used a flat floor.
- Press movement, jump, sprint, crouch, interact, flashlight and inventory controls after death. Restart the level and confirm normal play resumes.
- Review the existing imported key and battery art and the cube ammo placeholder. Replace their art only if desired; quantities and ownership do not depend on display names.
- Perform a complete patrol/chase/search/escape playthrough and a packaged-build test. The lethal guard integration passed; a full long-duration AI playthrough was not rerun.
- If a player weapon is added later, connect its reload consumption to the existing inventory Ammo quantity. There is currently no firearm/reload path to validate.
