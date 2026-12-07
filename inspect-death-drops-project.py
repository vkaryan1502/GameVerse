import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 paths={'player':'/Game/Blueprints/Characters/BP_Player.BP_Player','inv':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory','item':'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase','key':'/Game/Blueprints/Items/BP_Keycard_Base.BP_Keycard_Base','ui':'/Game/UI/WBP_Inventory.WBP_Inventory','state':'/Game/Blueprints/BP_ShadowEscapeGameState.BP_ShadowEscapeGameState'}
 jobs={'player':['ApplyHealthDamage','Heal','StartSprint','StopSprint','StartCrouch','StopCrouch','Move','Aim','Interact','ToggleInventory','ShowInventory','CloseInventory','ToggleFlashlight','UpdateSurvivalSystems','EventGraph'],'inv':['DropItemQuantity','RemoveItem','AddKeycard','UseItem','CanUseItem','AddItemQuantity'],'item':['ConfigureWorldDrop','PickupItem','EventGraph'],'key':['EventGraph'],'ui':['DropSelectedItem','ConfirmQuantityDrop','UseSelectedItem'],'state':['RefreshMission','AdvanceObjective','EndSession']}
 out={}
 for label,fs in jobs.items():
  out[label]={'vars':c('list_variables',{'blueprint':{'refPath':paths[label]}}),'graphs':{f:c('read_graph_dsl',{'graph':{'refPath':paths[label]+':'+f}}) for f in fs}}
 out['player_components']=execute_tool(A+'get_components',json.dumps({'actor':{'refPath':'/Game/Blueprints/Characters/BP_Player.Default__BP_Player_C'}}))['returnValue']
 out['animations']={}
 for name in ['MM_Death_Front_01','MM_Death_Front_02','MM_Death_Front_03','MM_Death_Back_01','MM_Death_Left_01','MM_Death_Right_01']:
  p='/Game/Characters/Mannequins/Anims/Death/'+name+'.'+name
  schema=json.loads(execute_tool(O+'list_properties',json.dumps({'instance':{'refPath':p}}))['returnValue'])
  out['animations'][name]={'schema_keys':[k for k in schema if any(t.lower() in k.lower() for t in ['skeleton','length','rate','root','dataModel','frame'])],'properties':execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':['skeleton','rateScale']}))['returnValue']}
 return out
