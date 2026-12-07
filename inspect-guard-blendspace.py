import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 p='/Game/Animations/ABP_Guard.ABP_Guard:AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_2.Walk / Run.AnimGraphNode_BlendSpacePlayer_0'
 return {'node':execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':['node']}))['returnValue']}
