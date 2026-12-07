import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 inv={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}
 hud={'refPath':'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD'}
 c('add_event_dispatcher',{'blueprint':inv,'name':'OnInventoryFeedback'})
 c('add_function_graph',{'blueprint':inv,'graph_name':'PublishFeedback'})
 c('write_graph_dsl',{'graph':{'refPath':inv['refPath']+':PublishFeedback'},'code':'(fn PublishFeedback () (Default|CallOnInventoryFeedback))'})
 for f in ['ShowInventoryFeedback','ClearInventoryFeedback']:c('add_function_graph',{'blueprint':hud,'graph_name':f})
 c('add_object_variable',{'blueprint':hud,'name':'NotificationText','object_class':{'refPath':'/Script/UMG.TextBlock'}})
 c('compile_blueprint',{'blueprint':hud})
 # Change only the authored Drop button caption, without rebuilding the inventory UI.
 g={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory:BuildInventoryUI'}
 count=0
 for n in c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':''})}):
  for p in n['input_pins']:
   if 'DROP STACK' in p['value']:c('set_pin_value',{'pin':p['pin_id'],'value':'DROP...'});count+=1
 c('compile_blueprint',{'blueprint':{'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory'}})
 return {'feedback_prepared':True,'captions_changed':count}
