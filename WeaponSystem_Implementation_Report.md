# Shadow Escape — Blueprint pistol implementation

Implemented and saved on 2 November 2026 in `C:\Users\vk285\Documents\Shadow_Escape\ShadowEscape.uproject`.
Test placement is in `/Game/Maps/LVL_Facility`, as requested.

## Existing assets inspected

- Player: `/Game/Blueprints/Characters/BP_Player`
- Guard: `/Game/Blueprints/AI/AI_Character/BP_Guard`
- Controller: `/Game/Blueprints/AI/Controller/BP_GuardAIController`
- Inventory: `/Game/Blueprints/Components/BPC_Inventory`
- Pickup parent and ammunition: `/Game/Blueprints/Items/BP_ItemBase`, `/Game/Blueprints/Items/BP_Ammo`
- Interaction interface: `/Game/Blueprints/Interfaces/BPI_Interactable`
- HUD: `/Game/UI/WBP_GameplayHUD`
- Animation Blueprints: `/Game/Animations/ABP_Player`, `/Game/Animations/ABP_Guard`
- Controller/input context: `/Game/ThirdPerson/Blueprints/BP_ThirdPersonPlayerController`, `/Game/Input/IMC_Default`, `/Game/Input/IMC_MouseLook`
- Player Quinn and guard Manny meshes, the shared `/Game/Characters/Mannequins/Meshes/SK_Mannequin` skeleton, existing pistol/melee/death animations and sockets.

## Assets created

| Asset | Purpose |
|---|---|
| `/Game/Blueprints/Weapons/BP_Pistol` | Child of the existing item parent; pickup, attachment, firing and reload logic |
| `/Game/Blueprints/Weapons/BP_GuardPistol` | Pistol child with separate AI damage, range and cooldown defaults |
| `/Game/Blueprints/Weapons/SM_Pistol_Blockout` | Original unused blockout retained; active mesh is now the imported SketchFab 9mm pistol |
| `/Game/Input/Actions/IA_FirePistol` | Boolean Enhanced Input action |
| `/Game/Input/Actions/IA_ReloadPistol` | Boolean Enhanced Input action |

## Existing assets modified

`BP_Player`, `BP_Guard`, `BPC_Inventory`, `WBP_GameplayHUD`, `IMC_Default`, and `LVL_Facility`.
No C++ source was created or edited. Runtime implementation is entirely Blueprint based. Python was used only for editor authoring and testing.

## Behavior and configuration

- Existing E interaction and nearby-item widget collect the pistol. The prompt displays “Press E to Pick Up” and “Pistol” using the existing two-line presentation.
- Pickup validates availability, player state, range and the actual `WeaponSocket`. It stores the equipped reference and owner only after attachment succeeds, disables pickup collision, and rejects duplicate pickup.
- Both characters attach to the verified `WeaponSocket` on their existing mesh. Location/rotation offsets remain exposed. The imported `/Game/SketchFab/9mm_pistol/StaticMeshes/9mm_pistol` is assigned at scale 0.09, approximately 21.6 cm long, and held at the existing right-hand socket.
- Reserve ammunition remains exclusively in `BPC_Inventory.InventoryItems`, using the existing Ammo category and `BP_Ammo` pickup. Magazine rounds are transferred out of that inventory on reload. The existing reserve capacity of 10 is preserved.
- Player defaults: damage 25, magazine capacity 12, fire delay 0.3 seconds, reload duration 1.1 seconds, maximum trace range 6000 cm. Empty pickup auto-reloads when reserve exists.
- Existing `IMC_Default`: Left Mouse Button → `IA_FirePistol`; R → `IA_ReloadPistol`. Each has exactly one player event connected through **Started**, with Triggered unconnected. Existing E and movement mappings remain.
- Fire checks alive/equipped/pause/inventory/reload/cooldown/ammo state. Camera aim plus a separate muzzle obstruction trace prevents firing through walls. Each accepted player shot consumes one round and applies damage once.
- HUD reuses the existing weapon text and inventory updates, displaying magazine/reserve and hiding weapon information when unequipped.
- `UsePistol` now defaults true and the existing `BP_Guard7` is configured for ranged combat. Explicit melee guards can still set UsePistol false; the melee branch remains. Its pistol initializes once; existing detection, visibility, search and inspection states gate ranged attacks.
- AI pistol defaults: damage 12, fire delay 0.9 seconds, trace range 1800 cm; guard attack range 1600 cm. AI uses an explicit unlimited-ammunition setting, not a second player reserve store.
- Guard damage adds health/death handling to the existing guard Blueprint. Death latches once, stops movement/combat/AI timers, destroys the pistol and retains the non-looping death pose.

## Animation assets

Player and ranged guard fire use the existing compatible montage:
`/Game/Characters/Mannequins/Anims/Pistol/MM_Pistol_Fire_Montage`.
Both animation graphs now contain a connected `Arms` slot matching the montage, an equipped pistol idle/aim pose from `MF_Pistol_Idle_ADS`, and an upper-body blend starting at spine_01. Existing DefaultSlot and lower-body locomotion remain. Actual hand-pose changes during firing were verified.

Guard death uses:
`/Game/Characters/Mannequins/Anims/Death/MM_Death_Front_01`.
It plays once in single-node mode and does not return to the locomotion graph.

The existing melee montage `/Game/Characters/Mannequins/Anims/Unarmed/Attack/MM_Attack_01_Montage` remains available to melee guards.

## Saved map placement

- `WeaponSystem_Pistol_Pickup`: near the existing PlayerStart, grounded at approximately X1323.92, Y1924.01, Z28.14.
- `WeaponSystem_Ammo_Pickup`: existing BP_Ammo, approximately X1328.84, Y2009.01, Z19.80.
- Existing `BP_Guard7`: `UsePistol = true`.

## Verification

**35/35 automated Play-in-Editor assertions passed.** These cover world pickup, existing interaction, attachment, duplicate refusal, prompt cleanup, exact magazine/reserve transfers, shot consumption, single damage application, cooldown, empty ammunition, player/guard wall blocking, guard damage, duplicate guard weapon prevention, guard death latching/final mode, and dead-player/dead-guard firing prevention.

Additional actual input checks in the viewport:

- E equipped the pistol and removed its pickup prompt.
- One left click changed magazine 10 → 9, with no repeated firing after release.
- E collected the existing ammo pickup: reserve 0 → 5; HUD updated to 9 / 5.
- R transferred exactly three rounds: HUD 12 / 2.
- Player firing montage confirmed active using the existing animation instance.
- Paused firing returned false and consumed no ammunition.

Final graph audit removed duplicate authoring-time input events and confirmed one Started binding per action. All six modified Blueprints compile with warnings treated as errors; all are UP_TO_DATE. Temporary `ValidationSpawnGuard` and `ValidationSpawnWall` test functions were removed before final save. Test-spawned actors and altered test states existed only in PIE and were discarded.

Evidence files: `weapon-runtime-passed.json`, `weapon-final-input-results.json`, `weapon-binding-audit.json`, `weapon-deduplicate-input-result.json`, `weapon-cleanup-final-result.json`, `weapon-final-audit.json` in this workspace.

Existing patrol, chase, inspection and search graphs were retained and ranged combat is an opt-in branch. A full multi-room AI navigation regression was not performed as part of the pistol tests.

## Remaining art/dependencies and known unrelated issue

- The active mesh is the existing textured SketchFab 9mm pistol. The original blockout asset is unused and retained. The existing ammo pickup now uses `/Game/SketchFab/9mm_ammo_box/StaticMeshes/9mm_ammo_box` at its authored dimensions; pickup quantity/capacity behavior is unchanged.
- No suitable gunshot or muzzle-flash assets were found, and no sound was added, respecting the earlier request to remove added sounds.
- Existing compatible firing and death animations are assigned; no animation import or retargeting is required for the current Quinn/Manny characters.
- PIE still reports an existing `BP_ShadowEscapeGameInstance.StartGameplayMusic` missing SpawnSound2D return/FadeIn reference. This unrelated music error predates the weapon work and was not modified. It does not prevent the verified weapon tests from running.

## Follow-up guard, mesh and animation repair — 2 November 2026

The guard AI timer previously recorded LastAIUpdateTime before calculating its elapsed time. UpdateStealthAI now receives the elapsed time first, allowing ordinary sight detection to accumulate. The placed guard also had zero saved overrides for GuardMaxHealth and RangedAttackRange. These are corrected to 100 health and 1600 cm, with BeginPlay validation for older zero-valued instances. Guard pistols attach during BeginPlay, before combat is needed.

The montage used Arms while the old graphs only connected DefaultSlot. Arms now blends the existing mesh-space additive recoil onto the equipped pistol upper-body pose; no replacement animation asset or C++ was created.

**16/16 follow-up runtime assertions passed**, including actual timer-driven detection and shooting (no manual calls to UpdateStealthAI or TryRangedAttack), player damage in 12-point shots, wall and range blocking, correct imported meshes, BeginPlay attachment, player one-round fire/25 guard damage, montage playback and hand-pose movement. Seven affected Blueprints/Animation Blueprints compile with warnings treated as errors and all are UP_TO_DATE. Pickups are grounded and the map/assets are saved.

Evidence: pistol-revision-runtime.json, pistol-animation-integration-result.json, pistol-revision-base-result.json, pistol-revision-final-save.json. Backups: PistolRevision_Backup.
