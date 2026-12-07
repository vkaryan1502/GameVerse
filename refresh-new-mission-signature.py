import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/Blueprints/BP_ShadowEscapeGameState.BP_ShadowEscapeGameState:StartSession'}
 nodes=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':''})})
 for n in nodes:
  if n['type_id'].endswith('RefreshMission'):c('delete_node',{'node':n['node']})
 c('compile_blueprint',{'blueprint':{'refPath':'/Game/Blueprints/BP_ShadowEscapeGameState.BP_ShadowEscapeGameState'}})
 return {'stale_new_call_removed':True}
