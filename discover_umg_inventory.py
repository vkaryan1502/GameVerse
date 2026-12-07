import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={};g={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory:RefreshInventory'}
 for f in ['ConstructObject','AddChildto','SetText','SetBrushFrom','SetPosition','SetSize','SetAnchors','CreateEvent','OnClicked','InputMode','SetShowMouse','ClearChildren','SetColorAndOpacity','SetFont']:
  ts=call('find_node_types',{'graph':g,'type_id_filter':f,'context_pins':[]});out[f]=[t for t in ts if not t.startswith('Class|')][:45]
 return out
