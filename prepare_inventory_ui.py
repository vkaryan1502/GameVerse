import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 inv={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory'};slot={'refPath':'/Game/UI/WBP_InventorySlot.WBP_InventorySlot'};player={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'};st={'refPath':'/Game/Blueprints/Structs/ST_InventoryItem.ST_InventoryItem'}
 specs=[(inv,{'SelectedItemIndex':'int','UIBuilt':'bool'}, {'ItemGrid':'UniformGridPanel','DetailName':'TextBlock','DetailDescription':'TextBlock','DetailQuantity':'TextBlock','StatusText':'TextBlock','VitalsText':'TextBlock','DetailIcon':'Image','UseButton':'Button','DropButton':'Button','CloseButton':'Button'}),(slot,{'ItemIndex':'int','UIBuilt':'bool'},{'SlotButton':'Button'}),(player,{'IsInventoryOpen':'bool'},{})]
 for bp,prims,objs in specs:
  for n,t in prims.items():call('add_variable',{'blueprint':bp,'name':n,'type_name':t})
  for n,t in objs.items():call('add_object_variable',{'blueprint':bp,'name':n,'object_class':{'refPath':'/Script/UMG.'+t}})
 call('add_struct_variable',{'blueprint':inv,'name':'SelectedItem','struct_type':st})
 call('add_struct_variable',{'blueprint':slot,'name':'ItemData','struct_type':st})
 call('add_object_variable',{'blueprint':slot,'name':'ParentInventory','object_class':{'refPath':inv['refPath']+'_C'}})
 call('add_object_variable',{'blueprint':player,'name':'InventoryWidget','object_class':{'refPath':inv['refPath']+'_C'}})
 for bp,fs in [(inv,['BuildInventoryUI','InitializeInventory','SelectItem','UpdateDetails','UseSelectedItem','DropSelectedItem','CloseInventory','UpdateVitals']),(slot,['InitializeSlot','SelectSlot']),(player,['ToggleInventory','CloseInventory'])]:
  for f in fs:call('add_function_graph',{'blueprint':bp,'graph_name':f})
 for bp,f,params in [(inv,'SelectItem',[('Index','int',True)]),(slot,'InitializeSlot',[('Index','int',True)])]:
  for n,t,i in params:call('add_function_param',{'graph':{'refPath':bp['refPath']+':'+f},'param_name':n,'param_type':t,'input_param':i})
 call('add_struct_function_param',{'graph':{'refPath':slot['refPath']+':InitializeSlot'},'param_name':'Data','struct_type':st,'input_param':True})
 call('add_object_function_param',{'graph':{'refPath':slot['refPath']+':InitializeSlot'},'param_name':'Parent','object_class':{'refPath':inv['refPath']+'_C'},'input_param':True})
 for bp in [slot,inv,player]:call('compile_blueprint',{'blueprint':bp})
 return {'prepared':True}
