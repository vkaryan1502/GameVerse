import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(n,json.dumps(a)).get('returnValue')
def run():
 out={}
 for name,path in [('player','/Game/Blueprints/Characters/BP_Player.BP_Player'),('guard','/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard'),('controller','/Game/Blueprints/AI/Controller/BP_GuardAIController.BP_GuardAIController'),('ammo','/Game/Blueprints/Items/BP_Ammo.BP_Ammo'),('item','/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase'),('inventory','/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'),('hud','/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD'),('player_anim','/Game/Animations/ABP_Player.ABP_Player'),('guard_anim','/Game/Animations/ABP_Guard.ABP_Guard')]:
  out[name]={'path':path,'graphs':c(B+'list_graphs',{'blueprint':{'refPath':path}}),'variables':c(B+'list_variables',{'blueprint':{'refPath':path}})}
 return out
