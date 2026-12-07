import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def info(n):return c('get_node_infos',{'nodes':[n]})[0]
def nodes(g):return c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
def pin(n,d,name):return next(p['pin_id'] for p in n[d+'_pins'] if p['name']==name)
def link(a,b):c('connect_pins',{'output_pin':a,'input_pin':b})
def make(g,t,x,y):return info(c('create_node',{'graph':g,'type_id':t,'pos':{'x':x,'y':y}}))
def run():
 bp={'refPath':'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD'};g={'refPath':bp['refPath']+':BuildGameOver'};ns=nodes(g)
 if not any('K2Node_AddDelegate' in n['node']['refPath'] for n in ns):
  tail=next(n for n in ns if n['type_id'].endswith('SetGameOverBuilt'));bind=make(g,'Button|Event|BindEventtoOnClicked',8500,1000);delegate=make(g,'EventDispatchers|CreateEvent',8200,1200);getter=make(g,'Variables|Default|GetGameOverRetryButton',8200,1400)
  link(pin(tail,'output','then'),pin(bind,'input','execute'));link(getter['output_pins'][0]['pin_id'],pin(bind,'input','self'));link(pin(delegate,'output','OutputDelegate'),pin(bind,'input','Delegate'));c('set_create_event_function',{'node':delegate['node'],'function_name':'RetryLevel'})
 g={'refPath':bp['refPath']+':UpdateHealth'};ns=nodes(g)
 if not any(n['type_id'].endswith('|EvaluateGameOver') for n in ns):
  tail=next(n for n in ns if n['type_id'].endswith('SetPreviousHealth'));call=make(g,'CallFunction|EvaluateGameOver',7000,500);link(pin(tail,'output','then'),pin(call,'input','execute'))
 c('compile_blueprint',{'blueprint':bp});return {'death_notification_connected':True,'retry_button_bound':True}
