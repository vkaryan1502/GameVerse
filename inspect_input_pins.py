import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={}
 g={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:ToggleInventory'}
 for t in ['Class|PlayerController|SetShowMouseCursor','Input|SetInputModeGameAndUI','Input|SetInputModeGameOnly']:
  n=call('get_node_type_pins',{'graph':g,'type_id':t});out[t]={'in':[(p['name'],p['type_id']) for p in n['input_pins']],'out':[(p['name'],p['type_id']) for p in n['output_pins']]}
 eg={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:EventGraph'}
 for f in ['Input|KeyboardEvents|I','Input|KeyboardEvents|F']:
  ts=call('find_node_types',{'graph':eg,'type_id_filter':f,'context_pins':[]});out[f]=ts[:30]
 return out
