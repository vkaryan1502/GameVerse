import json,pathlib
R=pathlib.Path('.');d=json.loads((R/'weapon-graph-job.json').read_text());P='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol:'
d[P+'CanWeaponAct']='''(fn CanWeaponAct ()
(if (or (not (Variables|Default|GetIsEquipped)) (Game|IsGamePaused)) (return false))
(if (Variables|Default|GetInfiniteAmmo) (return true))
(bind player (Utilities|Casting|CastToBP_Player (Variables|Default|GetWeaponOwner)) (:then (return (and (Class|BPPlayer|CanPerformGameplay :self player) (not (Class|BPPlayer|GetIsInventoryOpen :self player))))) (:CastFailed (return false))))'''
d[P+'GetReserveAmmo']='''(fn GetReserveAmmo ()
(bind player (Utilities|Casting|CastToBP_Player (Variables|Default|GetWeaponOwner)) (:then
(bind inventory (Utilities|Casting|CastToBPC_Inventory (Actor|GetComponentByClass :self player :ComponentClass "/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C")) (:then (return (Class|BPCInventory|GetAmmunitionQuantity :self inventory))) (:CastFailed (return 0)))) (:CastFailed (return 0))))'''
s='import json\ndef run():\n out={}\n'
for n in ['CanWeaponAct','GetReserveAmmo']:
 s+=' out['+repr(n)+']=execute_tool("editor_toolset.toolsets.blueprint.BlueprintTools.write_graph_dsl",'+repr(json.dumps({'graph':{'refPath':P+n},'code':d[P+n]}))+')\n'
s+=' return out\n';(R/'weapon-gate-fix.py').write_text(s);(R/'weapon-graph-job.json').write_text(json.dumps(d,indent=2))
