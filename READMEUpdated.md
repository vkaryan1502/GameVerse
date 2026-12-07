# Shadow Escape — Updated Project Documentation

**Author:** Vishal Kumar  
**Engine:** Unreal Engine 5.8  
**Project:** `ShadowEscape.uproject`  
**Last reviewed:** 28 October 2026  
**Current stage:** Playable stealth-survival prototype with an underground environment, guard AI, inventory, survival systems, and gameplay HUD.

This document consolidates the work completed so far, the current project architecture, verification results, and the work still remaining. It reflects the actual Unreal project assets and recorded development work. Features that are prototypes, integration hooks, or awaiting further gameplay testing are identified separately.

## 1. Game overview

Shadow Escape is a third-person stealth-survival horror project. The player explores an environment, avoids patrolling guards, collects access cards and survival supplies, manages health, stamina, and flashlight power, and works toward escaping the facility.

The gameplay direction emphasizes observing patrols, avoiding detection, responding to sound and visual threats, and preserving limited supplies. The latest guard direction is an alert, fast-chasing guard inspired by the pacing of Resident Evil 4 enemies. Existing compatible Unreal character animations are used; no Resident Evil animation assets were imported or reproduced.

## 2. Current implementation summary

| Area | Current state |
|---|---|
| Third-person movement, camera, jump, sprint, crouch | Implemented |
| Player interaction and prompts | Implemented using the existing interaction interface |
| Health, damage, healing, flashlight power | Implemented |
| Modular stamina and sprint exhaustion | Implemented and runtime-tested |
| Inventory grid, details, use, drop, keycard ownership | Implemented |
| Capacity limits and partial world pickups | Implemented and runtime-tested |
| Quantity-drop dialog and safe world placement | Implemented and runtime-tested |
| Keycard doors and access feedback | Implemented; earlier pickup/door tests passed |
| Guard patrol, visual detection, hearing, chase, investigation, search, melee | Implemented; core behavior tested |
| Guard locomotion/foot-animation correction | Implemented and tested |
| Player-like guard acceleration, braking, and facing | Implemented; live patrol movement verified |
| Latest RE4-style speed, inspection, and search tuning | Compiled and saved; full gameplay regression still pending |
| Underground rooms, corridors, stairs, landscape, enclosure, lighting | Built and revised through multiple saved layout passes |
| Gameplay HUD, objectives, elapsed timer | Implemented; runtime checks passed |
| Final escape trigger | Win API exists; intended level exit still needs wiring |
| Player firearm, reload, magazine system | Not implemented; HUD displays `UNARMED` |
| Complete hiding-spot gameplay, silent takedown, alarms | Not established as complete |
| Save/load, main menu/settings, full defeat/respawn presentation | Not implemented as complete systems |
| Packaged release and performance validation | Pending |

The runtime gameplay is **Blueprint-based**. The project currently has no gameplay `Source/` directory or declared C++ game module. Earlier README references to a C++ source hierarchy and separate health/combat/damage components described a proposed structure rather than the current implementation. Editor-side Python tools were used for authoring and verification; they are not required by the game's runtime Blueprints.

## 3. Maps and environment work

### `LVL_Facility`

Asset: `/Game/Maps/LVL_Facility`

This is the configured editor startup map and game default map. It is the primary gameplay test environment used for player movement, guards, patrol points, navigation, pickups, doors, inventory, damage, stamina, and HUD verification.

The active default GameMode is `/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode`.

### `Underground_city_lvl`

Asset: `/Game/Maps/Underground_city_lvl`

This is the separately developed underground level. Its connected room-and-corridor blockout was revised using the supplied dungeon floor-plan and isometric references, with playable character clearance as a design requirement.

Work completed on this level includes:

- Connected main chambers, central hall, side rooms, sleeping-quarter/cell spaces, lower chambers, and corridor links.
- Collision-enabled floor and wall geometry using the project's modeling-box meshes.
- A native Landscape ground surface. Earlier validation recorded six landscape components covering approximately 126 × 189 meters.
- Raised floor regions beginning at the relevant stair transitions, rather than raising the entire layout indiscriminately.
- Increased heights for upper building sections, accompanied by additional stair steps.
- Enlarged stair widths and treads for character traversal.
- Standardized short stair flights to match the larger-flight dimensions.
- Stair-edge/wall alignment repairs and sealing around stair walls.
- Alignment of the upper landing floor with the stair exit.
- A further alignment repair for the second reported staircase.
- Ceiling/floor slabs covering rooms and corridors to create enclosed interiors.
- Lighting throughout the room and corridor groups.
- Increased vertical walls from the original four-meter height to approximately five meters, with corresponding ceiling and light elevation adjustments.
- Repair of the exposed stepped roof/stair-cover seam, including gaps along the center and side edges.

Recorded geometry milestones, rather than a fresh actor recount of the map:

| Milestone | Recorded result |
|---|---|
| Elevated blockout | 482 box actors and 11 stair flights |
| Higher upper sections | Main upper floor at 720 cm and upper annex at 900 cm relative to the blockout datum |
| Standardized flight footprint | 720 cm run and 810 cm clear width |
| Targeted stair-alignment passes | 60 cm treads, 30 cm risers, 810 cm clear width |
| Interior covering and lighting | 127 ceiling sections, 111 lights, 42 lit space groups |
| Wall-height pass | 367 vertical wall sections processed; standard clear height 500 cm |
| Stepped roof repair | 29 roof sections repaired/reused, 40 cm roof thickness, center seam closed, minimum recorded headroom 500 cm |

Some support/transition walls are taller than the nominal five-meter room wall height to meet differing floor elevations. These dimensions document the latest recorded construction passes; they are not a claim that every surface has identical dimensions.

The underground level remains a blockout/prototype environment. Final material treatment, environmental storytelling, art dressing, and a complete gameplay/navigation pass across its stairs, doors, cover, and raised regions remain to be completed. The default startup map is still `LVL_Facility`; the underground map must be opened explicitly to review it.

Geometry assets:

- `/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box`
- `/Game/Maps/Underground_City_Geometry/SM_Modeling_Box`

The project also retains the Third Person template map and Starter Content demonstration maps.

## 4. Player character and input

Primary character: `/Game/Blueprints/Characters/BP_Player`

Implemented player systems:

- Third-person movement and camera control.
- Jumping, sprinting, and crouching.
- Movement speeds of 350 cm/s for normal walking and 600 cm/s for sprinting in the existing sprint functions.
- Animation assets for idle, walk/run, and crouch, including `ABP_Player` and the existing shared locomotion blend space.
- Camera-based interaction tracing with a configurable default interaction distance of 500 cm.
- Interaction through `BPI_Interactable`, with the existing `WBP_Interaction` prompt.
- Footstep noise reporting through `ReportFootstepNoise` for AI hearing.
- Health, flashlight, inventory, stamina, and mission-session integration.
- Existing `IsCrouched`, `IsSprinting`, and `IsHidden` state used by gameplay and detection logic.

The `IsHidden` flag is recognized by guard sight logic. That integration does not, by itself, establish a complete hiding-spot interaction system.

### Keyboard controls

The movement controls below were checked against the current input mapping assets. Inventory and flashlight keys are implemented in the existing player Blueprint.

| Action | Input |
|---|---|
| Move | W/A/S/D or arrow keys |
| Look | Mouse |
| Jump | Space |
| Sprint | Left Shift |
| Crouch | Left Control |
| Interact | E |
| Open/close inventory | I |
| Toggle flashlight | F |
| Inventory selection/use/drop/close | Mouse and the existing widget buttons |

Input assets include `IMC_Default`, `IMC_MouseLook`, and `IA_Move`, `IA_Look`, `IA_MouseLook`, `IA_Jump`, `IA_Sprint`, `IA_Crouch`, and `IA_Interact`. Existing mappings include gamepad movement and jump; a complete gamepad inventory/menu experience has not been verified.

## 5. Health and flashlight

Health remains authoritative on `BP_Player`; a second health component was not introduced.

| Setting | Current default |
|---|---:|
| Health / maximum health | 100 / 100 |
| Flashlight power / maximum power | 100 / 100 |
| Battery restoration | 25 power per item |
| Medkit restoration | 50 health per item |
| Flashlight drain | 1 power per second while enabled |

Important functions include `ApplyHealthDamage`, `Heal`, `RechargeFlashlight`, `ToggleFlashlight`, and `DrainFlashlight`.

- Actor damage events update the same health value used by medkits and the HUD.
- Healing and recharging clamp to their maximum values.
- Full health or full flashlight power prevents unnecessary item consumption.
- A missing flashlight component prevents battery use instead of consuming the battery.
- Healing does not revive a player whose health is already zero.
- `OnVitalsChanged` updates the existing inventory vitals and gameplay HUD.
- Zero health ends the gameplay session as defeat and freezes elapsed time.

A complete death cinematic, respawn flow, and game-over menu have not been added.

## 6. Stamina and sprint integration

Component: `/Game/Blueprints/Components/BPC_Stamina`

Stamina was added as a modular component because the project did not previously contain a stamina system.

| Setting | Default |
|---|---:|
| Maximum/current initial stamina | 100 |
| Sprint drain | 20 per second |
| Regeneration | 15 per second |
| Recovery delay | 1.5 seconds |
| Exhaustion recovery threshold for sprint eligibility | 20% of maximum |
| Player survival update interval | 0.1 seconds |

Stamina decreases when the living player is sprinting and actually moving. Opening inventory prevents ongoing sprint consumption. Stopping sprint consumption permits delayed regeneration; recovery is disabled when the player is dead. Exhaustion stops sprinting and prevents immediate re-entry until enough stamina has recovered.

`OnStaminaChanged` updates the HUD without rebuilding it every frame. Existing movement and crouch functions were retained.

## 7. Inventory data and item types

Core assets:

- `/Game/Blueprints/Components/BPC_Inventory`
- `/Game/Blueprints/Structs/ST_InventoryItem`
- `/Game/Blueprints/Enums/E_ItemType`
- `/Game/Blueprints/Enums/EKeycardType`

`ST_InventoryItem` retains its existing nine fields:

| Field | Purpose |
|---|---|
| ItemID | Item identity |
| DisplayName | UI name |
| ItemType | Category |
| Quantity | Number carried or stored in a pickup |
| CanStack | Whether compatible entries can merge |
| Icon | Soft texture reference |
| Consumable | Whether successful use consumes an item |
| UseValue | Effect strength |
| Description | Item details |

Existing categories include Keycard, Battery, Medkit, Fuse, Quest, Note, Ammo, and Misc. Category availability does not imply a finished gameplay mechanic for every category.

Compatible stacks merge using item ID, item type, stackability, consumable state, and effect value. Different item identities or effects can occupy different entries.

### Inventory capacities

The implemented limit is **total carried quantity per type**, across all entries. It is not an independent allowance for every stack.

| Type | Maximum carried quantity |
|---|---:|
| Battery | 2 |
| Ammunition | 10 |
| Medkit | 3 |
| Keycards and other mission items | Existing collection and authorization rules |

Limits are centralized in editable `BatteryCapacity`, `AmmunitionCapacity`, and `MedkitCapacity` values on the inventory component. The player’s existing inventory component template is configured to 2/10/3. Alternate item IDs cannot bypass the shared type limit.

### Inventory functions

The existing inventory was extended rather than replaced. Its APIs include:

- `AddItem`: all-or-nothing compatibility addition.
- `AddItemQuantity`: returns the exact quantity accepted for partial-aware pickups.
- `CanAddItem`, `GetMaximumQuantity`, `GetRemainingCapacity`, `GetTypeQuantity`.
- `GetInventory`, `HasItem`, `GetItemQuantity`.
- `GetBatteryQuantity`, `GetAmmunitionQuantity`, `GetMedkitQuantity` for type totals.
- `UseItem`, `CanUseItem`, and `RemoveItem`.
- `DropItem` and `DropItemQuantity`.
- `AddKeycard` and `HasKeycard`.
- `PublishFeedback`, `OnInventoryChanged`, and `OnInventoryFeedback`.

## 8. Pickup actors and partial collection

Existing pickup assets:

- `BP_ItemBase`
- `BP_Battery`
- `BP_Ammo`
- `BP_Medkit`
- `BP_Keycard_Base`, `BP_Keycard`, `BP_Keycard_Blue`, `BP_Keycard_Green`, `BP_Keycard_Red`

Pickups use the player's established interaction flow. The shared pickup code checks capacity, adds only the permitted amount, updates its remaining world quantity, and destroys the actor only when depleted.

Examples:

- Two carried batteries cause a third battery pickup to remain in the world.
- Eight carried ammunition plus a world stack of five becomes ten carried and three left in that pickup.
- Two carried medkits plus a stack of two becomes three carried and one left in the world.
- Using an item frees capacity so a previously rejected pickup can be collected later.

Reentry and collected-state guards prevent duplicate collection. Invalid or full pickups remain available. Collected/full/partial feedback reaches the gameplay HUD through an event, rather than relying on development-only print messages.

The medkit definition is configured as a consumable Medkit with a use value of 50. Its definition was restored and saved when parent Blueprint recompilation exposed an empty definition during testing.

## 9. Inventory interface and quantity dropping

Existing widgets reused:

- `/Game/UI/WBP_Inventory`
- `/Game/UI/WBP_InventorySlot`

The interface contains a dynamic item grid, selected-item name/description/quantity/icon, Use, Drop, Close, health/power information, and status feedback. Reopening inventory reuses its existing widget instance. Event subscriptions are guarded and cleaned up on destruction.

Selecting Drop now opens a quantity dialog inside the same inventory widget:

- Item name, owned quantity, and selected quantity.
- Existing texture icon when supplied; letter fallback when artwork is absent.
- Minus and plus controls.
- 1, 2, 5, and All shortcuts.
- Confirm Drop and Cancel.
- Unavailable shortcuts disabled and quantities clamped to valid bounds.

Drop validation is performed against inventory data, not UI text. The dialog snapshots index, item ID, and owned quantity; inventory changes close it. Confirmation closes the dialog before issuing the request, preventing repeated confirmation from duplicating a drop.

World dropping:

1. Validate the entry and requested positive quantity.
2. Reject keycards and quest items.
3. Check space in front of and on either side of the player with sphere traces that ignore the owner.
4. Spawn the existing generic `BP_ItemBase` world pickup with collision rejection.
5. Configure the exact item data and quantity.
6. Remove that quantity only after successful spawning.
7. Refresh inventory and HUD through the authoritative inventory event.

Failed placement preserves the inventory. If removal unexpectedly fails after spawning, the new actor is cleaned up. Dropped items can be collected again when capacity permits.

## 10. Keycards and doors

Main door asset: `/Game/Blueprints/Doors/BP_Door`

The project contains exit-door assets at both `/Game/Blueprints/Doors/BP_ExitDoor` and `/Game/Blueprints/BP_ExitDoor`. They retain inherited door behavior; their presence does not establish an escape trigger.

Implemented door/access behavior includes:

- Blue, green, and red keycard authorization using `OwnedKeycards`.
- Per-door key requirements.
- Locked/unlocked state and indicator feedback.
- Door-pivot rotation with opening/closing timeline logic.
- Existing interaction prompts and denied-access feedback.
- Preservation of keycards after collection; manual item use does not consume them.
- A validity guard around door-prompt updates to avoid accessing a missing current player outside overlap.

Keycard ownership also publishes mission progress. Existing doors are not automatically redefined as win triggers.

## 11. Guard AI architecture

Primary assets:

| Asset | Responsibility |
|---|---|
| `Blueprints/AI/BP_Guard` | Authoritative guard perception, memory, state, movement/combat decisions, inspection, search points |
| `Blueprints/AI/Controller/BP_GuardAIController` | Starts the existing tree; hearing integration and focus/navigation control |
| `Blueprints/AI/BehaviourTree/BT_Guard_Stealth` | Active behavior selection |
| `Blueprints/AI/Blackboard/BB_Guard` | Active patrol, target, detection, hearing, memory, and search data |
| `Blueprints/AI/Services/BTS_UpdateDetection` | Existing 0.1-second guard update trigger |
| `Animations/ABP_Guard` | Guard locomotion and attack-notify integration |

The project also retains `BT_Guard`, `BB_Guard_Stealth`, older services, `ABP_Guard1`, and animation/combat prototypes. These are not all simultaneously active. The active stealth tree uses `BB_Guard` because it contains the required patrol/noise/search keys.

The AI task collection includes attack, next patrol point, start/search area, generate/advance search points, clear noise/memory, check search completion, and end investigation. Decorators include detected-player, suspicion, noise, and remaining-search-point checks. Existing folder spellings such as `BehaviourTree` and `CustomeDecorator` are preserved.

### Perception and state flow

The guard derives states including Patrol, Suspicious, Investigate, Search, Chase, Attack, ReturnToPatrol, and the latest inspection presentation.

- Visual detection accumulates gradually rather than being instantly overridden by the controller.
- Sight considers distance, horizontal field of view, line of sight, crouching, movement, peripheral visibility, and `IsHidden`.
- Detection acquisition/release thresholds provide hysteresis.
- Losing sight clears immediate visual contact while retaining a last-known location for investigation.
- Hearing uses the stimulus's reported location instead of following the source actor's later position.
- Invalid, insignificant, and guard-generated noise is filtered; hearing refresh is throttled.
- Visual recognition takes priority over lower-priority distractions.
- Searches use reachable candidates, bounded movement attempts, a single index owner, and an overall deadline.
- Search/attack/chase branches can interrupt appropriately when conditions change.
- Patrol routes remain per guard; shared instance synchronization was removed from `CurrentPatrolPoint`.

The unused native sight configuration is disabled to avoid competing visual scans. Hearing remains based on AIPerception. The existing Blackboard is used by the tree; `AIState` exposes the guard's derived state.

### Melee attack integration

- Start validates a living target, range, facing, line of sight, concealment, cooldown, and attack lock.
- The guard snapshots its attack target and plays the existing compatible unarmed montage.
- The animation notification requests a hit; the guard revalidates target identity and hit conditions.
- The hit request is consumed before damage, preventing repeated notifies/updates from applying multiple hits in one attack.
- Aborting prevents a delayed hit from occurring afterward.
- Existing player damage/health logic receives the damage.
- Guard-attached sword overlaps are gated to avoid duplicate damage.
- EndPlay cleans up a valid assigned weapon reference.

`BP_Sword` and a sword-spawn/equip prototype exist, but the spawn chain remains disconnected. The tested guard attacks unarmed; the project is not being documented as having a completed player weapon system.

### Foot-animation and movement corrections

The guard previously moved while its feet remained still because the animation's movement condition required acceleration that navigation did not always supply. `ABP_Guard.ShouldMove` now follows ground speed above 3 cm/s. Existing locomotion, foot IK, attack slot, and notify wiring were retained.

Further movement work enabled acceleration-based path following, maximum acceleration/walking deceleration of 1500, yaw turn rate of 540 degrees/second, fixed path braking distance of 200 cm, and a reduced chase acceptance radius of 50 cm. Travel faces movement direction; close melee/attack behavior can focus on the player. Both class settings and the existing placed facility guard were updated where necessary.

### Latest RE4-style guard profile

The latest compiled/saved profile was confirmed against current class defaults:

| Setting | Value |
|---|---:|
| Patrol / investigate / chase / search speed | 220 / 260 / 520 / 210 cm/s |
| Suspicious / detected / release threshold | 25 / 85 / 50 |
| Close / medium / far detection gain | 180 / 100 / 55 per second |
| Search radius | 850 cm |
| Search point target | 4 |
| Search/memory budget | 26 seconds |
| Minimum candidate spacing | 180 cm |
| Inspection duration | 2 seconds |
| Inspection sweep angle | 55 degrees |
| Noise memory | 10 seconds |

The latest inspection helpers pause at reached clues/search points and sweep body/focus direction. Candidate generation uses bounded attempts and a cached impure query wrapper so random navigation outputs remain consistent. Search-task travel/inspection behavior uses bounded timeouts and horizontal arrival distance.

A guard-specific `BS_Guard_AlertLocomotion` was added because the original locomotion blend space is shared with other animation Blueprints. Its walk/run sample speeds and rates were adjusted for 220/520 cm/s movement, and only `ABP_Guard` was linked to it. Player locomotion was preserved.

**Verification boundary:** the foundational AI, foot-animation fix, and earlier movement observations have live test evidence. The newest RE4-style inspection/search/gait profile is compiled and saved, but has not received a complete end-to-end gameplay regression. Earlier passing AI tests must not be treated as validation of every later tuning change.

## 12. Gameplay HUD

Widget: `/Game/UI/WBP_GameplayHUD`

The HUD is separate from inventory and uses corner-anchored panels:

- Top left: mission title, current objective, keycard progress.
- Top right: elapsed gameplay time in a readable minute/second format.
- Bottom left: health and stamina bars/numbers, plus carried type totals/capacities.
- Bottom right: weapon presentation, currently `UNARMED`.
- Near center: pickup feedback, damage indication, and low-health warning.

The default low-health threshold is 30%. Damage feedback is brief, while low-health feedback remains appropriate to the actual health value. Texture-free inventory items use a letter fallback.

The HUD is built once and updates through six event subscriptions: vitals, stamina, inventory, inventory feedback, mission, and time. Destruction removes subscriptions and clears its notification/retry timers. `BP_ThirdPersonGameMode` owns creation and `RecreateGameplayHUD`; recreation preserves the authoritative session timer and avoids duplicate bindings.

`SetWeaponPresentation(Equipped, Name, Magazine, Reserve)` provides a future integration entry point. There is no fabricated magazine/reserve value and no parallel weapon inventory. Actual firing, reloading, and equipping must eventually supply real weapon state.

## 13. Mission objectives and session timer

Authority: `/Game/Blueprints/BP_ShadowEscapeGameState`

Current mission defaults:

- Title: `ESCAPE THE FACILITY`.
- Objective 1: `Find an access keycard.`
- Objective 2: `Locate and reach the exit.`
- Required keycards for the default collection objective: 1.

The title, objective array, and required count are configuration, not hardcoded HUD text. Existing keycard ownership publishes progress. The system supports objective advancement, mission completion, and win/defeat session state.

Session APIs include `StartSession`, `UpdateSessionTime`, `RestartSession`, `RefreshMission`, `AdvanceObjective`, and `EndSession`. `BP_Player.CompleteGameplay` is the existing player-facing win entry point added for level integration.

- Gameplay initialization starts the session.
- A single authoritative one-second timer derives elapsed time from game time.
- Pausing freezes time; resuming advances it again.
- HUD recreation does not reset time or create another session timer.
- Win or defeat freezes elapsed time.
- Fresh gameplay/map instances reset their state.
- Completing the final objective can end the session as a win.

The project currently starts directly in the facility. If a main menu/loading flow is added, session start should move to that flow's gameplay-ready transition. Save/load persistence for elapsed time is not implemented.

### Final exit integration still required

No explicit escape-volume/win signal was found in the existing exit-door behavior. Opening any door was not substituted for escaping.

At the intended exit trigger, use its overlap event, cast `Other Actor` to `BP_Player`, and call `CompleteGameplay`. Alternatively, the final mission controller can advance the final objective. Verify `ESCAPED` and a frozen timer only after the actual escape condition is met.

## 14. Actual project structure

```text
Shadow_Escape/
├── ShadowEscape.uproject
├── README.md
├── READMEUpdated.md
├── Config/
│   ├── DefaultEngine.ini
│   ├── DefaultGame.ini
│   ├── DefaultInput.ini
│   └── editor configuration
└── Content/
    ├── Blueprints/
    │   ├── AI/
    │   │   ├── BP_Guard
    │   │   ├── Controller/
    │   │   ├── BehaviourTree/
    │   │   ├── Blackboard/
    │   │   ├── Services/
    │   │   ├── Tasks/
    │   │   └── CustomeDecorator/
    │   ├── Characters/BP_Player
    │   ├── Components/BPC_Inventory, BPC_Stamina
    │   ├── Doors/
    │   ├── Items/
    │   ├── Interfaces/BPI_Interactable
    │   ├── Enums/
    │   ├── Structs/ST_InventoryItem
    │   ├── BP_ShadowEscapeGameState
    │   ├── BP_ExitDoor
    │   └── BP_Sword
    ├── Animations/
    ├── Characters/
    ├── Input/Actions/ and mapping contexts
    ├── Maps/
    │   ├── LVL_Facility
    │   ├── Underground_city_lvl
    │   └── Underground_City_Geometry/
    ├── UI/
    │   ├── WBP_Interaction
    │   ├── WBP_Inventory
    │   ├── WBP_InventorySlot
    │   └── WBP_GameplayHUD
    ├── Materials/
    ├── SketchFab/
    ├── LevelPrototyping/
    ├── ThirdPerson/
    ├── StarterContent/
    └── Unreal external-actor/object storage
```

The content audit found 55 `.uasset` files under `Blueprints`, four UI assets, and substantial animation, character, Starter Content, and imported art collections. For example, `Animations` contains 2,355 assets and `SketchFab` contains 56. These counts include imported/support assets and do not represent thousands of independently authored gameplay features. Imported sword, pickup/prop art, materials, template content, and alternate animation assets remain available for development.

## 15. Engine and tooling configuration

- Unreal Engine association: 5.8.
- Enhanced Input provides the player input classes and mapping contexts.
- Desktop rendering is configured for DirectX 12 / Shader Model 6.
- Lumen GI/reflection settings, Virtual Shadow Maps, mesh distance fields, ray-tracing-related settings, and Substrate are enabled in project configuration. Configuration alone is not evidence of a completed performance benchmark or a shipped rendering target.
- Enabled project plugins include Modeling Tools Editor Mode, Gameplay StateTree, Model Context Protocol, Terminal, and EditorToolset. The active guard implementation uses Behavior Trees; an enabled StateTree plugin does not mean the guard has been converted to StateTree.
- Blueprint graphs, targeted editor scripting, backups, saved inspection data, screenshots, and PIE tests have been used throughout development.
- Intermediate, Saved, and DerivedDataCache directories are generated/editor data rather than gameplay source.

## 16. How to open and review

1. Open `ShadowEscape.uproject` in Unreal Engine 5.8.
2. Allow required assets/shaders to load.
3. Open `Content/Maps/LVL_Facility` and start Play In Editor for the current gameplay test environment.
4. Use E for pickups/doors, I for inventory, F for flashlight, and the configured movement controls.
5. Open `Content/Maps/Underground_city_lvl` separately to inspect the underground environment.
6. For guards placed in another level, retain `BP_GuardAIController`, `BT_Guard_Stealth`, `BB_Guard`, and `ABP_Guard`; assign per-instance patrol points and ensure navigation coverage over rooms, stairs, and landings.

### Main tuning locations

| Configuration | Editor location |
|---|---|
| Actual player capacities | `BP_Player` → existing `BPC_Inventory` component |
| Stamina maximum/rates/delay | `BP_Player` → `StaminaComponent`; component defaults for future instances |
| Player health/power/interaction distance | `BP_Player` defaults |
| Item identity, quantity, icon, effect | Existing pickup class/instance `ItemData` |
| Door key requirement | Existing `BP_Door` class/instance settings |
| Guard perception/combat/search/speeds | `BP_Guard` defaults or the intended placed instance |
| Mission title/objectives/card count | `BP_ShadowEscapeGameState` defaults |
| Low-health threshold | `WBP_GameplayHUD` defaults |
| HUD recreation | `BP_ThirdPersonGameMode.RecreateGameplayHUD` |

Existing placed component/actor overrides can differ from class defaults. This was specifically corrected for the facility guard movement and the player's inventory capacities during development.

## 17. Verification history

These results describe the checks actually performed at their respective development checkpoints. They are not a claim that every historical test was rerun after every later edit.

| Checkpoint | Recorded verification |
|---|---|
| Initial inventory/use/door work | 23/23 runtime assertions; additional real E/I/F and inventory-button checks |
| Foundational guard AI upgrade | 31/31 deterministic PIE checks and 7/7 live behavior-tree checks |
| Guard combat | Live montage single-hit timing, recovery/cooldown, weapon cleanup, and saved-Blueprint combat smoke |
| Guard foot-animation correction | Four live locomotion checks, including changing foot poses during movement and idle after stopping |
| Player-like guard movement | Saved class/placed settings plus live patrol acceleration/speed/facing samples |
| Latest RE4-style guard work | Compiled/saved checkpoint; full gameplay regression pending |
| Inventory/HUD extension | 47 passing inventory/gameplay checks and 16 passing HUD-lifecycle checks: 63 total |
| Final inventory/HUD cleanup | Twelve affected/dependent Blueprints compiled/saved, final mission polish compiled/saved, clean startup smoke, temporary test helpers removed |
| Underground construction | Saved geometry/alignment/clearance/collision validation passes and visual inspection records |

The 63-check inventory/HUD verification covered capacity rejection, retained partial pickups, alternate IDs, real item use, exact one/two/all drops, re-collection, blocked placement preserving inventory, invalid requests, repeated confirm/stale-selection protection, health/damage feedback, stamina exhaustion/recovery, moving-player sprint drain, timer pause/resume and end freeze, keycard objectives, inventory input restoration, and replacement HUD subscriptions.

The final startup smoke confirmed health 100/100, stamina 100/100, an empty inventory with 2/10/3 capacities, and no temporary test functions. The active initialization chain was checked to ensure editor-only Python diagnostic calls were removed.

Development evidence is maintained in the external working directory, including `ShadowEscape_Inventory_Report.md`, `ShadowEscape_Guard_AI_Report.md`, `Guard_Locomotion_Fix.md`, `Guard_Playerlike_Movement_Update.md`, `ShadowEscape_Inventory_HUD_Extension_Report.md`, runtime-test JSON files, the RE4 checkpoint, and underground construction results/screenshots. Those editor tools and reports are not runtime game dependencies.

## 18. Remaining work and limitations

### Immediate integration and validation

- Connect the intended final exit trigger to `CompleteGameplay`.
- Play through the underground environment with the current player, guard navigation, doors, pickups, and raised landings.
- Run a complete live regression of the newest RE4-style guard gait, inspections, searches, chase transitions, and melee interruption.
- Verify actual level-restart/Open Level flow, final objective-controller integration, and timer behavior in that flow.
- Verify all player animation footstep timings for walking, sprinting, and crouching.
- Check final resolutions, input-device navigation, and packaged behavior.
- Test multiple guards, simultaneous searches/attacks, unreachable paths, and performance in the final environment.

### Gameplay and presentation still to develop

- A real player weapon/equip/fire/reload/magazine system if required by the final design.
- Complete hiding-spot gameplay, silent takedowns, alarms, and additional guard types if retained in the design.
- Final environment art/materials, props, item icons, animation/inspection polish, sound, and horror presentation.
- Full death/defeat screen, respawn/restart UX, main menu, settings, and save/load.
- Packaging/cooking, release testing, optimization, and distribution preparation.

The project contains useful prototypes and unused alternatives alongside active systems. Asset presence is not treated as proof that a feature is finished. There is no claimed packaged release or completed many-guard performance profile yet.

## 19. Development progression so far

1. Established the third-person player, input, camera, basic locomotion, sprint, and crouch.
2. Built the guard controller, Blackboard/Behavior Tree workflow, patrol/chase/investigation, attack montage, and hearing/noise foundations.
3. Added item collection, inventory, keycards, and door access behavior.
4. Built and repeatedly refined the underground layout, landscape, elevation transitions, stairs, wall heights, enclosure, lighting, and alignment/roof repairs.
5. Completed existing inventory use/drop/UI paths and connected batteries, medkits, health, flashlight power, and input restoration.
6. Consolidated guard detection/memory/combat/search authority and corrected competing updates, duplicate hit paths, search indexing, and cleanup behavior.
7. Fixed frozen guard feet during navigation, then improved acceleration/braking/facing to resemble player movement.
8. Added the latest alert RE4-style guard profile, dedicated guard gait blend space, inspection sweeps, and revised search behavior as a saved checkpoint.
9. Extended inventory with shared type capacities, partial pickups, quantity dropping, and collision/duplicate/stale-selection protection.
10. Added the missing stamina component, authoritative mission/session state, and event-driven gameplay HUD; verified the major inventory/HUD behavior and cleaned up temporary test hooks.

This README is the consolidated current progress record. The original `README.md` is retained for historical reference.

## 20. Author and project purpose

**Vishal Kumar**  
B.Tech Computer Science & Engineering  
Gameplay programming and Unreal Engine development portfolio project.

The existing project describes its purpose as educational and portfolio development. Imported/template assets retain their own source terms; this document does not introduce a new software or asset license.
