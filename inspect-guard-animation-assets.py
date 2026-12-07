import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 out={}
 for p,props in [('/Game/Animations/BS_Idle_Walk_Run.BS_Idle_Walk_Run',['blendParameters','sampleData']),('/Game/Animations/ABP_Guard.ABP_Guard:AnimGraph.AnimGraphNode_ControlRig_0',['node'])]:
  out[p]=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':props}))['returnValue']
 return out
