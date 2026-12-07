import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:EventGraph'};ns=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})});m=[n for n in ns if n['type_id']=='Input|KeyboardEvents|M'];p=next(p for p in m[0]['output_pins'] if p['name']=='Pressed');target=c('get_node_infos',{'nodes':[p['connected_pins'][0]['node']]})[0]
 return {'M_event_count':len(m),'pressed_target':target['type_id'],'passed':len(m)==1 and target['type_id'].split('|')[-1]=='ToggleLevelMap'}

