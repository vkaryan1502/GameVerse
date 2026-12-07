import json

def nodes(g):
    ns=execute_tool('editor_toolset.toolsets.blueprint.BlueprintTools.find_nodes',json.dumps({'graph':g,'title':''}))['returnValue']
    return execute_tool('editor_toolset.toolsets.blueprint.BlueprintTools.get_node_infos',json.dumps({'nodes':ns}))['returnValue']
def props(obj):
    return execute_tool('editor_toolset.toolsets.object.ObjectTools.list_properties',json.dumps({'instance':obj}))['returnValue']
def parent(bp):
    return execute_tool('editor_toolset.toolsets.blueprint.BlueprintTools.get_parent',json.dumps({'blueprint':bp}))['returnValue']
def cdo(bp):
    return execute_tool('editor_toolset.toolsets.blueprint.BlueprintTools.get_default_object',json.dumps({'blueprint':bp}))['returnValue']
def components(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_components',json.dumps({'actor':a}))['returnValue']
def run():
    graphs=['/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:AddItem','/Game/Blueprints/Characters/BP_Player.BP_Player:EventGraph','/Game/UI/WBP_Inventory.WBP_Inventory:EventGraph','/Game/UI/WBP_Inventory.WBP_Inventory:RefreshInventory','/Game/UI/WBP_InventorySlot.WBP_InventorySlot:EventGraph']
    player={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'}
    return {'graphs':{p:nodes({'refPath':p}) for p in graphs},'player_parent':parent(player),'player_props':props(player),'player_components':components(cdo(player)),'item_struct_props':props({'refPath':'/Game/Blueprints/Structs/ST_InventoryItem.ST_InventoryItem'}),'item_enum_props':props({'refPath':'/Game/Blueprints/Enums/E_ItemType.E_ItemType'}),'widget_props':props({'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory'})}
