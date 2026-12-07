import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase'}
 c('add_variable',{'blueprint':bp,'name':'PickupInProgress','type_name':'bool'})
 for n,t in [('AcceptedPickupQuantity','int'),('OriginalPickupQuantity','int')]:c('add_variable',{'blueprint':bp,'graph':{'refPath':bp['refPath']+':PickupItem'},'name':n,'type_name':t})
 c('compile_blueprint',{'blueprint':bp})
 return c('find_node_types',{'graph':{'refPath':bp['refPath']+':PickupItem'},'type_id_filter':'AddItemQuantity','context_pins':[]})
