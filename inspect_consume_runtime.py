import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={}
 for f in ['RemoveItem','UseItem']:
  g={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:'+f}
  out[f]=call('get_node_infos',{'nodes':call('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 return out
