import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 g={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:CanAttackTarget'}
 ns=execute_tool(B+'find_node_types',json.dumps({'graph':g,'type_id_filter':'Equal','context_pins':[]}))['returnValue']
 return {'comparators':[n for n in ns if ('Utilities|Operators' in n or 'Object' in n or 'Reference' in n)],'names':execute_tool(B+'find_node_types',json.dumps({'graph':g,'type_id_filter':'PathName','context_pins':[]}))['returnValue']}
