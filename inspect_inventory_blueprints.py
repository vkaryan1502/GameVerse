import json

def graphs(bp):
    return execute_tool('editor_toolset.toolsets.blueprint.BlueprintTools.list_graphs',json.dumps({'blueprint':bp}))['returnValue']
def variables(bp):
    return execute_tool('editor_toolset.toolsets.blueprint.BlueprintTools.list_variables',json.dumps({'blueprint':bp}))['returnValue']
def defaults(bp,names):
    return execute_tool('editor_toolset.toolsets.object.ObjectTools.get_properties',json.dumps({'instance':bp,'properties':names}))['returnValue']
def dsl(g):
    return execute_tool('editor_toolset.toolsets.blueprint.BlueprintTools.read_graph_dsl',json.dumps({'graph':g}))['returnValue']
def docs():
    return execute_tool('editor_toolset.toolsets.blueprint.BlueprintTools.get_graph_dsl_docs','{}')['returnValue']
def run():
    paths=['/Game/Blueprints/Components/BPC_Inventory','/Game/Blueprints/Characters/BP_Player','/Game/Blueprints/Items/BP_ItemBase','/Game/Blueprints/Items/BP_Battery','/Game/Blueprints/Items/BP_Ammo','/Game/Blueprints/Items/BP_Keycard_Base','/Game/Blueprints/Items/BP_Keycard','/Game/Blueprints/Doors/BP_Door','/Game/UI/WBP_Inventory','/Game/UI/WBP_InventorySlot']
    results={}
    for p in paths:
        bp={'refPath':p+'.'+p.rsplit('/',1)[1]}; vs=variables(bp); gs=graphs(bp)
        results[p]={'variables':vs,'defaults':defaults(bp,vs) if vs else '{}','graphs':[{'graph':g,'dsl':dsl(g)} for g in gs]}
    return {'assets':results,'dsl_docs':docs()}

