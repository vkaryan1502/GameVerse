import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
def run():
 inv={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}
 p={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'}
 return {'defaults':execute_tool(O+'get_properties',json.dumps({'instance':inv,'properties':['BatteryCapacity','AmmunitionCapacity','MedkitCapacity']})),'components':execute_tool(A+'get_components',json.dumps({'actor':{'refPath':'/Game/Blueprints/Characters/BP_Player.Default__BP_Player_C'}}))}



