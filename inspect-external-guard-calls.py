import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 g={'refPath':'/Game/Blueprints/AI/Services/BTS_UpdateDetection.BTS_UpdateDetection:EventGraph'}
 return {f:execute_tool(B+'find_node_types',json.dumps({'graph':g,'type_id_filter':f,'context_pins':[]}))['returnValue'] for f in ['UpdateStealthAI','TryStartAttack','CancelGuardAttack','FinishGuardInvestigation','BuildSearchPoints','GetIsAttacking','GetPlayerDetected']}
