import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={};g={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory:BuildInventoryUI'}
 for t in ['Game|ConstructObjectfromClass','CanvasPanel|AddChildtoCanvas','Layout|CanvasSlot|SetPosition','Layout|CanvasSlot|SetSize','EventDispatchers|CreateEvent','Button|Event|BindEventtoOnClicked','Default|BindEventtoOnInventoryChanged','UserInterface|CreateWidget','Widget|AddChildtoUniformGrid','Appearance|SetBrushfromSoftTexture','Widget|SetIsEnabled']:
  n=call('get_node_type_pins',{'graph':g,'type_id':t});out[t]={'inputs':[(p['name'],p['type_id'],p['value']) for p in n['input_pins']],'outputs':[(p['name'],p['type_id']) for p in n['output_pins']]}
 return out
