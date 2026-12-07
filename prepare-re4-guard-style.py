import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 current=c('list_variables',{'blueprint':bp})
 for n,t in [('IsInspecting','bool'),('InspectionStartedAt','float'),('InspectionBaseYaw','float'),('InspectionDuration','float'),('InspectionSweepAngle','float'),('SearchSpeed','float'),('SearchMinPointSpacing','float'),('CandidatePointValid','bool')]:
  if n not in current:c('add_variable',{'blueprint':bp,'name':n,'type_name':t})
 for n in ['BeginGuardInspection','RefreshGuardInspection','UpdateInspectionLook']:c('add_function_graph',{'blueprint':bp,'graph_name':n})
 task={'refPath':'/Game/Blueprints/AI/Tasks/BTT_SearchArea.BTT_SearchArea'}
 tv=c('list_variables',{'blueprint':task})
 if 'InspectingPoint' not in tv:c('add_variable',{'blueprint':task,'name':'InspectingPoint','type_name':'bool'})
 c('compile_blueprint',{'blueprint':bp});c('compile_blueprint',{'blueprint':task})
 out={}
 for f in ['FocalPoint','ForwardVector','sin(degrees)','MakeRotator']:
  out[f]=c('find_node_types',{'graph':{'refPath':bp['refPath']+':UpdateInspectionLook'},'type_id_filter':f,'context_pins':[]})
 dest='/Game/Animations/BS_Guard_AlertLocomotion'
 if not execute_tool(A+'exists',json.dumps({'path':dest}))['returnValue']:
  out['new_guard_blendspace']=execute_tool(A+'duplicate',json.dumps({'path':'/Game/Animations/BS_Idle_Walk_Run','new_path':dest}))['returnValue']
 return out

