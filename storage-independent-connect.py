import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def info(n):return c('get_node_infos',{'nodes':[n]})[0]
def pin(n,d,name):return next(p['pin_id'] for p in n[d+'_pins'] if p['name']==name)
def make(g,t,x,y):return info(c('create_node',{'graph':g,'type_id':t,'pos':{'x':x,'y':y}}))
def link(a,b):c('connect_pins',{'output_pin':a,'input_pin':b})
def run():
 bp={'refPath':'/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage'};g={'refPath':bp['refPath']+':EventGraph'};ns=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})});start=next(n for n in ns if n['type_id']=='AddEvent|EventBeginPlay');cur=start;seen=[]
 while True:
  seen.append(cur['type_id']);links=[p for p in cur['output_pins'] if p['type_id']=='Exec' and p['connected_pins']]
  if not links:break
  cur=info(links[0]['connected_pins'][0]['node'])
 if not any(s.endswith('|InitializeStorage') for s in seen):
  call=make(g,'CallFunction|InitializeStorage',3200,500);link(next(p['pin_id'] for p in cur['output_pins'] if p['type_id']=='Exec'),pin(call,'input','execute'))
 tick=next((n for n in ns if n['type_id'].endswith('EventTick')),None)
 if tick is None:tick=info(c('add_event',{'blueprint':bp,'event_name':'ReceiveTick','position':{'x':0,'y':2500}}))
 if not any(p['connected_pins'] for p in tick['output_pins'] if p['type_id']=='Exec'):
  call=make(g,'CallFunction|UpdateStorageMotion',400,2500);link(next(p['pin_id'] for p in tick['output_pins'] if p['type_id']=='Exec'),pin(call,'input','execute'));link(pin(tick,'output','DeltaSeconds'),pin(call,'input','DeltaSeconds'))
 c('compile_blueprint',{'blueprint':bp});return {'base_beginplay_preserved':seen,'storage_tick_connected':True}
