import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 paths=['/Game/Blueprints/AI/BP_Guard.BP_Guard:EventGraph','/Game/Blueprints/AI/Controller/BP_GuardAIController.BP_GuardAIController:EventGraph','/Game/Blueprints/AI/Controller/BP_GuardAIController.BP_GuardAIController:HandleSight','/Game/Blueprints/AI/Services/BTS_UpdateDetection.BTS_UpdateDetection:EventGraph','/Game/Blueprints/AI/Tasks/BTT_Attack.BTT_Attack:EventGraph']
 out={}
 for p in paths:
  ns=c('find_nodes',{'graph':{'refPath':p},'title':'','entry_points_only':False})
  out[p]=c('get_node_infos',{'nodes':ns})
 return out
