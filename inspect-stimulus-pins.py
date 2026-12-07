import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 g={'refPath':'/Game/Blueprints/AI/Controller/BP_GuardAIController.BP_GuardAIController:HandleHearing'}
 return {n:execute_tool(B+'get_node_type_pins',json.dumps({'graph':g,'type_id':n}))['returnValue'] for n in ['Utilities|Struct|BreakAIStimulus','Pawn|GetControlledPawn']}

