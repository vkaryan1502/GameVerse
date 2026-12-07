import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD'}
 return {'class':execute_tool(O+'get_class',json.dumps({'instance':bp})),'vars':c('list_variables',{'blueprint':bp}),'graphs':c('list_graphs',{'blueprint':bp})}
