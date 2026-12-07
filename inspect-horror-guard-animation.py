import json
O='editor_toolset.toolsets.object.ObjectTools.'
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 out={}
 for p in ['/Game/Animations/Animations/LookAtPOI/M_LookAtPOI_test_patrol_walk_01','/Game/Animations/Animations/LookAtPOI/LookAtPOI_test_patrol_idle_loop_V2','/Game/Animations/Animations/Idle/M_Relaxed_Stand_Turn_090_R']:
  ref={'refPath':p+'.'+p.rsplit('/',1)[1]}
  out[p]=execute_tool(O+'get_properties',json.dumps({'instance':ref,'properties':['skeleton','sequenceLength']}))['returnValue']
 for n in ['EventGraph','RequestSearchPoint','CompleteSearchSweep']:
  p='/Game/Blueprints/AI/Tasks/BTT_SearchArea.BTT_SearchArea:'+n
  out[n]=execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':p}}))['returnValue']
 return out

