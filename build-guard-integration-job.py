import json
p='/Game/Blueprints/AI/'
graphs={}
for n in ['BTService_BlackboardUpdate_Stealth']:
 graphs[p+'Services/'+n+'.'+n+':EventGraph']='(event AI|EventReceiveTickAI (OwnerController ControlledPawn DeltaSeconds))'
graphs[p+'Controller/BP_GuardAIController.BP_GuardAIController:HandleSight']='(fn HandleSight (Stimulus Actor))'
graphs[p+'Controller/BP_GuardAIController.BP_GuardAIController:HandleHearing']='''(fn HandleHearing (Stimulus Actor)
 (bind (age expiration strength location receiver tag sensed) (Utilities|Struct|BreakAIStimulus Stimulus))
 (if (not sensed) (return))
 (if (<= strength 0.0) (return))
 (bind source (Utilities|Casting|CastToBP_Player :Object Actor)
  (:then
   (if (<= (Class|BPPlayer|GetHealth :self source) 0) (return))
   (bind guard (Utilities|Casting|CastToBP_Guard :Object (Pawn|GetControlledPawn))
    (:then
     (if (Class|BPGuard|GetPlayerDetected :self guard) (return))
     (Class|BPGuard|SetNoiseLocation :self guard :NoiseLocation location)
     (Class|BPGuard|SetCurrentNoiseLoudness :self guard :CurrentNoiseLoudness strength)
     (Class|BPGuard|SetCanHearNoise :self guard :CanHearNoise true)
     (Class|BPGuard|SetLastStimulusTime :self guard :LastStimulusTime (Utilities|Time|GetGameTimeinSeconds)))
    (:CastFailed)))
  (:CastFailed)))'''
graphs[p+'BP_Guard.BP_Guard:GetNextSearchPoint']='''(fn GetNextSearchPoint ()
 (if (and (Utilities|Array|IsValidIndex (Variables|Default|GetSearchPoints) (Variables|Default|GetCurrentSearchIndex)) (< (Utilities|Time|GetGameTimeinSeconds) (Variables|Default|GetSearchEndsAt)))
  (return (Utilities|Array|Get(acopy) (Variables|Default|GetSearchPoints) (Variables|Default|GetCurrentSearchIndex)) true)
  (else (return "0, 0, 0" false))))'''
graphs[p+'Tasks/BTT_Attack.BTT_Attack:EventGraph']='''(event AI|EventReceiveExecuteAI (OwnerController ControlledPawn)
 (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
  (:then
   (Class|BPGuard|Attack :self guard)
   (if (not (Class|BPGuard|GetIsAttacking :self guard)) (AI|BehaviorTree|FinishExecute :bSuccess false)))
  (:CastFailed (AI|BehaviorTree|FinishExecute :bSuccess false))))
(event AI|EventReceiveTickAI (OwnerController ControlledPawn DeltaSeconds)
 (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
  (:then (if (not (Class|BPGuard|GetIsAttacking :self guard)) (AI|BehaviorTree|FinishExecute :bSuccess true)))
  (:CastFailed (AI|BehaviorTree|FinishExecute :bSuccess false))))
(event AI|EventReceiveAbortAI (OwnerController ControlledPawn)
 (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
  (:then
   (Class|BPGuard|SetAttackHitConsumed :self guard :AttackHitConsumed true)
   (Class|BPGuard|SetIsAttacking :self guard :IsAttacking false)
   (Class|BPGuard|SetAttackTarget :self guard)
   (Animation|StopAnimMontage :self guard :AnimMontage "/Game/Characters/Mannequins/Anims/Unarmed/Attack/MM_Attack_01_Montage.MM_Attack_01_Montage")
   (AI|BehaviorTree|FinishAbort))
  (:CastFailed (AI|BehaviorTree|FinishAbort))))'''
graphs[p+'Tasks/BTT_ClearNoise.BTT_ClearNoise:EventGraph']='''(event AI|EventReceiveExecuteAI (OwnerController ControlledPawn)
 (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
  (:then (Class|BPGuard|SetCanHearNoise :self guard :CanHearNoise false)
   (AI|Components|Blackboard|SetValueAsBool :self (AI|GetBlackboard :Target guard) :KeyName (Utilities|Name|MakeLiteralName "CanHearNoise") :BoolValue false)
   (AI|BehaviorTree|FinishExecute :bSuccess true))
  (:CastFailed (AI|BehaviorTree|FinishExecute :bSuccess false))))'''
# Leave the task's established blackboard-clearing behavior; add guard-state cleanup at its entry separately.
json.dump(graphs,open('guard-integration-graphs.json','w'),indent=2)
