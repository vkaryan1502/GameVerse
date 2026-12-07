import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 paths=['/Game/Blueprints/Characters/BP_Player','/Game/Blueprints/Components/BPC_Inventory','/Game/Blueprints/Items/BP_ItemBase','/Game/Blueprints/Items/BP_Battery','/Game/Blueprints/Items/BP_Ammo','/Game/Blueprints/Items/BP_Medkit','/Game/UI/WBP_Inventory','/Game/UI/WBP_InventorySlot','/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode','/Game/Blueprints/Doors/BP_ExitDoor','/Game/Blueprints/BP_ExitDoor']
 out={}
 for path in paths:
  bp={'refPath':path+'.'+path.rsplit('/',1)[1]};vs=c('list_variables',{'blueprint':bp})
  out[path]={'variables':vs,'graphs':c('list_graphs',{'blueprint':bp}),'parent':c('get_parent',{'blueprint':bp}),'defaults':execute_tool(O+'get_properties',json.dumps({'instance':bp,'properties':vs}))['returnValue'] if vs else '{}'}
 return out
