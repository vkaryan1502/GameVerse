import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def info(n):return c('get_node_infos',{'nodes':[n]})[0]
def pin(n,d,name):return next(p['pin_id'] for p in n[d+'_pins'] if p['name']==name)
def run():
 bp={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'};g={'refPath':bp['refPath']+':EventGraph'};ns=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})});event=next((n for n in ns if n['type_id']=='Input|KeyboardEvents|H'),None)
 if event is None:event=info(c('create_node',{'graph':g,'type_id':'Input|KeyboardEvents|H','pos':{'x':-2600,'y':2900}}))
 ep=next(p for p in event['output_pins'] if p['name']=='Pressed')
 if not ep['connected_pins']:
  call=info(c('create_node',{'graph':g,'type_id':'CallFunction|QuickHeal','pos':{'x':-2200,'y':2900}}));c('connect_pins',{'output_pin':ep['pin_id'],'input_pin':pin(call,'input','execute')})
 else:call=info(ep['connected_pins'][0]['node']);assert call['type_id'].split('|')[-1]=='QuickHeal'
 c('compile_blueprint',{'blueprint':bp});return {'H_pressed':'QuickHeal','preserved_existing_nodes':True}
