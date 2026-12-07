# Nearby pickup names

Implemented using the existing BP_Player, BP_ItemBase and WBP_Interaction. No new widget or gameplay asset was created.

- Existing pickup sphere now overlaps the player. Nearby eligible pickups use their existing ItemData.DisplayName in the same interaction widget used by doors.
- A0.1-second player timer selects the closest visible pickup within200 cm of the player's actor location. The item's proximity overlap must also be active. Line-of-sight checks prevent labels appearing through walls and closed doors.
- The widget shows `Press E to Pick Up` and the item name. The existing E interaction handles the displayed item through its original interface/pickup logic, with the original aimed interaction retained as fallback.
- Leaving or collecting an item clears or changes the prompt. Nearby door text is restored when appropriate. Inventory-open and dead states hide the item prompt, and death clears its timer.
- Shared pickup configuration also runs on new world drops, preserving their existing quantities and collection rules.

Changed existing assets: `/Game/Blueprints/Characters/BP_Player`, `/Game/Blueprints/Items/BP_ItemBase`, and pickup component configuration in `/Game/Maps/LVL_Facility`. The existing interaction widget's design was reused.

Final runtime validation: **37/37 passed**. Checks cover battery, ammo, medkit and all three keycard names, automatic enter/leave behaviour, inventory visibility, collection via the player interaction function, dropped pickups, closest-item selection, closed/open door occlusion and door prompt restoration, and death.

Evidence: `nearby-item-prompt-runtime-tests.json` and `nearby-item-prompt-save.json` in this folder. Backups are in `ItemPrompt_Backup_20261029`. Runtime behaviour is Blueprint-only; editor scripts in this folder are authoring/validation tools.
