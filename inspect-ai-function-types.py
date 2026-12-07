import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 g={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:UpdateStealthAI'}
 out={f:execute_tool(B+'find_node_types',json.dumps({'graph':g,'type_id_filter':f,'context_pins':[]}))['returnValue'] for f in ['Stealth','AttackTarget','TryStartAttack','TickGuardAttack','GetIsCrouched','GetHealth','GetCharacterMovement','VectorLength','GetRandomReachable','MakeLiteral','DrawDebugString']}
 out['pins']={f:execute_tool(B+'get_node_type_pins',json.dumps({'graph':g,'type_id':f}))['returnValue'] for f in ['Controller|LineOfSightTo','Transformation|GetHorizontalDotProductTo','Game|Damage|ApplyDamage','Animation|PlayAnimMontage','AI|Navigation|GetRandomReachablePointinRadius']}
 return out
