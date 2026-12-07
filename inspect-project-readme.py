import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def props(path,names):return execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':path},'properties':names}))['returnValue']
def run():
 p='/Game/Blueprints/Characters/BP_Player.BP_Player';g='/Game/Blueprints/AI/BP_Guard.BP_Guard'
 return {'player_functions':c('list_graphs',{'blueprint':{'refPath':p}}),'guard_functions':c('list_graphs',{'blueprint':{'refPath':g}}),'player_defaults':props(p,['Health','MaxHealth','InteractionDistance','FlashlightPower','MaxFlashlightPower']),'guard_profile':props(g,['PatrolSpeed','InvestigateSpeed','ChaseSpeed','SearchSpeed','SuspiciousThreshold','DetectedThreshold','DetectionReleaseThreshold','SearchRadius','SearchPointCount','SearchDuration','InspectionDuration','InspectionSweepAngle']),'mission':props('/Game/Blueprints/BP_ShadowEscapeGameState.BP_ShadowEscapeGameState',['MissionTitle','ObjectiveTexts','RequiredKeycards']),'input_schema':execute_tool(O+'list_properties',json.dumps({'instance':{'refPath':'/Game/Input/IMC_Default.IMC_Default'}}))['returnValue']}
