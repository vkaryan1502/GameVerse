import json
P='/Game/Blueprints/AI/Tasks/'
g={}
g[P+'BTT_SearchArea.BTT_SearchArea:CompleteSearchSweep']='''(fn CompleteSearchSweep ()
 (AI|Navigation|StopMovement :self (Variables|Default|GetSearchController))
 (AI|Components|Blackboard|SetValueAsVector :self (AI|GetBlackboard :Target (Variables|Default|GetSearchController)) :KeyName (Variables|Default|GetSearchLocation) :VectorValue (Transformation|GetActorLocation :self (Variables|Default|GetSearchGuard)))
 (Variables|Default|SetSearchController)
 (Variables|Default|SetSearchGuard)
 (AI|BehaviorTree|FinishExecute :bSuccess true))'''
g[P+'BTT_SearchArea.BTT_SearchArea:RequestSearchPoint']='''(fn RequestSearchPoint ()
 (bind guard (Variables|Default|GetSearchGuard))
 (if (or (>= (Class|BPGuard|GetCurrentSearchIndex :self guard) (Utilities|Array|Length (Class|BPGuard|GetSearchPoints :self guard))) (>= (Utilities|Time|GetGameTimeinSeconds) (Class|BPGuard|GetSearchEndsAt :self guard)))
  (CallFunction|CompleteSearchSweep) (return))
 (Variables|Default|SetSearchGoal (Utilities|Array|Get(acopy) (Class|BPGuard|GetSearchPoints :self guard) (Class|BPGuard|GetCurrentSearchIndex :self guard)))
 (Variables|Default|SetSearchMoveStartedAt (Utilities|Time|GetGameTimeinSeconds))
 (AI|Components|Blackboard|SetValueAsVector :self (AI|GetBlackboard :Target (Variables|Default|GetSearchController)) :KeyName (Variables|Default|GetSearchLocation) :VectorValue (Variables|Default|GetSearchGoal))
 (AI|Navigation|MovetoLocation :self (Variables|Default|GetSearchController) :Dest (Variables|Default|GetSearchGoal) :AcceptanceRadius 100.0 :bStopOnOverlap true :bUsePathfinding true :bProjectDestinationToNavigation true :bAllowPartialPath false))'''
g[P+'BTT_SearchArea.BTT_SearchArea:EventGraph']='''(event AI|EventReceiveExecuteAI (OwnerController ControlledPawn)
 (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
  (:then
   (Variables|Default|SetSearchGuard guard)
   (Variables|Default|SetSearchController OwnerController)
   (Variables|Default|SetSearchPollAccumulator 0.0)
   (CallFunction|RequestSearchPoint))
  (:CastFailed (AI|BehaviorTree|FinishExecute :bSuccess false))))
(event AI|EventReceiveTickAI (OwnerController ControlledPawn DeltaSeconds)
 (Variables|Default|SetSearchPollAccumulator (+ (Variables|Default|GetSearchPollAccumulator) DeltaSeconds))
 (if (>= (Variables|Default|GetSearchPollAccumulator) 0.2)
  (Variables|Default|SetSearchPollAccumulator 0.0)
  (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
   (:then
    (if (>= (Utilities|Time|GetGameTimeinSeconds) (Class|BPGuard|GetSearchEndsAt :self guard))
     (CallFunction|CompleteSearchSweep)
     (else
      (if (or (<= (Math|Vector|Distance(Vector) (Transformation|GetActorLocation :self guard) (Variables|Default|GetSearchGoal)) 120.0) (>= (- (Utilities|Time|GetGameTimeinSeconds) (Variables|Default|GetSearchMoveStartedAt)) 3.0))
       (Class|BPGuard|SetCurrentSearchIndex :self guard :CurrentSearchIndex (+ (Class|BPGuard|GetCurrentSearchIndex :self guard) 1))
       (CallFunction|RequestSearchPoint)))))
   (:CastFailed (AI|BehaviorTree|FinishExecute :bSuccess false)))))
(event AI|EventReceiveAbortAI (OwnerController ControlledPawn)
 (AI|Navigation|StopMovement :self OwnerController)
 (Variables|Default|SetSearchController)
 (Variables|Default|SetSearchGuard)
 (AI|BehaviorTree|FinishAbort))'''
g[P+'BTT_NextSearchPoint.BTT_NextSearchPoint:EventGraph']='(event AI|EventReceiveExecuteAI (OwnerController ControlledPawn) (AI|BehaviorTree|FinishExecute :bSuccess true))'
g[P+'BTT_EndInvestigation.BTT_EndInvestigation:EventGraph']='''(event AI|EventReceiveExecuteAI (OwnerController ControlledPawn)
 (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
  (:then
   (bind bb (AI|GetBlackboard :Target OwnerController))
   (if (AI|Components|Blackboard|GetValueAsBool :self bb :KeyName (Utilities|Name|MakeLiteralName "PlayerDetected")) (AI|BehaviorTree|FinishExecute :bSuccess false))
   (Utilities|Array|Clear (Class|BPGuard|GetSearchPoints :self guard))
   (Class|BPGuard|SetCurrentSearchIndex :self guard :CurrentSearchIndex 0)
   (Class|BPGuard|SetHasLastKnownLocation :self guard :HasLastKnownLocation false)
   (Class|BPGuard|SetIsSearching :self guard :IsSearching false)
   (Class|BPGuard|SetCanHearNoise :self guard :CanHearNoise false)
   (Class|BPGuard|SetReturningToPatrol :self guard :ReturningToPatrol true)
   (AI|Components|Blackboard|ClearValue :self bb :KeyName (Variables|Default|GetLastKnownLocation))
   (AI|Components|Blackboard|ClearValue :self bb :KeyName (Variables|Default|GetSearchLocation))
   (AI|Components|Blackboard|ClearValue :self bb :KeyName (Variables|Default|GetNoiseLocation))
   (AI|Components|Blackboard|SetValueAsBool :self bb :KeyName (Variables|Default|GetCanHearNoise) :BoolValue false)
   (AI|BehaviorTree|FinishExecute :bSuccess true))
  (:CastFailed (AI|BehaviorTree|FinishExecute :bSuccess false))))'''
g[P+'BTT_FindNextPatrolPoint.BTT_FindNextPatrolPoint:EventGraph']='''(event AI|EventReceiveExecuteAI (OwnerController ControlledPawn)
 (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
  (:then
   (bind points (Class|BPGuard|GetPatrolPoints :self guard))
   (bind count (Utilities|Array|Length points))
   (if (<= count 0)
    (AI|BehaviorTree|SetBlackboardValueAsObject :Key (Variables|Default|GetPatrolPointKey) :ObjectValue guard)
    (AI|BehaviorTree|FinishExecute :bSuccess true)
    (else
     (bind index (% (Class|BPGuard|GetCurrentPatrolIndex :self guard) count))
     (if (< index 0) (Class|BPGuard|SetCurrentPatrolIndex :self guard :CurrentPatrolIndex 0))
     (bind target (Utilities|Array|Get(acopy) points (Class|BPGuard|GetCurrentPatrolIndex :self guard)))
     (Utilities|IsValid :InputObject target
      (:"Is Valid"
       (AI|BehaviorTree|SetBlackboardValueAsObject :Key (Variables|Default|GetPatrolPointKey) :ObjectValue target)
       (Class|BPGuard|SetCurrentPatrolIndex :self guard :CurrentPatrolIndex (% (+ (Class|BPGuard|GetCurrentPatrolIndex :self guard) 1) count))
       (AI|BehaviorTree|FinishExecute :bSuccess true))
      (:"Is Not Valid"
       (AI|BehaviorTree|SetBlackboardValueAsObject :Key (Variables|Default|GetPatrolPointKey) :ObjectValue guard)
       (Class|BPGuard|SetCurrentPatrolIndex :self guard :CurrentPatrolIndex (% (+ (Class|BPGuard|GetCurrentPatrolIndex :self guard) 1) count))
       (AI|BehaviorTree|FinishExecute :bSuccess true))))))
  (:CastFailed (AI|BehaviorTree|FinishExecute :bSuccess false))))'''
json.dump(g,open('guard-search-task-graphs.json','w'),indent=2)
