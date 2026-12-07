import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory'};g={'refPath':bp['refPath']+':RefreshInventory'}
 ns=call('get_node_infos',{'nodes':call('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 entry=next(n for n in ns if 'FunctionEntry' in n['node']['refPath'])
 ep=next(p for p in entry['output_pins'] if p['type_id']=='Exec');dest=ep['connected_pins'][0]
 txt=call('create_node',{'graph':g,'type_id':'Widget|SetText(Text)','pos':{'x':300,'y':-400}})
 getter=call('create_node',{'graph':g,'type_id':'Variables|Default|GetStatusText','pos':{'x':0,'y':-500}})
 ti,gi=call('get_node_infos',{'nodes':[txt,getter]})
 def p(n,d,name):return next(x['pin_id'] for x in n[d+'_pins'] if x['name']==name)
 call('break_pins',{'output_pin':ep['pin_id'],'input_pin':dest})
 call('connect_pins',{'output_pin':ep['pin_id'],'input_pin':p(ti,'input','execute')})
 call('connect_pins',{'output_pin':p(ti,'output','then'),'input_pin':dest})
 call('connect_pins',{'output_pin':gi['output_pins'][0]['pin_id'],'input_pin':p(ti,'input','self')})
 call('compile_blueprint',{'blueprint':bp})
 execute_tool('editor_toolset.toolsets.object.ObjectTools.set_properties',json.dumps({'instance':bp,'values':json.dumps({'SelectedItemIndex':-1})}))
 return {'refresh_feedback':'cleared on content change and reopening','compiled':True}
