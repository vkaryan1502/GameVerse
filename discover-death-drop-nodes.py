import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:ApplyHealthDamage'}
 terms=['PlayAnimation','SetPosition','PauseAnims','DisableMovement','StopMovementImmediately','DisableInput','SetLifeSpan','GetLocalBounds','GetComponentBounds','BoxTraceByChannel','BreakHitResult','GetScaledCapsuleHalfHeight']
 out={}
 for term in terms:
  found=c('find_node_types',{'graph':g,'type_id_filter':term,'context_pins':[]})
  out[term]=[x for x in found if not any(y in x for y in ['Niagara','PCG','MovieScene','Audio','Material'])][:20]
 return out
