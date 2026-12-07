import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a): return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 g={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:AddItem'}
 out={}
 for f in ['Array|','Struct|','CallOnInventory','GetOwner','Clamp','CastToBP_Player','IsValid','Name|']:
  out[f]=call('find_node_types',{'graph':g,'type_id_filter':f,'context_pins':[]})
 for t in ['Utilities|Struct|BreakSTInventoryItem','Utilities|Struct|MakeSTInventoryItem','Utilities|Array|Get(aref)','Utilities|Array|SetArrayElem','Default|CallOnInventoryChanged']:
  out[t]=call('get_node_type_pins',{'graph':g,'type_id':t})
 return out
