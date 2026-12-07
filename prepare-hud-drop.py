import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'};g={'refPath':bp['refPath']+':DropItemQuantity'}
 c('add_variable',{'blueprint':bp,'name':'DropInProgress','type_name':'bool'})
 c('add_object_variable',{'blueprint':bp,'graph':g,'name':'DropIgnoredActors','object_class':{'refPath':'/Script/Engine.Actor'},'container_type':'ARRAY'})
 c('add_variable',{'blueprint':bp,'graph':g,'name':'DropCandidate','type_name':'Vector'})
 c('compile_blueprint',{'blueprint':bp})
 return {'prepared':True}
