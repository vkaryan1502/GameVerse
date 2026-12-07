import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 p='/Game/Blueprints/AI/Controller/BP_GuardAIController.BP_GuardAIController_C:AIPerception_GEN_VARIABLE.AISenseConfig_Hearing_0'
 return {'hearing':execute_tool(O+'list_properties',json.dumps({'instance':{'refPath':p}}))['returnValue'],'footsteps':execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:ReportFootstepNoise'}}))['returnValue']}
