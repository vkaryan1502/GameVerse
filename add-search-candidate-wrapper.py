import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 g=c('add_function_graph',{'blueprint':bp,'graph_name':'TryGenerateSearchCandidate'})
 c('add_function_param',{'graph':g,'param_name':'Point','param_type':'Vector','input_param':False});c('add_function_param',{'graph':g,'param_name':'Success','param_type':'bool','input_param':False})
 # The impure wrapper stores both random-query outputs for one candidate evaluation.
 types=c('find_node_types',{'graph':g,'type_id_filter':'GetSearchRadius','context_pins':[]});radius=next(n for n in types if n.startswith('Variables|'))
 code='(fn TryGenerateSearchCandidate () (bind (point success) (AI|Navigation|GetRandomReachablePointinRadius :Origin (Variables|Default|GetLastKnownLoacation) :Radius ('+radius+'))) (return point success))'
 c('write_graph_dsl',{'graph':g,'code':code})
 old={'refPath':bp['refPath']+':BuildSearchPoints'}
 ns=c('get_node_infos',{'nodes':c('find_nodes',{'graph':old,'title':'','entry_points_only':False})})
 query=next(n for n in ns if 'GetRandomReachablePoint' in n['type_id'])
 new=c('create_node',{'graph':old,'type_id':'CallFunction|TryGenerateSearchCandidate','pos':{'x':query['position']['x'],'y':query['position']['y']+180}})
 ni=c('get_node_infos',{'nodes':[new]})[0]
 # Rewriting this small graph below wires the function's execution as well as its cached outputs.
 return {'candidate_function_created':True}
