import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 out={}
 for p,names in [('/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory',['GetAmmunitionQuantity','RemoveItem','GetTypeQuantity','UseItem']),('/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase',['PickupItem']),('/Game/Blueprints/Characters/BP_Player.BP_Player',['TryInteractNearbyItem'])]:
  for n in names:out[p+':'+n]=execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':p+':'+n}}))['returnValue']
 return out
