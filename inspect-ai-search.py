import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 paths={'StartSearch':'/Game/Blueprints/AI/BP_Guard.BP_Guard:StartSearch','GetNextSearchPoint':'/Game/Blueprints/AI/BP_Guard.BP_Guard:GetNextSearchPoint','MoveToNextSearchPoint':'/Game/Blueprints/AI/BP_Guard.BP_Guard:MoveToNextSearchPoint','detected':'/Game/Blueprints/AI/BP_Guard.BP_Guard:IsPlayerDetected'}
 for n in ['BTT_StartSearch','BTT_SearchArea','BTT_NextSearchPoint','BTT_EndInvestigation','BTT_ClearNoise']:
  paths[n]='/Game/Blueprints/AI/Tasks/'+n+'.'+n+':EventGraph'
 return {n:execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':p}}))['returnValue'] for n,p in paths.items()}
