import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 p={'refPath':'/Game/Maps/UEDPIE_0_LVL_Facility.LVL_Facility:PersistentLevel.BP_Player_C_0'}
 components=execute_tool(A+'get_components',json.dumps({'actor':p}))['returnValue']
 component_props={}
 for component in components:
  path=component['refPath']
  if 'BPC_Inventory' in path:component_props['inventory']=execute_tool(O+'get_properties',json.dumps({'instance':component,'properties':['BatteryCapacity','AmmunitionCapacity','MedkitCapacity','InventoryItems']}))['returnValue']
  if 'StaminaComponent' in path:component_props['stamina']=execute_tool(O+'get_properties',json.dumps({'instance':component,'properties':['Stamina','MaxStamina']}))['returnValue']
 graphs=c('list_graphs',{'blueprint':{'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'}})+c('list_graphs',{'blueprint':{'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}})
 temporary=[g for g in graphs if any(t in g['refPath'] for t in ['SpawnHUDTestActor','SetHUDTestVitals','ResetHUDTestInventory','RunHUDDialogPreview'])]
 return {'live_player':execute_tool(O+'get_properties',json.dumps({'instance':p,'properties':['Health','MaxHealth','IsSprinting']}))['returnValue'],'components':component_props,'temporary_helpers_remaining':temporary}
