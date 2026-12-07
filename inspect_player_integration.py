import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={};g={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:ToggleInventory'}
 for f in ['ShowMouseCursor','SetInputModeGame','SetIgnoreMove','SetIgnoreLook','GetController','Input|KeyboardEvents|I','Input|KeyboardEvents|F','EventAnyDamage']:
  out[f]=call('find_node_types',{'graph':g,'type_id_filter':f,'context_pins':[]})
 return out
