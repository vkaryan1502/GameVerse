import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 execute_tool(B+'add_object_variable',json.dumps({'blueprint':bp,'name':'AttackTarget','object_class':{'refPath':'/Script/Engine.Actor'}}))
 g={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:PublishStealthState'}
 out={}
 for n in ['AI|GetBlackboard','Math|Vector|VectorLength','Class|CharacterMovementComponent|SetMaxWalkSpeed','AI|Components|Blackboard|SetValueAsObject']:
  info=execute_tool(B+'get_node_type_pins',json.dumps({'graph':g,'type_id':n}))['returnValue']
  out[n]=[p['name'] for p in info['input_pins']]
 return out
