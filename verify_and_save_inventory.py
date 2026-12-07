import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
def run():
 paths=['/Game/Blueprints/Structs/ST_InventoryItem','/Game/Blueprints/Items/BP_ItemBase','/Game/Blueprints/Items/BP_Battery','/Game/Blueprints/Items/BP_Medkit','/Game/Blueprints/Items/BP_Keycard_Base','/Game/Blueprints/Components/BPC_Inventory','/Game/UI/WBP_InventorySlot','/Game/UI/WBP_Inventory','/Game/Blueprints/Characters/BP_Player','/Game/Blueprints/Doors/BP_Door']
 compiled=[]
 for p in paths:
  if '/Structs/' in p:continue
  bp={'refPath':p+'.'+p.rsplit('/',1)[1]}
  execute_tool(B+'compile_blueprint',json.dumps({'blueprint':bp}));compiled.append(p)
 saved=execute_tool(A+'save_assets',json.dumps({'asset_paths':paths}))['returnValue']
 remaining={}
 for p in ['/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory','/Game/Blueprints/Characters/BP_Player.BP_Player']:
  gs=execute_tool(B+'list_graphs',json.dumps({'blueprint':{'refPath':p}}))['returnValue']
  remaining[p]=[g['refPath'].split(':')[-1] for g in gs if 'InventoryTest' in g['refPath']]
 return {'compiled':compiled,'saved':saved,'temporary_test_graphs_remaining':remaining}
