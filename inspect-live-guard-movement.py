import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 p={'refPath':'/Game/Maps/UEDPIE_0_LVL_Facility.LVL_Facility:PersistentLevel.BP_Guard_C_7.CharMoveComp'}
 d=json.loads(execute_tool(O+'list_properties',json.dumps({'instance':p}))['returnValue'])
 names=[k for k in d if any(s in k.lower() for s in ['velocity','accel','navmovement','rotationrate'])]
 return {'fields':names,'values':execute_tool(O+'get_properties',json.dumps({'instance':p,'properties':names}))['returnValue']}
