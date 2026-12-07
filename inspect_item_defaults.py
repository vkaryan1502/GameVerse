import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={}
 for p in ['/Game/Blueprints/Items/BP_Battery.BP_Battery','/Game/Blueprints/Items/BP_Ammo.BP_Ammo','/Game/Blueprints/Items/BP_Keycard_Base.BP_Keycard_Base']:
  out[p]=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':['ItemData']}))['returnValue']
 g={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:AddItem'}
 for f in ['LiteralenumEItemType','SwitchOnEItemType','GetEnumerator','EnumtoString','Recharge']:
  out[f]=call('find_node_types',{'graph':g,'type_id_filter':f,'context_pins':[]})
 return out
