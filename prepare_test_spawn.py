import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'}
 g=call('add_function_graph',{'blueprint':bp,'graph_name':'SpawnInventoryTestActor'})
 call('add_function_param',{'graph':g,'param_name':'Kind','param_type':'int','input_param':True})
 call('add_object_function_param',{'graph':g,'param_name':'Actor','object_class':{'refPath':'/Script/Engine.Actor'},'input_param':False})
 code='(fn SpawnInventoryTestActor (Kind) (switch int Kind '
 for i,path in enumerate(['/Game/Blueprints/Items/BP_Battery.BP_Battery_C','/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C','/Game/Blueprints/Items/BP_Keycard_Blue.BP_Keycard_Blue_C','/Game/Blueprints/Doors/BP_Door.BP_Door_C']):
  code+='(:'+str(i)+' (bind spawned (Game|SpawnActorfromClass :Class "'+path+'" :SpawnTransform (Math|Transform|MakeTransform :Location (+ (Transformation|GetActorLocation) (Math|Vector|MakeVector :X 300.0 :Y 300.0 :Z 80.0))) :CollisionHandlingOverride "AlwaysSpawn")) (return spawned)) '
 code+='(:Default (return))))'
 call('write_graph_dsl',{'graph':g,'code':code})
 return {'spawn_fixture':'compiled'}
