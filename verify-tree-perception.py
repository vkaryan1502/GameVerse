import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 return {'perception':execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':'/Game/Blueprints/AI/Controller/BP_GuardAIController.BP_GuardAIController_C:AIPerception_GEN_VARIABLE'},'properties':['sensesConfig','dominantSense']}))['returnValue'],'board':execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':'/Game/Blueprints/AI/Blackboard/BB_Guard.BB_Guard'},'properties':['keys']}))['returnValue']}
