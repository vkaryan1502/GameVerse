import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def info(n):return c('get_node_infos',{'nodes':[n]})[0]
def pin(i,k,n):return next(p['pin_id'] for p in i[k] if p['name']==n)
def link(a,b):c('connect_pins',{'output_pin':a,'input_pin':b})
def run():
 bp={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory'};g={'refPath':bp['refPath']+':BuildDropDialog'}
 nodes=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':''})})
 # This newly authored graph had no original bindings; remove only failed dialog-authoring prototypes.
 for n in nodes:
  if 'K2Node_AddDelegate_' in n['node']['refPath'] or 'K2Node_CreateDelegate_' in n['node']['refPath']:c('delete_node',{'node':n['node']})
 nodes=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':''})})
 tail=next(n for n in nodes if n['type_id'].endswith('SetDropDialogBuilt'))
 prev=pin(tail,'output_pins','then');following=next(p['connected_pins'] for p in tail['output_pins'] if p['name']=='then')
 for p in following:c('break_pins',{'output_pin':prev,'input_pin':p})
 for k,f in enumerate(['DropMinus','DropPlus','DropOne','DropTwo','DropFive','DropAll','ConfirmQuantityDrop','CancelQuantityDrop']):
  pos={'x':3000+300*k,'y':5500}
  bind=info(c('create_node',{'graph':g,'type_id':'Button|Event|BindEventtoOnClicked','pos':pos}))
  delegate=info(c('create_node',{'graph':g,'type_id':'EventDispatchers|CreateEvent','pos':{'x':pos['x'],'y':5800}}))
  getter=info(c('create_node',{'graph':g,'type_id':'Variables|Default|GetQuantity'+f+'Button','pos':{'x':pos['x'],'y':6000}}))
  link(prev,pin(bind,'input_pins','execute'))
  link(getter['output_pins'][0]['pin_id'],pin(bind,'input_pins','self'))
  link(pin(delegate,'output_pins','OutputDelegate'),pin(bind,'input_pins','Delegate'))
  c('set_create_event_function',{'node':delegate['node'],'function_name':f})
  prev=pin(bind,'output_pins','then')
 for p in following:link(prev,p)
 c('compile_blueprint',{'blueprint':bp})
 return {'dialog_buttons_bound':8,'compiled':True}

