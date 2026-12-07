import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 execute_tool(B+'remove_function_graph',json.dumps({'blueprint':bp,'graph_name':'PrepareGuardTeardownTest'}))
 execute_tool(B+'compile_blueprint',json.dumps({'blueprint':bp}))
 saved=execute_tool(A+'save_assets',json.dumps({'asset_paths':['/Game/Blueprints/AI/BP_Guard']}))['returnValue']
 graphs=execute_tool(B+'list_graphs',json.dumps({'blueprint':bp}))['returnValue']
 return {'guard_compiled':True,'saved':saved,'graphs':graphs,'temporary_graphs_remaining':[g for g in graphs if 'Test' in g['refPath']]}
