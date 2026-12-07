import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 g=c('add_function_graph',{'blueprint':bp,'graph_name':'SpawnGuardAITestActor'})
 for n,t in [('Kind','int'),('Location','Vector')]:c('add_function_param',{'graph':g,'param_name':n,'param_type':t,'input_param':True})
 c('add_object_function_param',{'graph':g,'param_name':'Actor','object_class':{'refPath':'/Script/Engine.Actor'},'input_param':False})
 code='(fn SpawnGuardAITestActor (Kind Location) (switch int Kind '
 for i,path in enumerate(['/Game/Blueprints/AI/BP_Guard.BP_Guard_C','/Script/Engine.StaticMeshActor','/Script/Engine.TargetPoint']):
  code+='(:'+str(i)+' (bind spawned (Game|SpawnActorfromClass :Class "'+path+'" :SpawnTransform (Math|Transform|MakeTransform :Location Location) :CollisionHandlingOverride "AlwaysSpawn")) (return spawned)) '
 code+='(:Default (return))))'
 c('write_graph_dsl',{'graph':g,'code':code})
 c('compile_blueprint',{'blueprint':bp})
 return {'temporary_factory_added':True}
