import json
def run():
 B='editor_toolset.toolsets.blueprint.BlueprintTools.';bp={'refPath':'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'};out={}
 for n in ['ValidationSpawnGuard','ValidationSpawnWall']:out[n]=execute_tool(B+'remove_function_graph',json.dumps({'blueprint':bp,'graph_name':n}))
 for p in ['/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol','/Game/Blueprints/Weapons/BP_GuardPistol.BP_GuardPistol','/Game/Blueprints/Characters/BP_Player.BP_Player','/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard','/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory','/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD']:out[p]=execute_tool(B+'compile_blueprint',json.dumps({'blueprint':{'refPath':p},'warnings_as_errors':True}))
 return out
