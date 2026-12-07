import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 g=execute_tool(B+'add_function_graph',json.dumps({'blueprint':bp,'graph_name':'HasLivingPlayer'}))['returnValue']
 execute_tool(B+'add_function_param',json.dumps({'graph':g,'param_name':'Alive','param_type':'bool','input_param':False}))
 return {'added':'HasLivingPlayer'}
