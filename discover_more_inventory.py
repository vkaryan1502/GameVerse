import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={}
 for p,f,filters in [('/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase','PickupItem',['AddItem','Inventory','GetComponent','IsValid','Destroy']),('/Game/Blueprints/Characters/BP_Player.BP_Player','EventGraph',['Clamp(Float)','SpotLight','Widget','Recharge','Heal'])]:
  g={'refPath':p+':'+f}
  for fil in filters:
   vals=call('find_node_types',{'graph':g,'type_id_filter':fil,'context_pins':[]})
   out[p+fil]=[x for x in vals if not x.startswith('Class|')][:80]
 return out
