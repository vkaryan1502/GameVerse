from pathlib import Path
p=Path('WeaponSystem_Implementation_Report.md');s=p.read_text(encoding='utf-8-sig')
s=s.replace('Simple playable pistol mesh; replacement art is still recommended','Original unused blockout retained; active mesh is now the imported SketchFab 9mm pistol')
s=s.replace('The blockout is visibly held at the right hand; final weapon art may need its own grip offsets.','The imported `/Game/SketchFab/9mm_pistol/StaticMeshes/9mm_pistol` is assigned at scale 0.09, approximately 21.6 cm long, and held at the existing right-hand socket.')
s=s.replace('`UsePistol` defaults false on guards, preserving the existing melee path. One existing guard, `BP_Guard7`, is opted in for this map.','`UsePistol` now defaults true and the existing `BP_Guard7` is configured for ranged combat. Explicit melee guards can still set UsePistol false; the melee branch remains.')
s=s.replace('Both existing animation graphs contain `DefaultSlot`; the montage was observed active immediately after firing.','Both animation graphs now contain a connected `Arms` slot matching the montage, an equipped pistol idle/aim pose from `MF_Pistol_Idle_ADS`, and an upper-body blend starting at spine_01. Existing DefaultSlot and lower-body locomotion remain. Actual hand-pose changes during firing were verified.')
a=s.index('- The pistol is a functional blockout mesh, not a finished textured production weapon.')
b=s.index('- No suitable gunshot',a)
s=s[:a]+'- The active mesh is the existing textured SketchFab 9mm pistol. The original blockout asset is unused and retained. The existing ammo pickup now uses `/Game/SketchFab/9mm_ammo_box/StaticMeshes/9mm_ammo_box` at its authored dimensions; pickup quantity/capacity behavior is unchanged.\n'+s[b:]
s+='''
## Follow-up guard, mesh and animation repair — 2 November 2026

The guard AI timer previously recorded LastAIUpdateTime before calculating its elapsed time. UpdateStealthAI now receives the elapsed time first, allowing ordinary sight detection to accumulate. The placed guard also had zero saved overrides for GuardMaxHealth and RangedAttackRange. These are corrected to 100 health and 1600 cm, with BeginPlay validation for older zero-valued instances. Guard pistols attach during BeginPlay, before combat is needed.

The montage used Arms while the old graphs only connected DefaultSlot. Arms now blends the existing mesh-space additive recoil onto the equipped pistol upper-body pose; no replacement animation asset or C++ was created.

**16/16 follow-up runtime assertions passed**, including actual timer-driven detection and shooting (no manual calls to UpdateStealthAI or TryRangedAttack), player damage in 12-point shots, wall and range blocking, correct imported meshes, BeginPlay attachment, player one-round fire/25 guard damage, montage playback and hand-pose movement. Seven affected Blueprints/Animation Blueprints compile with warnings treated as errors and all are UP_TO_DATE. Pickups are grounded and the map/assets are saved.

Evidence: pistol-revision-runtime.json, pistol-animation-integration-result.json, pistol-revision-base-result.json, pistol-revision-final-save.json. Backups: PistolRevision_Backup.
'''
p.write_text(s,encoding='utf-8')
