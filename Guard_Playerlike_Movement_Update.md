# Guard movement update

Updated the existing BP_Guard, BT_Guard_Stealth, and the placed BP_Guard7 movement component in LVL_Facility. No new game assets were created.

Changes:
- Enabled acceleration-based path following on the guard class and placed guard.
- Set acceleration and walking deceleration to 1500, matching the player.
- Set yaw turn rate to 540 degrees/second and braking friction factor to 1.
- Enabled fixed path braking distance of 200 cm.
- While traveling, the guard faces movement direction. It focuses on the player when in melee range or attacking.
- Reduced the chase Move To acceptance radius from 100 to 50 cm so capsule reach tests stop within the existing 175 cm attack range.
- Retained the existing patrol/investigation/chase speed tuning and velocity-driven locomotion animation.

Verification:
- BP_Guard compiled successfully.
- The placed guard's serialized component retained old defaults, so it was updated specifically as well as the class default.
- All three existing assets saved successfully after a brief PIE restart.
- Read-only inspection of the restarted PIE guard confirmed acceleration-based paths, max acceleration 1500, and yaw rotation rate 540.
- Live patrol sampling recorded rest, an intermediate speed of 125 cm/s, full patrol speed 180 cm/s, and turning toward the new route direction. This was observed without moving the player or issuing test movement commands.
- This turn did not run the prepared automated chase/attack scenario because the user was actively playtesting; the revised chase radius and facing logic were compiled and saved, but the full live combat regression remains unverified for this movement change.

Evidence: guard-playerlike-movement-result.json, guard-placed-movement-result.json, guard-live-movement-after-save.json, guard-live-movement-trace.json, guard-movement-observation-summary.json.

The play preview was restarted after saving and left available for the user's playtest. Backups of the prior guard Blueprint, tree, and map are stored alongside this report outside the game project.
