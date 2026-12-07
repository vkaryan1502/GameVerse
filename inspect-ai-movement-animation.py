import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 p={'refPath':'/Game/Blueprints/AI/BP_Guard.Default__BP_Guard_C:CharMoveComp'}
 d=json.loads(execute_tool(O+'list_properties',json.dumps({'instance':p}))['returnValue'])
 names=[k for k in d if any(s in k.lower() for s in ['accel','navmovement','request'])]
 return {'settings':execute_tool(O+'get_properties',json.dumps({'instance':p,'properties':names}))['returnValue']}
