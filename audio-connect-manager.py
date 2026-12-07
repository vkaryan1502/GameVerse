import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
P='/Game/Blueprints/Characters/BP_Player.BP_Player'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':P};g=c('add_function_graph',{'blueprint':bp,'graph_name':'StartGameplayAudio'})
 c('write_graph_dsl',{'graph':g,'code':'(fn StartGameplayAudio () (bind manager (Utilities|Casting|CastToBP_ShadowEscapeGameInstance (Game|GetGameInstance))) (Class|BPShadowEscapeGameInstance|StartGameplayMusic :self manager))'})
 g={'refPath':P+':EventGraph'};nodes=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 init=next(n for n in nodes if n['type_id'].endswith('|InitializeInventorySystems'));op=next(p for p in init['output_pins'] if p['type_id']=='Exec')
 if op['connected_pins']:return {'skipped':'init already connected'}
 node=c('create_node',{'graph':g,'type_id':'CallFunction|StartGameplayAudio','pos':{'x':init['position']['x']+400,'y':init['position']['y']}})
 info=c('get_node_infos',{'nodes':[node]})[0];c('connect_pins',{'output_pin':op['pin_id'],'input_pin':next(p['pin_id'] for p in info['input_pins'] if p['name']=='execute')})
 c('compile_blueprint',{'blueprint':bp});return {'gameplay_music_connected':True}
