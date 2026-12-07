import json
O='editor_toolset.toolsets.object.ObjectTools.'
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 r={}
 for p in ['/Game/Blueprints/AI/BehaviourTree/BT_Guard_Stealth.BT_Guard_Stealth:BTComposite_Selector_2','/Game/Blueprints/AI/BehaviourTree/BT_Guard.BT_Guard:BTComposite_Selector_2']:
  r[p]=execute_tool(O+'list_properties',json.dumps({'instance':{'refPath':p}}))['returnValue']
 for p in ['/Game/Blueprints/AI/Services/BTService_BlackboardUpdate_Stealth.BTService_BlackboardUpdate_Stealth:EventGraph','/Game/Blueprints/AI/Controller/BP_GuardAIController.BP_GuardAIController:HandleHearing','/Game/Blueprints/AI/Tasks/BTT_FindNextPatrolPoint.BTT_FindNextPatrolPoint:EventGraph']:
  r[p]=execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':p}}))['returnValue']
 return r
