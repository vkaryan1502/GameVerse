import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 g={'refPath':'/Game/Animations/Notifies/BP_AN_FootstepContact.BP_AN_FootstepContact:Received_Notify'}
 code='''(fn Received_Notify (MeshComp Animation EventReference)
 (bind player (Utilities|Casting|CastToBP_Player (Components|GetOwner MeshComp)))
 (Class|BPPlayer|FootstepContact :self player)
 (return true))'''
 execute_tool(B+'write_graph_dsl',json.dumps({'graph':g,'code':code}))
 return execute_tool(B+'read_graph_dsl',json.dumps({'graph':g}))['returnValue']
