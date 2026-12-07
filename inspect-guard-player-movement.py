import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 out={}
 for name,p in [('guard','/Game/Blueprints/AI/BP_Guard.Default__BP_Guard_C:CharMoveComp'),('player','/Game/Blueprints/Characters/BP_Player.Default__BP_Player_C:CharMoveComp')]:
  props=['navMovementProperties','bRequestedMoveUseAcceleration','maxAcceleration','brakingDecelerationWalking','groundFriction','brakingFrictionFactor','rotationRate','bOrientRotationToMovement','bUseControllerDesiredRotation','maxWalkSpeed','bUseSeparateBrakingFriction']
  out[name]=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':props}))['returnValue']
 return out
