import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={}
 g={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:AddItem'}
 for t in ['Utilities|FlowControl|Switch|SwitchonE_ItemType','Utilities|Enum|LiteralenumE_ItemType','Utilities|String|EnumtoString','Components|GetOwner','Utilities|Casting|CastToBP_Player','Math|Float|Clamp(Float)']:
  n=call('get_node_type_pins',{'graph':g,'type_id':t});out[t]={'inputs':[(p['name'],p['type_id'],p['value']) for p in n['input_pins']],'outputs':[(p['name'],p['type_id']) for p in n['output_pins']]}
 return out
