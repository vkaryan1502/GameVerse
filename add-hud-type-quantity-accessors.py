import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}
 for name,enum in [('GetBatteryQuantity','NewEnumerator1'),('GetAmmunitionQuantity','NewEnumerator6'),('GetMedkitQuantity','NewEnumerator2')]:
  g=c('add_function_graph',{'blueprint':bp,'graph_name':name})
  c('add_function_param',{'graph':g,'param_name':'Quantity','param_type':'int','input_param':False})
  code='(fn '+name+' () (bind total (CallFunction|GetTypeQuantity :Data (Utilities|Struct|MakeSTInventoryItem "" "" "'+enum+'" 0 true "" false 0.0 ""))) (return total))'
  c('write_graph_dsl',{'graph':g,'code':code})
 return {'type_quantity_accessors':'compiled'}
