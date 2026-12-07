import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 p='/Game/Blueprints/AI/Controller/BP_GuardAIController.BP_GuardAIController:HandleHearing'
 code='''(fn HandleHearing (Stimulus Actor)
 (bind (age expiration strength location receiver tag sensed) (Utilities|Struct|BreakAIStimulus Stimulus))
 (if (not sensed) (return))
 (Utilities|IsValid :InputObject Actor
  (:"Is Valid"
   (bind friendly (Utilities|Casting|CastToBP_Guard :Object Actor)
    (:then (return))
    (:CastFailed
     (bind guard (Utilities|Casting|CastToBP_Guard :Object (Pawn|GetControlledPawn))
      (:then
       (if (< strength (Class|BPGuard|GetNoiseMinimumStrength :self guard)) (return))
       (if (Class|BPGuard|GetPlayerDetected :self guard) (return))
       (if (Class|BPGuard|GetCanHearNoise :self guard)
        (if (< (- (Utilities|Time|GetGameTimeinSeconds) (Class|BPGuard|GetLastStimulusTime :self guard)) (Class|BPGuard|GetNoiseRefreshInterval :self guard)) (return))
        (if (and (< (Math|Vector|Distance(Vector) location (Class|BPGuard|GetNoiseLocation :self guard)) (Class|BPGuard|GetNoiseLocationTolerance :self guard)) (<= strength (Class|BPGuard|GetCurrentNoiseLoudness :self guard))) (return)))
       (Class|BPGuard|SetNoiseLocation :self guard :NoiseLocation location)
       (Class|BPGuard|SetCurrentNoiseLoudness :self guard :CurrentNoiseLoudness strength)
       (Class|BPGuard|SetCanHearNoise :self guard :CanHearNoise true)
       (Class|BPGuard|SetLastStimulusTime :self guard :LastStimulusTime (Utilities|Time|GetGameTimeinSeconds)))
      (:CastFailed)))))
  (:"Is Not Valid" (return))))'''
 c('write_graph_dsl',{'graph':{'refPath':p},'code':code});c('compile_blueprint',{'blueprint':{'refPath':p.split(':')[0]}})
 p='/Game/Blueprints/AI/Tasks/BTT_ClearNoise.BTT_ClearNoise:EventGraph'
 code='''(event AI|EventReceiveExecuteAI (OwnerController ControlledPawn)
 (bind guard (Utilities|Casting|CastToBP_Guard :Object ControlledPawn)
  (:then
   (if (< (- (Utilities|Time|GetGameTimeinSeconds) (Class|BPGuard|GetLastStimulusTime :self guard)) 2.0) (AI|BehaviorTree|FinishExecute :bSuccess true))
   (Class|BPGuard|SetCanHearNoise :self guard :CanHearNoise false)
   (AI|Components|Blackboard|SetValueAsBool :self (AI|GetBlackboard :Target guard) :KeyName (Utilities|Name|MakeLiteralName "CanHearNoise") :BoolValue false)
   (AI|BehaviorTree|FinishExecute :bSuccess true))
  (:CastFailed (AI|BehaviorTree|FinishExecute :bSuccess false))))'''
 c('write_graph_dsl',{'graph':{'refPath':p},'code':code});c('compile_blueprint',{'blueprint':{'refPath':p.split(':')[0]}})
 return {'hearing_compiled':True,'noise_cleanup_compiled':True}
