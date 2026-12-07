import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 g=c('add_function_graph',{'blueprint':bp,'graph_name':'UpdateCombatFocus'})
 code='''(fn UpdateCombatFocus ()
 (bind controller (Utilities|Casting|CastToAIController :Object (Pawn|GetController))
  (:then
   (if (and (Variables|Default|GetCanSeePlayer) (>= (Variables|Default|GetDetectionValue) (Variables|Default|GetSuspiciousThreshold)))
    (AI|SetFocus :self controller :NewFocus (Game|GetPlayerCharacter :PlayerIndex 0))
    (Class|CharacterMovementComponent|SetOrientRotationtoMovement :self (Variables|Character|GetCharacterMovement) :bOrientRotationToMovement false)
    (Class|CharacterMovementComponent|SetUseControllerDesiredRotation :self (Variables|Character|GetCharacterMovement) :bUseControllerDesiredRotation true)
    (else
     (AI|ClearFocus :self controller)
     (Class|CharacterMovementComponent|SetOrientRotationtoMovement :self (Variables|Character|GetCharacterMovement) :bOrientRotationToMovement true)
     (Class|CharacterMovementComponent|SetUseControllerDesiredRotation :self (Variables|Character|GetCharacterMovement) :bUseControllerDesiredRotation false))))
  (:CastFailed)))'''
 c('write_graph_dsl',{'graph':g,'code':code})
 return {'focus_function_written':True}
