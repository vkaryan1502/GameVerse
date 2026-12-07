import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def pin(n,side,name):return next(p['pin_id'] for p in n[side+'_pins'] if p['name']==name)
def run():
 bp={'refPath':'/Game/Blueprints/Doors/BP_Door.BP_Door'};g={'refPath':bp['refPath']+':UpdateDoorPrompt'}
 ns=call('get_node_infos',{'nodes':call('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 entry=next(n for n in ns if 'FunctionEntry' in n['node']['refPath'])
 first=next(p for p in entry['output_pins'] if p['type_id']=='Exec');target=first['connected_pins'][0]
 valid=call('create_node',{'graph':g,'type_id':'Utilities|IsValid','pos':{'x':320,'y':-300}})
 getter=call('create_node',{'graph':g,'type_id':'Variables|Default|GetCurrentPlayer','pos':{'x':0,'y':-450}})
 vi,gi=call('get_node_infos',{'nodes':[valid,getter]})
 call('break_pins',{'output_pin':first['pin_id'],'input_pin':target})
 call('connect_pins',{'output_pin':first['pin_id'],'input_pin':next(p['pin_id'] for p in vi['input_pins'] if p['type_id']=='Exec')})
 call('connect_pins',{'output_pin':gi['output_pins'][0]['pin_id'],'input_pin':next(p['pin_id'] for p in vi['input_pins'] if p['type_id']!='Exec')})
 call('connect_pins',{'output_pin':pin(vi,'output','Is Valid'),'input_pin':target})
 call('compile_blueprint',{'blueprint':bp})
 return {'door_prompt':'existing flow guarded against missing CurrentPlayer','compiled':True}
