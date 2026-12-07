import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 g=c('add_function_graph',{'blueprint':bp,'graph_name':'PrepareGuardTeardownTest'})
 code='''(fn PrepareGuardTeardownTest ()
 (bind weapon (Game|SpawnActorfromClass :Class "/Game/Blueprints/BP_Sword.BP_Sword_C" :SpawnTransform (Math|Transform|MakeTransform :Location (Transformation|GetActorLocation)) :CollisionHandlingOverride "AlwaysSpawn"))
 (Variables|Default|SetCurrentWeapon weapon))'''
 c('write_graph_dsl',{'graph':g,'code':code});c('compile_blueprint',{'blueprint':bp})
 return {'temporary_teardown_fixture':True}
