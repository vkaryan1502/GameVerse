import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 out={}
 for n in ['EventGraph','RequestSearchPoint','CompleteSearchSweep']:
  out[n]=execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':'/Game/Blueprints/AI/Tasks/BTT_SearchArea.BTT_SearchArea:'+n}}))['returnValue']
 return out
