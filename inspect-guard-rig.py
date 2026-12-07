import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 paths=['/Game/Animations/BS_Idle_Walk_Run.BS_Idle_Walk_Run','/Game/Animations/ABP_Guard.ABP_Guard:AnimGraph.AnimGraphNode_ControlRig_0']
 return {p:execute_tool(O+'list_properties',json.dumps({'instance':{'refPath':p}}))['returnValue'] for p in paths}
