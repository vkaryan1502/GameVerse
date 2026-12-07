# Blueprint-only pistol integration

1. Reuse BP_Player, BP_Guard (AI_Character), BP_GuardAIController, BP_ItemBase/BPI_Interactable, BP_Ammo, BPC_Inventory and WBP_GameplayHUD. Preserve graph backups and asset copies before edits.
2. Create only missing BP_Pistol and BP_GuardPistol. BP_Pistol derives from the existing pickup actor and overrides its interaction so successful equipment is retained instead of destroyed. Use the verified WeaponSocket and expose attachment offsets.
3. Keep reserve ammunition exclusively in BPC_Inventory. Loaded magazine ammo belongs to the weapon; reload transfers rounds atomically from the inventory. Add no second reserve counter.
4. Add semi-automatic Enhanced Input fire and reload actions to the existing mapping context. Gate shots by player life, UI/pause state, reload, magazine and cooldown. Use camera aim plus a muzzle obstruction trace and apply damage once.
5. Use compatible MM_Pistol_Fire_Montage (DefaultSlot) for player and ranged guard. Preserve melee attack montage. Extend existing guard with opt-in ranged combat, health and one-shot death handling; preserve patrol/detection/search graphs.
6. Extend existing HUD weapon function. Spawn a world pickup only after selecting a supported floor position in the current level. Reuse existing ammo pickup behavior.
7. Compile, save/reopen, validate socket fitting, ammo transfer, single damage/cooldown, wall blocking, guard state gates and death. Report any unverified cases separately.

Inspection found no usable pistol mesh. Build a small labelled blockout mesh from basic geometry; do not present it as a production weapon asset. Characters and pistol/death animations share SK_Mannequin. Existing WeaponSocket is present on both characters. No C++ or duplicate inventory/health component will be introduced.
