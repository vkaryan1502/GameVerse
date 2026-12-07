import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
E='EditorToolset.EditorAppToolset.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 if execute_tool(E+'IsPIERunning','{}')['returnValue']:execute_tool(E+'StopPIE','{}')
 graph={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:UpdateCombatFocus'}
 code='''(fn UpdateCombatFocus ()
 (bind controller (Utilities|Casting|CastToAIController :Object (Pawn|GetController))
  (:then
   (if (and (Variables|Default|GetCanSeePlayer) (and (Variables|Default|GetPlayerDetected) (or (Variables|Default|GetIsInAttackRange) (Variables|Default|GetIsAttacking))))
    (AI|SetFocus :self controller :NewFocus (Variables|Default|GetDetectedActor))
    (Class|CharacterMovementComponent|SetOrientRotationtoMovement :self (Variables|Character|GetCharacterMovement) :bOrientRotationToMovement false)
    (Class|CharacterMovementComponent|SetUseControllerDesiredRotation :self (Variables|Character|GetCharacterMovement) :bUseControllerDesiredRotation true)
    (else
     (AI|ClearFocus :self controller)
     (Class|CharacterMovementComponent|SetOrientRotationtoMovement :self (Variables|Character|GetCharacterMovement) :bOrientRotationToMovement true)
     (Class|CharacterMovementComponent|SetUseControllerDesiredRotation :self (Variables|Character|GetCharacterMovement) :bUseControllerDesiredRotation false))))
  (:CastFailed)))'''
 c('write_graph_dsl',{'graph':graph,'code':code});c('compile_blueprint',{'blueprint':{'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}})
 def obj(n,a):return execute_tool(O+n,json.dumps(a))['returnValue']
 player={'refPath':'/Game/Blueprints/Characters/BP_Player.Default__BP_Player_C:CharMoveComp'}
 props=['navMovementProperties','bRequestedMoveUseAcceleration','maxAcceleration','brakingDecelerationWalking','groundFriction','brakingFrictionFactor','rotationRate','bUseSeparateBrakingFriction']
 vals=json.loads(obj('get_properties',{'instance':player,'properties':props}))
 guard={'refPath':'/Game/Blueprints/AI/BP_Guard.Default__BP_Guard_C:CharMoveComp'}
 changed=obj('set_properties',{'instance':guard,'values':json.dumps(vals)})
 chase=obj('set_properties',{'instance':{'refPath':'/Game/Blueprints/AI/BehaviourTree/BT_Guard_Stealth.BT_Guard_Stealth:BTTask_MoveTo_0'},'values':json.dumps({'acceptableRadius':{'defaultValue':50.0,'key':'None'}})})
 return {'compiled':True,'movement_settings_set':changed,'chase_radius_set':chase,'movement_settings':vals}
