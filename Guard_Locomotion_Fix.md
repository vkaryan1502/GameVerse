# Guard locomotion fix

Changed only Content/Animations/ABP_Guard.uasset.

The existing ShouldMove condition required GroundSpeed > 0.01 and nonzero CurrentAcceleration. BP_Guard navigation uses bUseAccelerationForPaths = false, so path movement supplies velocity while CurrentAcceleration can remain zero.

ShouldMove now uses GroundSpeed > 3 cm/s directly. This enables walk/run during AI movement and returns to idle when stopped. Existing blend space, foot IK, animation clips, attack slot, and hit notification wiring were preserved.

Compilation succeeded. Four live PIE checks passed: moving samples present, ShouldMove true during movement with zero acceleration, foot pose changes while moving, and ShouldMove false after stopping. Measured patrol speed was 180 cm/s with acceleration 0. Bone refresh was enabled only on the runtime test instance to measure off-screen foot poses; this setting was not saved to the guard asset. PIE was stopped after validation.

Evidence: guard-locomotion-runtime-check.json. Backup before this fix: ABP_Guard_before_locomotion_fix.uasset, outside the game project.
