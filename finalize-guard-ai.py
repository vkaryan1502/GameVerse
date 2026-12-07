import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 guard={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 for n in ['SpawnGuardAITestActor','SetGuardAITestValue']:c('remove_function_graph',{'blueprint':guard,'graph_name':n})
 categories={'Vision':['MaxDetection','CloseRange','MediumRange','FarRange','InstantDetectionRange','SuspiciousThreshold','DetectedThreshold','DetectionReleaseThreshold','CloseDetectionSpeed','MediumDetectionSpeed','FarDetectionSpeed','DetectionDecreaseSpeed','VisionDotThreshold','CrouchVisibilityMultiplier','MovingVisibilityMultiplier','PeripheralVisibilityMultiplier'],'Combat':['MeleeRange','AttackFacingDot','AttackDamage','AttackWindup','AttackRecovery','AttackCooldown','UseTimedAttackFallback'],'Movement':['PatrolSpeed','InvestigateSpeed','ChaseSpeed'],'Search':['SearchRadius','SearchPointCount','SearchDuration'],'Hearing':['NoiseMinimumStrength','NoiseRefreshInterval','NoiseLocationTolerance','NoiseMemoryDuration'],'Debug':['DebugAI']}
 for category,ns in categories.items():
  for n in ns:
   c('set_variable_category',{'blueprint':guard,'variable_name':n,'category':'Stealth AI|'+category})
   c('set_variable_instance_editable',{'blueprint':guard,'variable_name':n,'instance_editable':True})
 c('set_variable_instance_editable',{'blueprint':guard,'variable_name':'AIState','instance_editable':False})
 c('set_variable_category',{'blueprint':guard,'variable_name':'AIState','category':'Stealth AI|Runtime'})
 paths=['/Game/Blueprints/AI/BP_Guard','/Game/Blueprints/AI/Controller/BP_GuardAIController','/Game/Blueprints/AI/Services/BTService_BlackboardUpdate_Stealth','/Game/Blueprints/AI/Tasks/BTT_Attack','/Game/Blueprints/AI/Tasks/BTT_ClearNoise','/Game/Blueprints/AI/Tasks/BTT_SearchArea','/Game/Blueprints/AI/Tasks/BTT_NextSearchPoint','/Game/Blueprints/AI/Tasks/BTT_EndInvestigation','/Game/Blueprints/AI/Tasks/BTT_FindNextPatrolPoint','/Game/Animations/ABP_Guard','/Game/Blueprints/BP_Sword']
 compiled=[]
 for p in paths:
  c('compile_blueprint',{'blueprint':{'refPath':p+'.'+p.rsplit('/',1)[1]}});compiled.append(p)
 saved=paths+['/Game/Blueprints/AI/BehaviourTree/BT_Guard_Stealth','/Game/Blueprints/AI/Blackboard/BB_Guard']
 result=execute_tool(A+'save_assets',json.dumps({'asset_paths':saved}))['returnValue']
 graphs=c('list_graphs',{'blueprint':guard})
 return {'compiled':compiled,'saved_assets':saved,'save_result':result,'temporary_graphs_remaining':[g for g in graphs if 'Test' in g['refPath']],'guard_graphs':graphs,'guard_variables':c('list_variables',{'blueprint':guard}),'search_node_timeout':execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':'/Game/Blueprints/AI/BehaviourTree/BT_Guard_Stealth.BT_Guard_Stealth:BTT_SearchArea_C_1'},'properties':['SearchMoveTimeout']}))['returnValue']}
