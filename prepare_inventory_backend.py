import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a): return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}
 for f,params in {'RemoveItem':[('Index','int',True),('Quantity','int',True),('Success','bool',False)],'GetItemQuantity':[('ItemID','name',True),('Quantity','int',False)]}.items():
  g={'refPath':bp['refPath']+':'+f}
  for n,t,i in params:call('add_function_param',{'graph':g,'param_name':n,'param_type':t,'input_param':i})
 call('add_struct_function_param',{'graph':{'refPath':bp['refPath']+':GetInventory'},'param_name':'Items','struct_type':{'refPath':'/Game/Blueprints/Structs/ST_InventoryItem.ST_InventoryItem'},'input_param':False,'container_type':'ARRAY'})
 g={'refPath':bp['refPath']+':GetItemQuantity'}
 call('add_variable',{'blueprint':bp,'graph':g,'name':'TotalQuantity','type_name':'int'})
 call('compile_blueprint',{'blueprint':bp})
 return call('find_node_types',{'graph':g,'type_id_filter':'TotalQuantity','context_pins':[]})
