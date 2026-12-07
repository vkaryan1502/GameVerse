import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 paths=json.loads("[\"/Game/Blueprints/AI/BP_Guard\",\"/Game/Blueprints/AI/Controller/BP_GuardAIController\",\"/Game/Blueprints/AI/Services/BTS_UpdateDetection\",\"/Game/Blueprints/AI/Services/BTService_BlackboardUpdate\",\"/Game/Blueprints/AI/Services/BTService_BlackboardUpdate_Stealth\",\"/Game/Blueprints/AI/Tasks/BTT_StartSearch\",\"/Game/Blueprints/AI/Tasks/BTT_SearchArea\",\"/Game/Blueprints/AI/Tasks/BTT_NextSearchPoint\",\"/Game/Blueprints/AI/Tasks/BTT_GenerateSearchPoints\",\"/Game/Blueprints/AI/Tasks/BTT_FindNextPatrolPoint\",\"/Game/Blueprints/AI/Tasks/BTT_EndInvestigation\",\"/Game/Blueprints/AI/Tasks/BTT_ClearNoise\",\"/Game/Blueprints/AI/Tasks/BTT_ClearLastKnownLocation\",\"/Game/Blueprints/AI/Tasks/BTT_CheckSearchFinished\",\"/Game/Blueprints/AI/Tasks/BTT_Attack\",\"/Game/Blueprints/AI/CustomeDecorator/BTD_PlayerDetected\",\"/Game/Blueprints/AI/CustomeDecorator/BTD_IsSuspicious\",\"/Game/Blueprints/AI/CustomeDecorator/BTD_HasMoreSearchPoints\",\"/Game/Blueprints/AI/CustomeDecorator/BTD_CanHearNoise\"]")
 out={}
 for p in paths:
  bp={'refPath':p+'.'+p.rsplit('/',1)[1]};vs=call('list_variables',{'blueprint':bp});gs=call('list_graphs',{'blueprint':bp})
  out[p]={'variables':vs,'parent':call('get_parent',{'blueprint':bp}),'defaults':execute_tool(O+'get_properties',json.dumps({'instance':bp,'properties':vs}))['returnValue'] if vs else '{}','graphs':gs}
 return {'assets':out}

