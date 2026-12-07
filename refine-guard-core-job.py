import json,re
p='guard-core-graphs.json';g=json.load(open(p));P='/Game/Blueprints/AI/BP_Guard.BP_Guard:'
g[P+'TryStartAttack']=g[P+'TryStartAttack'].replace('(Variables|Default|SetAttackHitConsumed false)','(Variables|Default|SetAttackHitConsumed false)\n (Variables|Default|SetAttackHitRequested false)')
g[P+'TickGuardAttack']=g[P+'TickGuardAttack'].replace('(>= elapsed (Variables|Default|GetAttackWindup))','(and (>= elapsed (Variables|Default|GetAttackWindup)) (or (Variables|Default|GetAttackHitRequested) (Variables|Default|GetUseTimedAttackFallback)))')
g[P+'CancelGuardAttack']=g[P+'CancelGuardAttack'].replace('(Variables|Default|SetAttackHitConsumed true)','(Variables|Default|SetAttackHitConsumed true)\n (Variables|Default|SetAttackHitRequested false)')
g[P+'FinishGuardInvestigation']=g[P+'FinishGuardInvestigation'].replace('(Variables|Default|SetHasLastKnownLocation false)','(Variables|Default|SetHasLastKnownLocation false)\n (Variables|Default|SetReturningToPatrol true)')
g[P+'UpdateStealthAI']=g[P+'UpdateStealthAI'].replace('(and (not visible) (> (Utilities|Time|GetGameTimeinSeconds)', '(and (and (not visible) (Variables|Default|GetHasLastKnownLocation)) (> (Utilities|Time|GetGameTimeinSeconds)')
# Add a safe dead/destroyed-player exit before evaluating contact.
g[P+'HasLivingPlayer']='''(fn HasLivingPlayer ()
 (bind player (Utilities|Casting|CastToBP_Player :Object (Game|GetPlayerCharacter :PlayerIndex 0))
  (:then (return (> (Class|BPPlayer|GetHealth :self player) 0.0)))
  (:CastFailed (return false))))'''
g[P+'UpdateStealthAI']=g[P+'UpdateStealthAI'].replace('(fn UpdateStealthAI (DeltaSeconds)','''(fn UpdateStealthAI (DeltaSeconds)
 (bind alive (CallFunction|HasLivingPlayer))
 (if (not alive)
  (CallFunction|FinishGuardInvestigation)
  (CallFunction|CancelGuardAttack)
  (Variables|Default|SetCanSeePlayer false)
  (Variables|Default|SetDetectedActor)
  (Variables|Default|SetIsInAttackRange false)
  (CallFunction|PublishStealthState)
  (return))''')
# Return-to-route status lasts until the guard reaches its selected route point.
pub=g[P+'PublishStealthState'];idx=pub.rfind(')')
pub=pub[:idx]+'''
 (if (and (Variables|Default|GetReturningToPatrol) (not (Variables|Default|GetHasLastKnownLocation)))
  (Variables|Default|SetAIState "ReturnToPatrol"))
 (if (Variables|Default|GetDebugAI)
  (Rendering|Debug|DrawDebugString :TextLocation (Transformation|GetActorLocation) :Text (Utilities|String|ToString(Name) (Variables|Default|GetAIState)) :TestBaseActor self :Duration 0.12))
 (if (Variables|Default|GetReturningToPatrol)
  (bind point (Utilities|Casting|CastToActor :Object (AI|Components|Blackboard|GetValueAsObject :self bb :KeyName (Utilities|Name|MakeLiteralName "CurrentPatrolPoint")))
   (:then (if (<= (Transformation|GetDistanceTo :self self :OtherActor point) 150.0) (Variables|Default|SetReturningToPatrol false)))
   (:CastFailed)))
)'''
g[P+'PublishStealthState']=re.sub(r':KeyName "([^"]+)"',r':KeyName (Utilities|Name|MakeLiteralName "\1")',pub)
json.dump(g,open('guard-core-refined.json','w'),indent=2)
