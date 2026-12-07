import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/Blueprints/BP_ShadowEscapeGameState.BP_ShadowEscapeGameState:RefreshMission'}
 return {'nodes':[{'node':i['node'],'type':i['type_id']} for i in c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':''})})]}
