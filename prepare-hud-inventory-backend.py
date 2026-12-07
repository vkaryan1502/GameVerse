import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}
 st={'refPath':'/Game/Blueprints/Structs/ST_InventoryItem.ST_InventoryItem'}
 existing=[]
 for n in ['BatteryCapacity','AmmunitionCapacity','MedkitCapacity']:
  if n not in existing:c('add_variable',{'blueprint':bp,'name':n,'type_name':'int'})
  c('set_variable_instance_editable',{'blueprint':bp,'variable_name':n,'instance_editable':True})
 defs={'GetMaximumQuantity':[('Data','struct',True),('Maximum','int',False)],'GetTypeQuantity':[('Data','struct',True),('Total','int',False)],'GetRemainingCapacity':[('Data','struct',True),('Remaining','int',False)],'CanAddItem':[('Data','struct',True),('CanAdd','bool',False)],'AddItemQuantity':[('NewItem','struct',True),('Added','int',False)],'DropItemQuantity':[('Index','int',True),('Quantity','int',True),('Success','bool',False)]}
 for f,ps in defs.items():
  g=c('add_function_graph',{'blueprint':bp,'graph_name':f})
  for n,t,i in ps:
   if t=='struct':c('add_struct_function_param',{'graph':g,'param_name':n,'struct_type':st,'input_param':i})
   else:c('add_function_param',{'graph':g,'param_name':n,'param_type':t,'input_param':i})
  if f=='GetTypeQuantity':c('add_variable',{'blueprint':bp,'graph':g,'name':'TypeTotal','type_name':'int'})
 c('compile_blueprint',{'blueprint':bp})
 execute_tool(O+'set_properties',json.dumps({'instance':bp,'values':json.dumps({'BatteryCapacity':2,'AmmunitionCapacity':10,'MedkitCapacity':3})}))
 return {'prepared':True}

