import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory:BuildDropDialog'}
 n=c('create_node',{'graph':g,'type_id':'Button|Event|BindEventtoOnClicked','pos':{'x':2000,'y':5000}})
 d=c('create_node',{'graph':g,'type_id':'EventDispatchers|CreateEvent','pos':{'x':1800,'y':5200}})
 return {'prototypes':c('get_node_infos',{'nodes':[n,d]})}
