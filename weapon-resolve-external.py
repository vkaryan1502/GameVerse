import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 out={}
 for context,terms in [('/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol:TryEquip',['GetMesh','GetEquippedPistol','SetEquippedPistol','GetIsInventoryOpen','GetFollowCamera','GetAllWidgets','GetController']),('/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard:DieGuard',['GetBrainComponent','StopLogic','GetCharacterMovement','GetCapsuleComponent','SetCollisionEnabled'])]:
  for term in terms:out[term]=execute_tool(B+'find_node_types',json.dumps({'graph':{'refPath':context},'type_id_filter':term,'context_pins':[]})).get('returnValue')
 return out
