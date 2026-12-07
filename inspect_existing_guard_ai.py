import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def read(g):
 try:return {'path':g['refPath'],'dsl':call('read_graph_dsl',{'graph':g})}
 except Exception as e:return {'path':g['refPath'],'read_error':str(e),'nodes':call('get_node_infos',{'nodes':call('find_nodes',{'graph':g,'title':'','entry_points_only':False})})}
def run():
 paths=['/Game/Blueprints/AI/BP_Guard','/Game/Blueprints/AI/Controller/BP_GuardAIController','/Game/Blueprints/AI/Services/BTS_UpdateDetection','/Game/Blueprints/AI/Services/BTService_BlackboardUpdate','/Game/Blueprints/AI/Services/BTService_BlackboardUpdate_Stealth']
 paths+=['/Game/Blueprints/AI/Tasks/'+n for n in ['BTT_StartSearch','BTT_SearchArea','BTT_NextSearchPoint','BTT_GenerateSearchPoints','BTT_FindNextPatrolPoint','BTT_EndInvestigation','BTT_ClearNoise','BTT_ClearLastKnownLocation','BTT_CheckSearchFinished','BTT_Attack']]
 paths+=['/Game/Blueprints/AI/CustomeDecorator/'+n for n in ['BTD_PlayerDetected','BTD_IsSuspicious','BTD_HasMoreSearchPoints','BTD_CanHearNoise']]
 out={}
 for p in paths:
  bp={'refPath':p+'.'+p.rsplit('/',1)[1]};vs=call('list_variables',{'blueprint':bp});gs=call('list_graphs',{'blueprint':bp})
  out[p]={'variables':vs,'parent':call('get_parent',{'blueprint':bp}),'defaults':execute_tool(O+'get_properties',json.dumps({'instance':bp,'properties':vs}))['returnValue'] if vs else '{}','graphs':[read(g) for g in gs]}
 return {'assets':out}

