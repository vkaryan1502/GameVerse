import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={}
 for p in ['/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory','/Game/Blueprints/Items/BP_Ammo.BP_Ammo','/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase','/Game/ThirdPerson/Blueprints/BP_ThirdPersonPlayerController.BP_ThirdPersonPlayerController']:
  out[p]={'variables':c('list_variables',{'blueprint':{'refPath':p}}),'graphs':c('list_graphs',{'blueprint':{'refPath':p}})}
 return out
