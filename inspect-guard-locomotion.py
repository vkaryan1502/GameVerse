import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Animations/ABP_Guard.ABP_Guard'}
 gs=c('list_graphs',{'blueprint':bp});out={'graphs':gs,'events':c('read_graph_dsl',{'graph':{'refPath':bp['refPath']+':EventGraph'}})}
 for g in gs:
  if 'AnimGraph' in g['refPath']:
   out[g['refPath']]=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 return out
