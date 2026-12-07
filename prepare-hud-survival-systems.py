import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 stamina={'refPath':'/Game/Blueprints/Components/BPC_Stamina.BPC_Stamina'}
 state={'refPath':'/Game/Blueprints/BP_ShadowEscapeGameState.BP_ShadowEscapeGameState'}
 player={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'}
 hud={'refPath':'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD'}
 for bp,vs in [(stamina,{'Stamina':'float','MaxStamina':'float','DrainPerSecond':'float','RegenPerSecond':'float','RecoveryDelay':'float','RecoveryWait':'float','Exhausted':'bool'}),(state,{'SessionRunning':'bool','SessionEnded':'bool','SessionWon':'bool','StartedAt':'float','ElapsedSeconds':'int','MissionTitle':'text','ObjectiveIndex':'int','MissionComplete':'bool','RequiredKeycards':'int','CollectedKeycardCount':'int'}),(player,{'LastSurvivalUpdate':'float'}),(hud,{'HUDInitialized':'bool','HUDConstructed':'bool','PreviousHealth':'float','LowHealthThreshold':'float','DamageFeedbackActive':'bool'})]:
  for n,t in vs.items():c('add_variable',{'blueprint':bp,'name':n,'type_name':t})
 c('add_variable',{'blueprint':state,'name':'ObjectiveTexts','type_name':'text','container_type':'ARRAY'})
 for bp,ns in [(stamina,['OnStaminaChanged']),(state,['OnTimeChanged','OnMissionChanged'])]:
  for n in ns:c('add_event_dispatcher',{'blueprint':bp,'name':n})
 funcs=[(stamina,{'UpdateStamina':[('DeltaSeconds','float',True),('Consuming','bool',True),('RecoveryAllowed','bool',True)],'CanSprint':[('Allowed','bool',False)]}),(state,{'StartSession':[],'UpdateSessionTime':[],'EndSession':[('Won','bool',True)],'AdvanceObjective':[],'RefreshMission':[],'RestartSession':[]}),(player,{'UpdateSurvivalSystems':[],'InitializeGameplayHUD':[],'CompleteGameplay':[]}),(hud,{'BuildHUD':[],'InitializeHUD':[],'UpdateHealth':[],'UpdateStamina':[],'UpdateInventory':[],'UpdateMission':[],'UpdateTime':[],'UpdateWeapon':[],'ClearDamageFeedback':[],'SetWeaponPresentation':[('Equipped','bool',True),('Name','text',True),('Magazine','int',True),('Reserve','int',True)]})]
 for bp,fs in funcs:
  for f,ps in fs.items():
   g=c('add_function_graph',{'blueprint':bp,'graph_name':f})
   for n,t,i in ps:c('add_function_param',{'graph':g,'param_name':n,'param_type':t,'input_param':i})
 c('add_variable',{'blueprint':stamina,'graph':{'refPath':stamina['refPath']+':UpdateStamina'},'name':'PreviousStamina','type_name':'float'})
 for n,t in [('HealthBar','ProgressBar'),('StaminaBar','ProgressBar'),('HealthText','TextBlock'),('StaminaText','TextBlock'),('MissionText','TextBlock'),('TimeText','TextBlock'),('WeaponText','TextBlock'),('CapacityText','TextBlock'),('DamageText','TextBlock')]:c('add_object_variable',{'blueprint':hud,'name':n,'object_class':{'refPath':'/Script/UMG.'+t}})
 for n,bp in [('PlayerReference',player),('StaminaReference',stamina),('SessionReference',state),('InventoryReference',{'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'})]:c('add_object_variable',{'blueprint':hud,'name':n,'object_class':{'refPath':bp['refPath']+'_C'}})
 c('add_object_variable',{'blueprint':player,'name':'GameplayHUD','object_class':{'refPath':hud['refPath']+'_C'}})
 for bp in [stamina,state,player,hud]:c('compile_blueprint',{'blueprint':bp})
 for bp,values in [(stamina,{'Stamina':100,'MaxStamina':100,'DrainPerSecond':20,'RegenPerSecond':15,'RecoveryDelay':1.5}),(state,{'MissionTitle':'ESCAPE THE FACILITY','ObjectiveTexts':['Find an access keycard.','Locate and reach the exit.'],'RequiredKeycards':1}),(hud,{'LowHealthThreshold':0.3,'PreviousHealth':100})]:execute_tool(O+'set_properties',json.dumps({'instance':bp,'values':json.dumps(values)}))
 comp=execute_tool(A+'add_component',json.dumps({'owner':player,'component_type':{'refPath':stamina['refPath']+'_C'},'name':'StaminaComponent'}))['returnValue']
 execute_tool(O+'set_properties',json.dumps({'instance':{'refPath':'/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode'},'values':json.dumps({'gameStateClass':{'refPath':state['refPath']+'_C'}})}))
 return {'prepared':True,'component':comp}
