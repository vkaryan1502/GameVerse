import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 p={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'}
 inv={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}
 g={'refPath':p['refPath']+':InitializeInventorySystems'}
 removed=[]
 for n in c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':''})}):
  values=[x['value'] for x in n['input_pins']]
  if any('hud-editor-probe.py' in v or 'apply-hud-dialog-icon-editor.py' in v or v=='RunHUDDialogPreview' for v in values):
   c('delete_node',{'node':n['node']});removed.append(n['node']['refPath'])
 for f in ['RunHUDDialogPreview','SpawnHUDTestActor','SetHUDTestVitals','InitializeGameplayHUD']:c('remove_function_graph',{'blueprint':p,'graph_name':f})
 c('remove_function_graph',{'blueprint':inv,'graph_name':'ResetHUDTestInventory'})
 c('write_graph_dsl',{'graph':g,'code':'(fn InitializeInventorySystems ()\n (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "DrainFlashlight" :Time 1.0 :bLooping true)\n (Variables|Default|SetLastSurvivalUpdate (Utilities|Time|GetGameTimeinSeconds))\n (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "UpdateSurvivalSystems" :Time 0.1 :bLooping true)\n (bind session (Utilities|Casting|CastToBP_ShadowEscapeGameState (Game|GetGameState)))\n (Class|BPShadowEscapeGameState|StartSession :self session))'})
 assets=['/Game/Blueprints/Components/BPC_Inventory','/Game/Blueprints/Components/BPC_Stamina','/Game/Blueprints/BP_ShadowEscapeGameState','/Game/Blueprints/Characters/BP_Player','/Game/Blueprints/Items/BP_ItemBase','/Game/Blueprints/Items/BP_Battery','/Game/Blueprints/Items/BP_Ammo','/Game/Blueprints/Items/BP_Medkit','/Game/Blueprints/Items/BP_Keycard_Base','/Game/UI/WBP_Inventory','/Game/UI/WBP_GameplayHUD','/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode']
 for path in assets:c('compile_blueprint',{'blueprint':{'refPath':path+'.'+path.rsplit('/',1)[1]}})
 # Verify real class and existing player-component capacity configuration survived compilation.
 defaults={}
 for path,names in [('/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory',['BatteryCapacity','AmmunitionCapacity','MedkitCapacity']),('/Game/Blueprints/Characters/BP_Player.BP_Player_C:BPC_Inventory_GEN_VARIABLE',['BatteryCapacity','AmmunitionCapacity','MedkitCapacity']),('/Game/Blueprints/Items/BP_Medkit.BP_Medkit',['ItemData'])]:
  defaults[path]=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':path},'properties':names}))['returnValue']
 # Audit only the active initialization execution chain for editor-only diagnostic hooks.
 nodes=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':''})})
 by={n['node']['refPath']:n for n in nodes};entry=next(n for n in nodes if 'K2Node_FunctionEntry_' in n['node']['refPath'])
 queue=[entry];seen=set();active=[]
 while queue:
  n=queue.pop(0);path=n['node']['refPath']
  if path in seen:continue
  seen.add(path);active.append(n['type_id'])
  for pin in n['output_pins']:
   if pin['type_id']=='Exec':
    for target in pin['connected_pins']:queue.append(by[target['node']['refPath']])
 if any('ExecuteConsoleCommand' in t for t in active):raise RuntimeError('Temporary editor command remains in live initialization')
 saved=execute_tool(A+'save_assets',json.dumps({'asset_paths':assets}))['returnValue']
 return {'compiled':assets,'saved':saved,'removed_test_functions':5,'removed_diagnostic_nodes':removed,'active_initialization':active,'defaults':defaults}
