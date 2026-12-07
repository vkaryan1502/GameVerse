import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 g={'refPath':'/Game/Animations/ABP_Guard.ABP_Guard:EventGraph'}
 ns=execute_tool(B+'get_node_infos',json.dumps({'nodes':execute_tool(B+'find_nodes',json.dumps({'graph':g,'title':'','entry_points_only':False}))['returnValue']}))['returnValue']
 out={'nodes':ns}
 p='/Game/Animations/ABP_Guard.ABP_Guard:AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_2.Walk / Run.AnimGraphNode_BlendSpacePlayer_0'
 out['blend_node_props']=execute_tool(O+'list_properties',json.dumps({'instance':{'refPath':p}}))['returnValue']
 return out
