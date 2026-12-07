# Shadow Escape inventory and HUD extension

Implemented in `C:\Users\vk285\Documents\Shadow_Escape\ShadowEscape.uproject` on 28 October 2026. Runtime implementation is Blueprint-only. Python files in the working directory were editor authoring and test tools; the game does not depend on them.

## Existing architecture inspected

The real inventory is `BPC_Inventory`, using the existing nine-member `ST_InventoryItem` and `E_ItemType`. UI is `WBP_Inventory` and `WBP_InventorySlot`, rather than the example V2 names in the request. `BP_ItemBase` supplies the shared pickup behavior; battery, ammunition, medkit, and keycard actors derive from it. Player interaction, item use, dropping, health, flashlight power, sprinting, and inventory input already existed.

Compatible stacks merge by item ID, type, stackability, consumable flag, and use value. Different IDs/effects can occupy different entries. Keycard authorization remains in `OwnedKeycards` and the existing door system.

No gameplay HUD, stamina component, mission system, player firearm/magazine system, or save/load flow was found. `BP_Sword` belongs to the guard prototype, not the player. The active map is `LVL_Facility`, using `BP_ThirdPersonGameMode`. Its GameState previously used the engine's `GameStateBase`.

## Assets changed

Existing assets extended:

| Asset | Change |
|---|---|
| `/Game/Blueprints/Components/BPC_Inventory` | Configurable type capacities, partial addition, validated quantity dropping, feedback event, type-total accessors |
| `/Game/Blueprints/Items/BP_ItemBase` | Reentry-safe partial pickups; depleted actors alone are destroyed; HUD feedback |
| `/Game/Blueprints/Characters/BP_Player` | Stamina component and survival update, sprint eligibility, session start/death/win entry points |
| `/Game/UI/WBP_Inventory` | Embedded quantity dialog, bounded shortcuts, stale-selection cancellation, icon fallback, Drop caption |
| `/Game/Blueprints/Items/BP_Medkit` | Restored and saved its medkit item definition after parent recompilation exposed an empty definition |
| `/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode` | Uses the new GameState; creates and can recreate the gameplay HUD |
| `/Game/Blueprints/Items/BP_Keycard_Base` | Recompiled against its updated parent; its existing ownership/door authorization flow is preserved |

Only these missing runtime assets were created:

- `/Game/Blueprints/Components/BPC_Stamina`
- `/Game/Blueprints/BP_ShadowEscapeGameState`
- `/Game/UI/WBP_GameplayHUD`

The item struct, enums, inventory slot widget, and existing interaction/input system were reused. Earlier guard and map edits already in the project were retained; this request did not add further guard behavior or level geometry.

## Capacity and pickup rules

This is a **total carried quantity per item type** rule, not a per-stack allowance. All batteries combined are limited to 2, all ammunition to 10, and all medkits to 3. Alternate item IDs and different-effect stacks cannot bypass the shared type limit. Compatible entries still merge using the existing rules. Other types retain their existing collection rules and ownership behavior.

Configuration is centralized on the existing inventory component through `BatteryCapacity`, `AmmunitionCapacity`, and `MedkitCapacity`. The existing struct was deliberately kept intact to preserve its serialized members and existing references. In `BP_Player`, select its existing `BPC_Inventory` component to configure the actual player limits; these component template values are 2/10/3. The inventory class defaults also contain 2/10/3.

New functions include `GetMaximumQuantity`, `GetTypeQuantity`, `GetRemainingCapacity`, `CanAddItem`, `AddItemQuantity`, `DropItemQuantity`, `PublishFeedback`, and three type-total quantity accessors. Existing `GetItemQuantity`, `UseItem`, and `RemoveItem` remain authoritative.

`AddItemQuantity` returns the number accepted. World pickups subtract exactly that number from their own `ItemData.Quantity`, retaining the rest. A full inventory accepts zero and leaves the pickup intact. A pickup actor is destroyed only when depleted. A reentry flag guards pickup processing. Existing `AddItem` remains an all-or-nothing compatibility API for older callers; partial-aware pickups use `AddItemQuantity`.

For example, 8 ammunition plus a world stack of 5 becomes 10 carried and 3 left in that actor. Two medkits plus a stack of two becomes three carried and one left in the world. Full/partial/collected messages use `OnInventoryFeedback` and a timed HUD notification, without relying on development-only screen prints.

## Quantity dropping

The existing Drop button opens a dialog inside `WBP_Inventory`. It displays the item name, owned quantity, texture icon or letter fallback, minus/plus controls, 1/2/5/all shortcuts, confirm, and cancel. Unavailable 2/5 shortcuts are disabled; handler-level clamping also prevents invalid quantities.

The dialog snapshots the entry index, item ID, and owned quantity. An inventory mutation closes it. Confirmation closes it before calling the inventory, then checks the snapshot against current authoritative data. Repeated confirmation cannot issue the same request twice.

`DropItemQuantity` validates the entry and positive quantity, protects keycards and quest items, and checks candidate space in front of and on both sides of the player using a sphere trace that ignores the owner. It spawns the existing generic `BP_ItemBase` pickup with collision rejection, configures the exact selected item data and quantity, then removes only that quantity. Failed placement preserves inventory. If removal unexpectedly fails after spawning, the newly spawned actor is destroyed. Dropped items use the existing generic world-drop presentation and preserve their real item data; no duplicate ammunition inventory was introduced.

`DropItem` remains a compatible full-stack wrapper. Successful changes continue to dispatch `OnInventoryChanged`, refreshing the existing inventory and HUD. Invalid or shifted selections cannot silently act on a neighboring entry.

## HUD and gameplay authorities

`WBP_GameplayHUD` is a separate, non-interactive viewport layer beneath the inventory. It uses corner-anchored mission, elapsed-time, vitals, and weapon panels, with central notifications. Opening inventory preserves the HUD and existing cursor/input-mode behavior.

- Health reads `BP_Player.Health` and `MaxHealth` through the existing `OnVitalsChanged` event. Damage feedback lasts briefly; the low-health threshold is configurable, initially 30%. There is no second gameplay health value.
- `BPC_Stamina` owns stamina. Defaults: maximum 100, drain 20/second, regeneration 15/second, recovery delay 1.5 seconds. The existing player sprint path now checks eligibility. A 0.1-second gameplay update consumes stamina only while sprinting and actually moving, stops sprinting at exhaustion, and permits recovery while alive. Exhaustion must recover to 20% before sprinting becomes eligible again. Pausing stops the gameplay timers.
- Inventory totals refresh from `OnInventoryChanged`; HUD counts follow total type quantities, including alternate IDs.
- `BP_ShadowEscapeGameState` owns mission title, objective text array/index, keycard progress, completion, session state, and elapsed gameplay time. Keycard ownership publishes progress from the inventory. The HUD does not decide mission progress. The default example is “Find an access keycard” followed by “Locate and reach the exit,” requiring one keycard; configure this to match your actual mission.
- The session starts from player gameplay initialization, rather than widget creation. It uses game-time seconds and one one-second timer. Pause/resume, end-of-session freeze, and fresh play-session reset were verified. Recreating the HUD preserves the authoritative timer. `RestartSession` resets the session timer/objective state; a full level restart should use the game's intended level-restart flow.
- Zero player health ends the session as defeat and freezes time. `BP_Player.CompleteGameplay` ends it as a win. Advancing beyond the final configured objective also completes the session. No death animation or game-over menu was invented.
- No player weapon/magazine system exists, so the real display is `UNARMED`. `SetWeaponPresentation(Equipped, Name, Magazine, Reserve)` is an integration entry point for a future real weapon system; it does not invent ammunition or implement a parallel weapon inventory.

The HUD binds once to vitals, stamina, inventory changes, inventory feedback, mission changes, and time changes. Destruction unbinds all six subscriptions and clears widget-owned notification/retry timers. The existing GameMode owns HUD creation and `RecreateGameplayHUD`; the player and mission state do not depend on the HUD class. Widget contents are built once, not rebuilt every frame.

## Remaining setup and manual checks

**The intended final exit trigger must be connected.** Existing exit-door assets inherit ordinary door behavior; no explicit escape-volume/win signal was found. Opening a door was not redefined as escaping.

At your actual escape trigger in the level Blueprint or intended exit Blueprint:

1. Use that trigger's `OnComponentBeginOverlap`.
2. Cast `Other Actor` to the existing `BP_Player`.
3. From the cast player, call `CompleteGameplay`.
4. Compile/save that Blueprint or level. Confirm the mission shows `ESCAPED` and elapsed time freezes after the player crosses the intended exit boundary.

Alternatively, an existing mission controller can call the GameState's `AdvanceObjective`; advancing the final objective ends the session. `EndSession(Won)` is idempotent.

Configuration locations:

| Setting | Actual editor location |
|---|---|
| Player capacities | `BP_Player` → existing `BPC_Inventory` component → Battery/Ammunition/Medkit Capacity |
| Stamina values/rates/delay | `BP_Player` → `StaminaComponent`, or `BPC_Stamina` class defaults for future instances |
| Mission title/objectives/required cards | `BP_ShadowEscapeGameState` class defaults |
| Low-health threshold | `WBP_GameplayHUD` class defaults → `LowHealthThreshold` |
| Pickup distance | Existing `BP_Player.InteractionDistance` |
| Future weapon UI | Call `WBP_GameplayHUD.SetWeaponPresentation` from the real equip/fire/reload/ammunition events |

The project currently starts directly in `LVL_Facility`. If a menu/loading flow is added later, move `StartSession` to its actual gameplay-ready transition. No save/load system was found, so elapsed-time persistence is not implemented. Real weapon firing/reloading/equipping tests are unavailable until that gameplay system exists.

Manually verify the actual `Open Level`/restart flow, target resolutions/gamepad navigation, intended exit trigger, and packaged build. The final objective-completion and restart-notification polish compiled; the original keycard progression and explicit win/defeat endpoints were runtime-tested, while advancing the final objective through a level mission controller remains a manual integration check.

## Validation

Two recorded runtime suites passed **63 checks**: 47 inventory/gameplay checks and 16 HUD lifecycle checks. Evidence is in `hud-runtime-tests.json` and `hud-lifecycle-tests.json` in this working directory. Tests used real Blueprint functions, pickup actors, collision, existing inventory UI handlers, damage events, actual moving-player sprint frames, and timed play frames.

| Requested acceptance scenarios | Evidence/result |
|---|---|
| 1–4: battery pickups, limit, use | Passed; third pickup remains available, and can be collected after use |
| 5–8: ammunition/medkit limits, full rejection, retained remainder | Passed; includes alternate-ID capacity enforcement |
| 9–15: drop one/two/all, invalid quantities, exact world and inventory quantities, re-collection | Passed |
| 16: failed drop preserves inventory | Passed with all three candidate positions blocked by collision |
| 17: repeated button input | Passed; repeated confirm drops once; stale dialog canceled after mutation |
| 18: damage/health display | Passed; actual player health, bar, damage feedback, low-health warning |
| 19–20: sprint/recovery | Passed; component rules, exhaustion, live sprint speed/drain, delayed regeneration |
| 21–22: actual firing/reload/equip | Not applicable: no player weapon system exists; unarmed state verified |
| 23: objective updates | Passed for real keycard ownership progression and explicit session end; final level-trigger integration still manual |
| 24–25: timer start/pause/resume | Passed across real play frames |
| 26: restart | `RestartSession` reset passed; multiple fresh PIE sessions showed reset timer; actual level restart remains manual |
| 27: inventory open/close | Passed; HUD remains and movement/look input is restored |
| 28: HUD recreation | Passed; all six old subscriptions removed and each replacement subscription appears once |

The final quantity dialog was visually inspected in play mode after its icon fallback and disabled-shortcut polish. A final startup smoke test after cleanup confirmed health 100/100, stamina 100/100, an empty inventory, capacities 2/10/3, and no temporary test functions remaining. The active initialization execution chain was audited to ensure no editor Python command remained.

Twelve affected/dependent Blueprints compiled successfully and saved, followed by a successful compile/save of the final mission-lifecycle polish. No C++ build was needed or claimed. No Blueprint runtime errors appeared in the bounded final-startup log check. One authoring-preview PIE start exceeded the tool's wait timeout while compiling UI; the actual session then started and was confirmed running, and the final clean startup completed normally.

During implementation, tests caught and corrected the pre-existing player component's zero capacity overrides and the empty medkit definition. Test-harness API errors were corrected before the recorded passing runs. Five temporary/unused functions and the exact temporary editor-command nodes were removed before final save.

A backup of the key original inventory/player/UI/GameMode assets is in `InventoryHUD_Backup_20261028_025620` in the working directory. Earlier guard work is a separate checkpoint; this inventory/HUD report does not claim new guard gameplay testing.
