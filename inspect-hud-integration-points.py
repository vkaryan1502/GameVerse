import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 paths=['/Game/Blueprints/Items/BP_Keycard_Base.BP_Keycard_Base:EventGraph','/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase:ConfigureWorldDrop','/Game/Blueprints/Characters/BP_Player.BP_Player:Interact','/Game/Blueprints/Doors/BP_Door.BP_Door:EventGraph','/Game/UI/WBP_Inventory.WBP_Inventory:InitializeInventory','/Game/UI/WBP_Inventory.WBP_Inventory:RefreshInventory']
 out={}
 for p in paths:out[p]=execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':p}}))['returnValue']
 out['gamemode']=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':'/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode'},'properties':['gameStateClass','defaultPawnClass','playerControllerClass','HUDClass']}))['returnValue']
 return out
