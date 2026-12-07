import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 return {n:c('read_graph_dsl',{'graph':{'refPath':p}}) for n,p in {'controller':'/Game/ThirdPerson/Blueprints/BP_ThirdPersonPlayerController.BP_ThirdPersonPlayerController:EventGraph','mode':'/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode:EventGraph'}.items()}
