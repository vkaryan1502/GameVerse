import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={}
 for p,f,filters in [('/Game/UI/WBP_Inventory.WBP_Inventory','BuildInventoryUI',['CanvasPanel','MakeVector2D','MakeLinearColor','MakeAnchors','AddChild','OwningPlayerPawn']),('/Game/UI/WBP_InventorySlot.WBP_InventorySlot','InitializeSlot',['CanvasPanel'])]:
  g={'refPath':p+':'+f}
  for fil in filters:
   out[p+fil]=call('find_node_types',{'graph':g,'type_id_filter':fil,'context_pins':[]})
 return out
