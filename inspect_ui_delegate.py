import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory:BuildInventoryUI'}
 ns=call('find_nodes',{'graph':g,'title':'','entry_points_only':False})
 infos=call('get_node_infos',{'nodes':ns})
 return {'nodes':[{'id':n['node']['refPath'],'type':n['type_id'],'in':[(p['name'],p['connected_pins']) for p in n['input_pins']],'out':[(p['name'],p['connected_pins']) for p in n['output_pins']]} for n in infos if 'CreateEvent' in n['type_id'] or 'OnClicked' in n['type_id']]}
