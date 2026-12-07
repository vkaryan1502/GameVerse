import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 p='/Game/Blueprints/AI/Tasks/BTT_ClearNoise.BTT_ClearNoise:EventGraph'
 code='''(event AI|EventReceiveExecuteAI (OwnerController ControlledPawn)
 (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
  (:then
   (if (< (- (Utilities|Time|GetGameTimeinSeconds) (Class|BPGuard|GetLastStimulusTime :self guard)) 2.0)
    (AI|BehaviorTree|FinishExecute :bSuccess true)
    (else
     (Class|BPGuard|SetCanHearNoise :self guard :CanHearNoise false)
     (AI|Components|Blackboard|SetValueAsBool :self (AI|GetBlackboard :Target guard) :KeyName (Utilities|Name|MakeLiteralName "CanHearNoise") :BoolValue false)
     (AI|BehaviorTree|FinishExecute :bSuccess true))))
  (:CastFailed (AI|BehaviorTree|FinishExecute :bSuccess false))))'''
 c('write_graph_dsl',{'graph':{'refPath':p},'code':code})
 c('compile_blueprint',{'blueprint':{'refPath':p.split(':')[0]}})
 p='/Game/Blueprints/AI/Tasks/BTT_EndInvestigation.BTT_EndInvestigation:EventGraph'
 code='''(event AI|EventReceiveExecuteAI (OwnerController ControlledPawn)
 (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
  (:then
   (bind bb (AI|GetBlackboard :Target OwnerController))
   (if (AI|Components|Blackboard|GetValueAsBool :self bb :KeyName (Utilities|Name|MakeLiteralName "PlayerDetected"))
    (AI|BehaviorTree|FinishExecute :bSuccess false)
    (else
     (Utilities|Array|Clear (Class|BPGuard|GetSearchPoints :self guard))
     (Class|BPGuard|SetCurrentSearchIndex :self guard :CurrentSearchIndex 0)
     (Class|BPGuard|SetHasLastKnownLocation :self guard :HasLastKnownLocation false)
     (Class|BPGuard|SetIsSearching :self guard :IsSearching false)
     (Class|BPGuard|SetCanHearNoise :self guard :CanHearNoise false)
     (Class|BPGuard|SetReturningtoPatrol :self guard :ReturningToPatrol true)
     (AI|Components|Blackboard|ClearValue :self bb :KeyName (Variables|Default|GetLastKnownLocation))
     (AI|Components|Blackboard|ClearValue :self bb :KeyName (Variables|Default|GetSearchLocation))
     (AI|Components|Blackboard|ClearValue :self bb :KeyName (Variables|Default|GetNoiseLocation))
     (AI|Components|Blackboard|SetValueAsBool :self bb :KeyName (Variables|Default|GetCanHearNoise) :BoolValue false)
     (AI|BehaviorTree|FinishExecute :bSuccess true))))
  (:CastFailed (AI|BehaviorTree|FinishExecute :bSuccess false))))'''
 c('write_graph_dsl',{'graph':{'refPath':p},'code':code});c('compile_blueprint',{'blueprint':{'refPath':p.split(':')[0]}})
 return {'cleanup_guards_compiled':True}
