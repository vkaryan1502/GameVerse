import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 g={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:PublishStealthState'}
 out={}
 for n in ['AI|SetFocus','AI|ClearFocus']:
  d=execute_tool(B+'get_node_type_pins',json.dumps({'graph':g,'type_id':n}))['returnValue'];out[n]=[p['name'] for p in d['input_pins']]
 out['orientation']=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':'/Game/Blueprints/AI/BP_Guard.Default__BP_Guard_C:CharMoveComp'},'properties':['bOrientRotationToMovement','bUseControllerDesiredRotation','rotationRate']}))['returnValue']
 out['yaw']=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'},'properties':['bUseControllerRotationYaw']}))['returnValue']
 return out
