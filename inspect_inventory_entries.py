import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a): return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 out={}
 for f in ['HasItem','GetItemQuantity','GetInventory','RemoveItem']:
  g={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:'+f}
  ns=call('find_nodes',{'graph':g,'title':'','entry_points_only':False})
  infos=call('get_node_infos',{'nodes':ns})
  out[f]=[{'type':n['type_id'],'inputs':[(p['name'],p['type_id']) for p in n['input_pins']],'outputs':[(p['name'],p['type_id']) for p in n['output_pins']]} for n in infos if 'Entry' in n['node']['refPath'] or 'Result' in n['node']['refPath']]
 return out
