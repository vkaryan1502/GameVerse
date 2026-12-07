import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode'}
 c('add_object_variable',{'blueprint':bp,'name':'GameplayHUD','object_class':{'refPath':'/Script/UMG.UserWidget'}})
 c('add_function_graph',{'blueprint':bp,'graph_name':'InitializeGameplayHUD'})
 for path,names in [('/Game/Blueprints/Components/BPC_Stamina.BPC_Stamina',['MaxStamina','DrainPerSecond','RegenPerSecond','RecoveryDelay']),('/Game/Blueprints/BP_ShadowEscapeGameState.BP_ShadowEscapeGameState',['MissionTitle','ObjectiveTexts','RequiredKeycards']),('/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD',['LowHealthThreshold'])]:
  for n in names:c('set_variable_instance_editable',{'blueprint':{'refPath':path},'variable_name':n,'instance_editable':True})
 c('compile_blueprint',{'blueprint':{'refPath':'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD'}})
 return {'host_prepared':True}
