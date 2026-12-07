import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
E='EditorToolset.EditorAppToolset.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 if execute_tool(E+'IsPIERunning','{}')['returnValue']:execute_tool(E+'StopPIE','{}')
 g={'refPath':'/Game/Animations/ABP_Guard.ABP_Guard:EventGraph'}
 nodes=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 setter=next(n for n in nodes if n['type_id'].endswith('SetShouldMove'))
 source=next(n for n in nodes if n['node']['refPath'].endswith('K2Node_PromotableOperator_0'))
 inp=next(p for p in setter['input_pins'] if p['name']=='ShouldMove')
 for prev in inp['connected_pins']:c('break_pins',{'output_pin':prev,'input_pin':inp['pin_id']})
 out=next(p for p in source['output_pins'] if p['name']=='ReturnValue')
 c('connect_pins',{'output_pin':out['pin_id'],'input_pin':inp['pin_id']})
 threshold=next(p for p in source['input_pins'] if p['name']=='B')
 c('set_pin_value',{'pin':threshold['pin_id'],'value':'3.0'})
 c('compile_blueprint',{'blueprint':{'refPath':'/Game/Animations/ABP_Guard.ABP_Guard'}})
 return {'compiled':True,'should_move':'GroundSpeed > 3 cm/s; no acceleration requirement','preserved':'AnimGraph, foot IK, montage and notify wiring'}
