import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 jobs={'player_sprint':'/Game/Blueprints/Characters/BP_Player.BP_Player:StartSprint','player_stop_sprint':'/Game/Blueprints/Characters/BP_Player.BP_Player:StopSprint','player_initialize':'/Game/Blueprints/Characters/BP_Player.BP_Player:InitializeInventorySystems','drop':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:DropItem','pickup':'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase:PickupItem','item_events':'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase:EventGraph','drop_ui':'/Game/UI/WBP_Inventory.WBP_Inventory:DropSelectedItem','inventory_events':'/Game/UI/WBP_Inventory.WBP_Inventory:EventGraph'}
 return {k:execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':p}}))['returnValue'] for k,p in jobs.items()}

