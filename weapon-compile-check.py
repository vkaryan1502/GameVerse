import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={}
for p in ['/Game/Blueprints/Components/BPC_Inventory','/Game/Blueprints/Weapons/BP_Pistol','/Game/Blueprints/Weapons/BP_GuardPistol','/Game/Blueprints/Characters/BP_Player','/Game/Blueprints/AI/AI_Character/BP_Guard','/Game/UI/WBP_GameplayHUD']:
 bp=unreal.load_asset(p)
 try:BT.compile_blueprint(bp);out[p]=str(bp.get_editor_property('status'))
 except Exception as e:out[p]={'error':str(e),'status':str(bp.get_editor_property('status'))}
(R/'weapon-compile-check.json').write_text(json.dumps(out,indent=2))
