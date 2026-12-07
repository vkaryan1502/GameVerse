import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def o(n,a):return execute_tool(O+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 vals={'PatrolSpeed':220.0,'InvestigateSpeed':260.0,'ChaseSpeed':520.0,'SearchSpeed':210.0,'SuspiciousThreshold':25.0,'DetectedThreshold':85.0,'DetectionReleaseThreshold':50.0,'CloseDetectionSpeed':180.0,'MediumDetectionSpeed':100.0,'FarDetectionSpeed':55.0,'SearchRadius':850.0,'SearchPointCount':4,'SearchDuration':26.0,'SearchMinPointSpacing':180.0,'InspectionDuration':2.0,'InspectionSweepAngle':55.0,'NoiseMemoryDuration':10.0}
 for n in ['SearchSpeed','SearchMinPointSpacing','InspectionDuration','InspectionSweepAngle']:
  c('set_variable_instance_editable',{'blueprint':bp,'variable_name':n,'instance_editable':True})
 c('compile_blueprint',{'blueprint':bp})
 result={'class_tuning':o('set_properties',{'instance':bp,'values':json.dumps(vals)}),'placed_guard_tuning':o('set_properties',{'instance':{'refPath':'/Game/Maps/LVL_Facility.LVL_Facility:PersistentLevel.BP_Guard_C_7'},'values':json.dumps(vals)})}
 base='/Game/Blueprints/AI/BehaviourTree/BT_Guard_Stealth.BT_Guard_Stealth:'
 for name,seconds,deviation in [('BTTask_Wait_0',1.8,0.4),('BTTask_Wait_1',1.2,0.2),('BTTask_Wait_7',2.2,0.3),('BTTask_Wait_3',0.25,0),('BTTask_Wait_2',0.1,0),('BTTask_Wait_5',0.2,0)]:
  result[name]=o('set_properties',{'instance':{'refPath':base+name},'values':json.dumps({'waitTime':{'defaultValue':seconds,'key':'None'},'randomDeviation':{'defaultValue':deviation,'key':'None'}})})
 result['search_node_timeout']=o('set_properties',{'instance':{'refPath':base+'BTT_SearchArea_C_1'},'values':json.dumps({'SearchMoveTimeout':3.5})})
 result['search_class_timeout']=o('set_properties',{'instance':{'refPath':'/Game/Blueprints/AI/Tasks/BTT_SearchArea.BTT_SearchArea'},'values':json.dumps({'SearchMoveTimeout':3.5})})
 result['profile']=vals
 return result
