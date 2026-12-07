import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 out={};bp={'refPath':'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'}
 for name,cls in [('ValidationSpawnGuard','/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C'),('ValidationSpawnWall','/Script/Engine.StaticMeshActor')]:
  g=execute_tool(B+'add_function_graph',json.dumps({'blueprint':bp,'graph_name':name}))['returnValue']
  execute_tool(B+'add_object_function_param',json.dumps({'graph':g,'param_name':'Spawned','input_param':False,'object_class':{'refPath':'/Script/Engine.Actor'}}))
  out[name]=execute_tool(B+'write_graph_dsl',json.dumps({'graph':g,'code':'(fn '+name+' () (bind a (Game|SpawnActorfromClass :Class "'+cls+'" :SpawnTransform (Transformation|GetActorTransform) :CollisionHandlingOverride "AlwaysSpawn")) (return a))'}))
 out['compile']=execute_tool(B+'compile_blueprint',json.dumps({'blueprint':bp}));return out

