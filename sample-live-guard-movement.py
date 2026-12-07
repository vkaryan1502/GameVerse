import json
O='editor_toolset.toolsets.object.ObjectTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
def run():
 p='/Game/Maps/UEDPIE_0_LVL_Facility.LVL_Facility:PersistentLevel.BP_Guard_C_7'
 return {'movement':json.loads(execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p+'.CharMoveComp'},'properties':['velocity','maxWalkSpeed']}))['returnValue']),'state':json.loads(execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':['AIState']}))['returnValue']),'transform':execute_tool(A+'get_actor_transform',json.dumps({'actor':{'refPath':p}}))['returnValue']}
