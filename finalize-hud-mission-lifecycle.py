import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 root='/Game/Blueprints/BP_ShadowEscapeGameState.BP_ShadowEscapeGameState:'
 code='''(fn StartSession ()
 (if (or (Variables|Default|GetSessionRunning) (Variables|Default|GetSessionEnded)) (return))
 (Variables|Default|SetStartedAt (Utilities|Time|GetGameTimeinSeconds))
 (Variables|Default|SetElapsedSeconds 0) (Variables|Default|SetSessionRunning true)
 (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "UpdateSessionTime" :Time 1.0 :bLooping true)
 (Default|CallOnTimeChanged) (Default|CallOnMissionChanged))'''
 c('write_graph_dsl',{'graph':{'refPath':root+'StartSession'},'code':code})
 code='''(fn AdvanceObjective ()
 (if (Variables|Default|GetSessionEnded) (return))
 (if (< (+ (Variables|Default|GetObjectiveIndex) 1) (Utilities|Array|Length (Variables|Default|GetObjectiveTexts)))
  (Variables|Default|SetObjectiveIndex (+ (Variables|Default|GetObjectiveIndex) 1))
  (else (CallFunction|EndSession :Won true)))
 (Default|CallOnMissionChanged))'''
 c('write_graph_dsl',{'graph':{'refPath':root+'AdvanceObjective'},'code':code})
 return {'mission_restart_and_completion':'compiled','saved':execute_tool(A+'save_assets',json.dumps({'asset_paths':['/Game/Blueprints/BP_ShadowEscapeGameState']}))['returnValue']}
