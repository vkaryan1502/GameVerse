import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}
 g=c('add_function_graph',{'blueprint':bp,'graph_name':'ResetHUDTestInventory'})
 c('write_graph_dsl',{'graph':g,'code':'(fn ResetHUDTestInventory () (Utilities|Array|Clear (Variables|Default|GetInventoryItems)) (Utilities|Array|Clear (Variables|Default|GetOwnedKeycards)) (Default|CallOnInventoryChanged))'})
 p={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'}
 g=c('add_function_graph',{'blueprint':p,'graph_name':'SetHUDTestVitals'})
 for n in ['Power','CurrentHealth']:c('add_function_param',{'graph':g,'param_name':n,'param_type':'float','input_param':True})
 c('write_graph_dsl',{'graph':g,'code':'(fn SetHUDTestVitals (Power CurrentHealth) (Variables|Default|SetFlashlightPower Power) (Variables|Default|SetHealth CurrentHealth) (Default|CallOnVitalsChanged))'})
 g=c('add_function_graph',{'blueprint':p,'graph_name':'SpawnHUDTestActor'})
 c('add_function_param',{'graph':g,'param_name':'Kind','param_type':'int','input_param':True})
 c('add_object_function_param',{'graph':g,'param_name':'Actor','object_class':{'refPath':'/Script/Engine.Actor'},'input_param':False})
 code='(fn SpawnHUDTestActor (Kind) (switch int Kind '
 for i,path in enumerate(['/Game/Blueprints/Items/BP_Battery.BP_Battery_C','/Game/Blueprints/Items/BP_Ammo.BP_Ammo_C','/Game/Blueprints/Items/BP_Medkit.BP_Medkit_C','/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C','/Game/Blueprints/Items/BP_Keycard_Blue.BP_Keycard_Blue_C','/Script/Engine.StaticMeshActor']):
  code+='(:'+str(i)+' (bind spawned (Game|SpawnActorfromClass :Class "'+path+'" :SpawnTransform (Math|Transform|MakeTransform :Location (+ (Transformation|GetActorLocation) (Math|Vector|MakeVector :X 600.0 :Y 600.0 :Z 80.0))) :CollisionHandlingOverride "AlwaysSpawn")) (return spawned)) '
 code+='(:Default (return))))'
 c('write_graph_dsl',{'graph':g,'code':code})
 return {'temporary_test_helpers':'compiled'}
