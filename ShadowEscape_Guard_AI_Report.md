# Shadow Escape — Guard AI upgrade

Implemented in existing Blueprint assets in `C:/Users/vk285/Documents/Shadow_Escape/ShadowEscape.uproject`, using Unreal Engine 5.8. No C++ gameplay code, new AI assets, new Blackboard keys, or replacement health/inventory system were added. Authoring and test scripts remain outside the game project.

## Existing architecture inspected

`BP_Guard` is a Character with per-instance PatrolPoints, detection values, search arrays, attack state, an AttackRange collision component, and a legacy PawnSensing component. `BP_GuardAIController` starts `BT_Guard_Stealth` and owns AIPerception hearing/sight configurations. The active tree uses `BB_Guard`, whose keys include patrol, target, sight, detection, noise, memory, and search values. Its branches prioritize Attack, Chase, Hear Noise, Investigate/Search, then Patrol.

The separate `BT_Guard`, `BB_Guard_Stealth`, older Blackboard service, existing task/decorator assets, `ABP_Guard`, `ABP_Guard1`, sword, montage, and player footstep-reporting function were inspected. The active tree's use of BB_Guard was retained: BB_Guard_Stealth lacks required patrol/noise/search keys. The active guard uses ABP_Guard and the compatible Manny unarmed attack montage.

The project has no detected gameplay Source module. AI gameplay and the existing player health are implemented in Blueprints. Existing BP_Player ReceiveAnyDamage/ApplyHealthDamage remains the damage entry point.

## Conflicts corrected

- Controller sight immediately wrote PlayerDetected/TargetActor while the guard maintained a separate gradual meter.
- The old detection event used frame delta even though its service runs at 0.1-second intervals. The new pump measures elapsed game time, capped at 0.25 seconds per sample.
- Attack-range overlap and service logic could disagree. Range is now derived by the authoritative update; start and hit validation additionally require facing and LOS.
- CurrentPatrolPoint was instance-synchronized, allowing guards to affect each other's route selection.
- GetNextSearchPoint advanced before reading, and the next-point task advanced again. Search now has one index owner.
- The old attack task finished immediately after requesting an attack; it now remains active through recovery and supports abort cleanup.
- Several active branch decorators had no self-abort behavior. Their Both abort mode now permits interruption on contact/range/memory/noise changes.
- Existing notify casts had no execution connection to their weapon actions. The enable notification now requests and immediately validates a guard-owned hit.
- The sword's independent 20-damage overlap handler could duplicate guard damage if a sword were equipped. Its guard-attached path is gated.
- The active search task instance initially retained a zero value for its new timeout; that node explicitly uses 3 seconds.
- Visible contact now receives controller focus and appropriate facing. Focus is cleared when contact is lost, restoring original movement-facing settings.

The existing sword-spawn/equip prototype is disconnected from BeginPlay. It remains disconnected; the tested guard continues to attack unarmed. Disconnected prototype graph nodes were preserved. Active detection, attack, and candidate-generation events are redirected to the new helper functions.

## Changed assets

| Existing asset | Purpose |
|---|---|
| [BP_Guard](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/BP_Guard.uasset>) | Owns detection, memory, derived state, focus, speeds, hit validation, search candidates, and EndPlay weapon cleanup. |
| [BP_GuardAIController](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/Controller/BP_GuardAIController.uasset>) | Keeps the existing tree and hearing component; stops direct sight Blackboard writes; validates and throttles hearing. |
| [BTService_BlackboardUpdate_Stealth](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/Services/BTService_BlackboardUpdate_Stealth.uasset>) | Removes competing Blackboard calculations; existing reference retained for compatibility. |
| [BTT_Attack](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/Tasks/BTT_Attack.uasset>) | Waits through windup/recovery; cancels safely on abort. |
| [BTT_ClearNoise](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/Tasks/BTT_ClearNoise.uasset>) | Clears guard-owned noise and Blackboard state together; preserves recently refreshed noise. |
| [BTT_SearchArea](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/Tasks/BTT_SearchArea.uasset>) | Traverses candidates with one movement request per candidate, 0.2-second polling, and bounded timeouts. |
| [BTT_NextSearchPoint](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/Tasks/BTT_NextSearchPoint.uasset>) | Stops advancing the index a second time; retains its existing tree reference. |
| [BTT_EndInvestigation](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/Tasks/BTT_EndInvestigation.uasset>) | Clears guard/search/Blackboard state together and marks return to patrol; protects newly detected contact. |
| [BTT_FindNextPatrolPoint](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/Tasks/BTT_FindNextPatrolPoint.uasset>) | Clamps route indexes, handles null/empty routes without invalid array reads, and preserves route assignments. |
| [ABP_Guard](<C:/Users/vk285/Documents/Shadow_Escape/Content/Animations/ABP_Guard.uasset>) | Connects the existing EnableWeaponCollision animation notification to a single guard-owned hit request. |
| [BP_Sword](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/BP_Sword.uasset>) | Guard-attached swords no longer apply a separate unconditional overlap hit; other existing sword uses retain their old path. |
| [BT_Guard_Stealth](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/BehaviourTree/BT_Guard_Stealth.uasset>) | Enables Both abort mode on attack/chase/hearing/investigation conditions; configures the active search node timeout and search wait. |
| [BB_Guard](<C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/Blackboard/BB_Guard.uasset>) | Turns off instance synchronization for CurrentPatrolPoint. |

Only these 13 assets were saved for this AI work. Earlier inventory, player-animation, and level changes were preserved. Neither map geometry nor patrol-point assignments were changed.

## State and perception behavior

`AIState` is one derived Name value on each guard: Patrol, Suspicious, Investigate, Search, Chase, Attack, or ReturnToPatrol. It reports the authoritative guard data used by the existing tree; the existing tree remains responsible for branch execution.

- Valid visible contact accumulates DetectionValue. At 30 it becomes suspicious and remembers the observed location. At 95 it acquires chase contact.
- The acquired latch releases at 55, providing hysteresis. Current contact and TargetActor are cleared immediately when sight is lost; the remembered location remains available for investigation.
- Reacquisition can resume chase directly while recognition remains latched. It clears interrupted search/noise flags.
- Remembered visual locations lead into the existing investigation/search branch. Completion or the overall deadline clears memory and returns to the selected patrol route.
- Noise uses its reported stimulus location, never the source actor's later position. Failed stimuli, insignificant noise, and guard-generated noise are ignored. Strong visual recognition takes precedence.
- Attack state lasts through windup and recovery. Abort prevents a later hit. Player health at zero or an invalid player stops attacking and clears contact.

Vision samples use 3D distance, horizontal FOV, and controller LOS. Near-range instant detection still requires visibility, cone, and concealment checks. Crouching reduces gain; movement faster than 150 cm/s increases it. The existing IsHidden flag blocks sight. Peripheral sight below a horizontal dot of 0.85 reduces gain. No light-level estimation was added.

The now-unused native AIPerception sight configuration starts disabled, avoiding a second active visual scan. AIPerception hearing remains enabled with its existing 1500 cm range, affiliation settings, and 2-second stimulus age. The existing BTS_UpdateDetection service remains the 0.1-second update trigger. The old stealth Blackboard service remains referenced but performs no competing writes.

## Tuning

Select an existing BP_Guard instance or open its Class Defaults. Tuning is grouped under **Stealth AI**.

| Group | Defaults |
|---|---|
| Vision | FarRange 1600 cm; CloseRange 200; MediumRange 500; InstantDetectionRange 125; VisionDotThreshold 0.5 (120-degree horizontal cone) |
| Detection | Maximum 100; SuspiciousThreshold 30; DetectedThreshold 95; release 55; close/medium/far gain 120/60/25 per second; decay 35 per second |
| Visibility | Crouch multiplier 0.45; movement multiplier 1.35; peripheral multiplier 0.5 |
| Movement | Patrol 180, investigate 250, chase 430 cm/s |
| Combat | MeleeRange 175 cm; facing dot 0.5; damage 20; fallback windup 0.3 s; recovery 0.8 s; start-to-start cooldown 1.8 s |
| Search | Radius 650 cm; up to 4 unique random reachable candidates; overall memory/search budget 18 s |
| Hearing | Minimum strength 0.15; refresh interval 0.75 s; location tolerance 150 cm; noise-memory lifetime 8 s |
| Debug | DebugAI draws the current state above the guard; DetectionValue and existing Blackboard values remain inspectable |

The BTT_SearchArea node in BT_Guard_Stealth has SearchMoveTimeout = 3 seconds. It polls at 0.2-second intervals and advances after arrival or timeout. Failed/unreachable candidates cannot retain that task indefinitely. Search uses reachable queries and rejects exact duplicate candidate vectors. No explicit per-frame MoveTo is issued by the detection update.

## Attack and animation integration

TryStartAttack validates the current player, health, sight, concealment, range, facing, active attack lock, and cooldown. It snapshots AttackTarget, stops movement, and plays the existing `MM_Attack_01_Montage`.

`ABP_Guard.AnimNotify_EnableWeaponCollision` sets AttackHitRequested and calls the existing guard update event. TickGuardAttack checks that the snapshot still matches the tracked target, revalidates the hit conditions, and consumes the hit request before calling ApplyDamage. Repeated updates/notifications cannot apply another hit in that attack. The existing player AnyDamage handler updates the same health used by inventory healing.

UseTimedAttackFallback defaults to false: the existing animation notification controls the hit. If deliberately enabled, the configured windup provides a timed request instead. Recovery and cooldown still apply. The montage is 1 second long; actual live tests observed the hit near 0.5 seconds.

ReceiveEndPlay calls CleanupGuardResources, invalidates combat references, and destroys CurrentWeapon when valid. This was tested with a temporary real sword reference and with the ordinary empty weapon reference.

## Added members and functions

New guard variables:

`AIState`, `HasLastKnownLocation`, `DetectionReleaseThreshold`, `VisionDotThreshold`, `CrouchVisibilityMultiplier`, `MovingVisibilityMultiplier`, `PeripheralVisibilityMultiplier`, `AttackFacingDot`, `AttackDamage`, `AttackWindup`, `AttackRecovery`, `AttackCooldown`, `AttackStartedAt`, `NextAttackTime`, `AttackHitConsumed`, `SearchDuration`, `SearchEndsAt`, `PatrolSpeed`, `InvestigateSpeed`, `ChaseSpeed`, `DebugAI`, `LastStimulusTime`, `NoiseMemoryDuration`, `AttackTarget`, `MeleeRange`, `LastAIUpdateTime`, `AttackHitRequested`, `UseTimedAttackFallback`, `ReturningToPatrol`, `NoiseMinimumStrength`, `NoiseRefreshInterval`, `NoiseLocationTolerance`.

New guard functions: EvaluateStealthSight, UpdateStealthAI, PublishStealthState, CanAttackTarget, TryStartAttack, TickGuardAttack, CancelGuardAttack, BuildSearchPoints, FinishGuardInvestigation, PumpStealthAI, HasLivingPlayer, UpdateCombatFocus, CleanupGuardResources.

BTT_SearchArea adds RequestSearchPoint and CompleteSearchSweep, plus SearchPollAccumulator, SearchMoveStartedAt, SearchMoveTimeout, SearchGoal, SearchController, and SearchGuard. These task references belong to each Blueprint task instance.

No new enum, Behavior Tree, Blackboard, component Blueprint, or game asset was created. The misspelled existing LastKnownLoacation variable was retained to preserve references. All temporary test functions were removed, including SpawnGuardAITestActor, SetGuardAITestValue, and PrepareGuardTeardownTest.

## Verification

| Check | Result |
|---|---|
| Changed Blueprint compilation | All 11 changed Blueprint assets compiled; final guard recompiled after teardown and snapshot validation |
| Targeted saving | All 13 changed assets saved successfully |
| Deterministic PIE checks | 31/31 passed, rerun after focus changes |
| Live existing Behavior Tree | 7/7 passed: patrol movement, actual reported footsteps, noise-location memory, search entry, candidate progression, bounded return, and montage-driven combat |
| Live notification check | Passed: health stayed at 100 during windup, fell once to 80 at the notification, and remained 80 through recovery |
| Guard destruction | Passed with an assigned real sword: guard and sword both became invalid |
| Final saved-Blueprint combat smoke | Passed without fixture functions or a manual hit request, after the target-identity check |
| Temporary function removal | Verified absent before final save |

The 31 checks include distance/FOV/hidden/crouch behavior, gradual gain/decay, suspicion/acquisition, hysteresis, LOS loss and reacquisition, wall-blocked sight and hits, windup/range/facing revalidation, single damage, cooldown, search deadline, independent Blackboard/detection data for two guards, preserved patrol assignments, bounded unique candidate generation, and player defeat handling.

Evidence files are beside this report: guard-runtime-tests.json, guard-live-tree-test.json, guard-live-montage-test.json, guard-teardown-test.json, guard-final-combat-smoke.json, guard-final-validation.json, and guard-teardown-final-validation.json. Final snapshot comparison also compiled with Object Reference inputs; see guard-snapshot-identity-result.json.

Tests ran in LVL_Facility PIE. No packaged build or many-guard performance profile was run. The final snapshot-mismatch rejection was compile/type-audited; the final live smoke exercised the matching-target damage path.

## Editor setup and remaining gameplay checks

The existing LVL_Facility guard requires no additional wiring for the tested behavior.

1. For another level, place the existing BP_Guard, keep BP_GuardAIController, and assign that instance's PatrolPoints array to its intended route. Ensure the route and rooms are covered by a NavMeshBoundsVolume; press P to inspect navigation, including stairs and raised landings.
2. Keep BT_Guard_Stealth using BB_Guard. Keep CurrentPatrolPoint instance synchronization off. In the tree, verify the active BTT_SearchArea node's SearchMoveTimeout remains 3 seconds. Existing Attack/Chase/Hear Noise/Investigate abort conditions are already configured.
3. Retain ABP_Guard, its montage slot, and the existing EnableWeaponCollision notification on MM_Attack_01_Montage. If replacing animation assets, preserve this event or explicitly opt into the timed fallback. Do not add a second player-damage call in the sword or animation Blueprint.
4. Footstep sources can use the existing BP_Player.ReportFootstepNoise(Loudness). For a door, thrown object, or prop that does not already report sound, add the built-in ReportNoiseEvent at the actual gameplay action: NoiseLocation = the action location, Instigator = the source actor, a suitable Loudness, and an intended MaxRange. Hearing integration accepts these valid non-guard sources, but no unrelated door/prop action graphs were changed.
5. Hiding mechanics should continue updating BP_Player.IsHidden, and crouch logic should update its existing IsCrouched value. Walk/run/crouch footstep timing across all player animations still needs a manual playthrough.
6. Play through the underground map separately: verify all stair/door navigation, narrow corners, changing cover, moving targets during windup, and reacquisition during every search stage. This task did not alter or validate that map's geometry.
7. Stress-test several guards, simultaneous searches/attacks, and sealed-off/unreachable chase/investigation destinations. Search-task retries are bounded; native tree MoveTo failure/backoff behavior for every level-specific chase or investigation path was not exhaustively profiled.
8. The guard safely stops on player health zero. A new player death cinematic, respawn flow, stun system, and new hit-reaction animations were not added because no established implementation for those extensions was identified in this task's inspected architecture.

No unresolved Blueprint compilation errors remain. Earlier unrelated door CurrentPlayer warnings and one stale animation-preview warning appeared in the editor session during authoring; they are not evidence of a new AI runtime failure. The preview compile was refreshed successfully.

A pre-edit filesystem backup is stored at `C:/Users/vk285/Documents/New folder/AI_Backup_20261027_204158`, with initial graph/property inspection JSON files alongside this report. The editor was left out of PIE. Existing unrelated unsaved assets were not saved as a batch.
