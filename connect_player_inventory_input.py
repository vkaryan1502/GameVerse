import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def info(node):return call('get_node_infos',{'nodes':[node]})[0]
def pin(n,d,name):return next(p['pin_id'] for p in n[d+'_pins'] if p['name']==name)
def connect(out,inp):call('connect_pins',{'output_pin':out,'input_pin':inp})
def make(g,t,x,y):return info(call('create_node',{'graph':g,'type_id':t,'pos':{'x':x,'y':y}}))
def run():
 bp={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'};g={'refPath':bp['refPath']+':EventGraph'}
 nodes=call('get_node_infos',{'nodes':call('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 for key,fn,y in [('I','ToggleInventory',1200),('F','ToggleFlashlight',1600)]:
  e=next((n for n in nodes if n['type_id']=='Input|KeyboardEvents|'+key),None)
  if e is None:
   e=make(g,'Input|KeyboardEvents|'+key,-2600,y);c=make(g,'CallFunction|'+fn,-2200,y)
   connect(pin(e,'output','Pressed'),pin(c,'input','execute'))
 ia=next(n for n in nodes if n['type_id'].endswith('EnhancedInputActionIA_Interact'))
 triggered=next(p for p in ia['output_pins'] if p['name']=='Triggered')
 for target in triggered['connected_pins']:
  call('break_pins',{'output_pin':triggered['pin_id'],'input_pin':target})
  connect(pin(ia,'output','Started'),target)
 # Append initialization to the existing BeginPlay chain, preserving every existing node.
 start=next(n for n in nodes if n['type_id']=='AddEvent|EventBeginPlay')
 current=start;seen=[]
 while True:
  seen.append(current['type_id'])
  links=[p for p in current['output_pins'] if p['type_id']=='Exec' and p['connected_pins']]
  if not links:break
  current=info(links[0]['connected_pins'][0]['node'])
 if not any('InitializeInventorySystems' in x for x in seen):
  c=make(g,'CallFunction|InitializeInventorySystems',1200,1800)
  endpoint=next(p['pin_id'] for p in current['output_pins'] if p['type_id']=='Exec')
  connect(endpoint,pin(c,'input','execute'))
 event=info(call('add_event',{'blueprint':bp,'event_name':'ReceiveAnyDamage','position':{'x':-2600,'y':2000}}))
 if not any(p['connected_pins'] for p in event['output_pins'] if p['type_id']=='Exec'):
  c=make(g,'CallFunction|ApplyHealthDamage',-2100,2000)
  connect(next(p['pin_id'] for p in event['output_pins'] if p['type_id']=='Exec'),pin(c,'input','execute'))
  connect(pin(event,'output','Damage'),pin(c,'input','Amount'))
 # Gate interaction while the inventory owns the controls.
 ig={'refPath':bp['refPath']+':Interact'}
 ins=call('get_node_infos',{'nodes':call('find_nodes',{'graph':ig,'title':'','entry_points_only':False})})
 entry=next(n for n in ins if 'FunctionEntry' in n['node']['refPath'])
 ep=next(p for p in entry['output_pins'] if p['type_id']=='Exec')
 target=ep['connected_pins'][0]
 target_info=info(target['node'])
 if target_info['type_id']!='Utilities|FlowControl|Branch':
  branch=make(ig,'Utilities|FlowControl|Branch',-1000,-600)
  getter=make(ig,'Variables|Default|GetIsInventoryOpen',-1300,-300)
  call('break_pins',{'output_pin':ep['pin_id'],'input_pin':target})
  connect(ep['pin_id'],pin(branch,'input','execute'))
  connect(next(p['pin_id'] for p in getter['output_pins'] if p['type_id']!='Exec'),pin(branch,'input','Condition'))
  connect(pin(branch,'output','else'),target)
 for n in ins:
  if n['type_id']=='Development|PrintString':
   for p in n['input_pins']:
    if p['name'] in ['bPrintToScreen','bPrintToLog']:call('set_pin_value',{'pin':p['pin_id'],'value':'false'})
  if 'LineTrace' in n['type_id']:
   for p in n['input_pins']:
    if p['name']=='DrawDebugType':call('set_pin_value',{'pin':p['pin_id'],'value':'None'})
 call('compile_blueprint',{'blueprint':bp})
 return {'input':'I inventory, F flashlight, Interact Started','BeginPlay_preserved':seen,'damage_event':event['type_id'],'compiled':True}
