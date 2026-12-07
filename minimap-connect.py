import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def nodes(g):return c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
def info(n):return c('get_node_infos',{'nodes':[n]})[0]
def pin(n,d,name):return next(p['pin_id'] for p in n[d+'_pins'] if p['name']==name)
def make(g,t,x,y):return info(c('create_node',{'graph':g,'type_id':t,'pos':{'x':x,'y':y}}))
def connect(a,b):c('connect_pins',{'output_pin':a,'input_pin':b})
def run():
 h={'refPath':'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD'};p={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'}
 g={'refPath':h['refPath']+':BuildHUD'};ns=nodes(g)
 if not any(n['type_id']=='CallFunction|BuildFacilityMap' for n in ns):
  end=next(n for n in ns if n['type_id']=='Widget|SetVisibility');call=make(g,'CallFunction|BuildFacilityMap',8000,2000);connect(pin(end,'output','then'),pin(call,'input','execute'))
 g={'refPath':h['refPath']+':EventGraph'};ns=nodes(g);tick=next(n for n in ns if n['type_id'].endswith('EventTick'))
 if not any(n['type_id']=='CallFunction|UpdateFacilityMap' for n in ns):
  call=make(g,'CallFunction|UpdateFacilityMap',600,800);connect(next(p['pin_id'] for p in tick['output_pins'] if p['type_id']=='Exec'),pin(call,'input','execute'))
 g={'refPath':p['refPath']+':EventGraph'};ns=nodes(g)
 if not any(n['type_id']=='Input|KeyboardEvents|M' for n in ns):
  event=make(g,'Input|KeyboardEvents|M',-2600,2500);call=make(g,'CallFunction|ToggleLevelMap',-2200,2500);connect(pin(event,'output','Pressed'),pin(call,'input','execute'))
 c('compile_blueprint',{'blueprint':h});c('compile_blueprint',{'blueprint':p})
 return {'connected':True,'existing_nodes_preserved':True}
