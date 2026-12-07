import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage'};g={'refPath':bp['refPath']+':EventGraph'};ns=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})});start=next(n for n in ns if n['type_id']=='AddEvent|EventBeginPlay');init=next(n for n in ns if n['type_id'].endswith('|InitializeStorage'));ep=next(p for p in start['output_pins'] if p['type_id']=='Exec')
 for p in ep['connected_pins']:c('break_pins',{'output_pin':ep['pin_id'],'input_pin':p})
 c('connect_pins',{'output_pin':ep['pin_id'],'input_pin':next(p['pin_id'] for p in init['input_pins'] if p['type_id']=='Exec')});c('compile_blueprint',{'blueprint':bp});return {'storage_initialization_only':True}
