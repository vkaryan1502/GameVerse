import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'}
 g=c('add_function_graph',{'blueprint':bp,'graph_name':'RunHUDDialogPreview'})
 c('write_graph_dsl',{'graph':g,'code':'(fn RunHUDDialogPreview () (Development|ExecuteConsoleCommand :Command "py \\\"C:/Users/vk285/Documents/New folder/preview-hud-quantity-dialog.py\\\""))'})
 code='(fn InitializeInventorySystems ()\n (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "DrainFlashlight" :Time 1.0 :bLooping true)\n (Variables|Default|SetLastSurvivalUpdate (Utilities|Time|GetGameTimeinSeconds))\n (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "UpdateSurvivalSystems" :Time 0.1 :bLooping true)\n (bind session (Utilities|Casting|CastToBP_ShadowEscapeGameState (Game|GetGameState)))\n (Class|BPShadowEscapeGameState|StartSession :self session)\n (Development|ExecuteConsoleCommand :Command "py \\"C:/Users/vk285/Documents/New folder/apply-hud-dialog-icon-editor.py\\"")\n (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "RunHUDDialogPreview" :Time 0.5 :bLooping false))'
 c('write_graph_dsl',{'graph':{'refPath':bp['refPath']+':InitializeInventorySystems'},'code':code})
 return {'temporary_authoring_hook':'compiled'}
