import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/Tasks/BTT_SearchArea.BTT_SearchArea'}
 for n,t in [('SearchPollAccumulator','float'),('SearchMoveStartedAt','float'),('SearchMoveTimeout','float'),('SearchGoal','Vector')]:c('add_variable',{'blueprint':bp,'name':n,'type_name':t})
 for n,cls in [('SearchController','/Script/AIModule.AIController'),('SearchGuard','/Game/Blueprints/AI/BP_Guard.BP_Guard_C')]:c('add_object_variable',{'blueprint':bp,'name':n,'object_class':{'refPath':cls}})
 for n in ['RequestSearchPoint','CompleteSearchSweep']:c('add_function_graph',{'blueprint':bp,'graph_name':n})
 c('compile_blueprint',{'blueprint':bp})
 return {'prepared':True}
