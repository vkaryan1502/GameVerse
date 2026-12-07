import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 code='''(fn RefreshMission (CurrentKeycards)
 (Variables|Default|SetCollectedKeycardCount (Math|Integer|Max(Integer) CurrentKeycards 0))
 (if (and (== (Variables|Default|GetObjectiveIndex) 0) (and (> (Variables|Default|GetRequiredKeycards) 0) (>= (Variables|Default|GetCollectedKeycardCount) (Variables|Default|GetRequiredKeycards)))) (CallFunction|AdvanceObjective))
 (Default|CallOnMissionChanged))'''
 c('write_graph_dsl',{'graph':{'refPath':'/Game/Blueprints/BP_ShadowEscapeGameState.BP_ShadowEscapeGameState:RefreshMission'},'code':code})
 code='''(fn AddKeycard (KeycardType)
 (Utilities|Array|AddUnique (Variables|Default|GetOwnedKeycards) KeycardType)
 (Default|CallOnInventoryChanged)
 (bind session (Utilities|Casting|CastToBP_ShadowEscapeGameState (Game|GetGameState)))
 (Utilities|IsValid session (:"Is Valid" (Class|BPShadowEscapeGameState|RefreshMission :self session :CurrentKeycards (Utilities|Array|Length (Variables|Default|GetOwnedKeycards))))))'''
 c('write_graph_dsl',{'graph':{'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:AddKeycard'},'code':code})
 return {'mission_decoupled':True,'keycard_progress':'compiled'}
