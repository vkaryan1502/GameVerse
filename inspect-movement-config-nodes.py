import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 g={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:EventGraph'}
 return {f:execute_tool(B+'find_node_types',json.dumps({'graph':g,'type_id_filter':f,'context_pins':[]}))['returnValue'] for f in ['UseAccelerationForPaths','NavMovementProperties','SetMaxAcceleration','SetBrakingDecelerationWalking','SetRotationRate','SetBrakingFrictionFactor','SetUseSeparateBrakingFriction','FixedBraking']}
