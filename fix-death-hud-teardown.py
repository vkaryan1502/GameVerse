import unreal,json,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={};bp=unreal.load_asset('/Game/UI/WBP_GameplayHUD')
try:
 for name,member in [('UpdateStamina','StaminaReference'),('UpdateInventory','InventoryReference')]:
  g=unreal.load_object(None,bp.get_path_name()+':'+name);entry=next(n for n in BT.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry');ei=BT._get_node_info(entry);eo=next(p for p in ei.output_pins if p.type_id=='Exec');targets=list(eo.connected_pins)
  getter=BT.create_node(g,'Variables|Default|Get'+member,unreal.IntPoint(0,-250));gi=BT._get_node_info(getter)
  validator=unreal.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node('/Script/Engine.KismetSystemLibrary:IsValid');vi=BT._get_node_info(validator)
  branch=BT.create_node(g,'Utilities|FlowControl|Branch',unreal.IntPoint(200,-150));bi=BT._get_node_info(branch)
  BT.connect_pins(gi.output_pins[0].pin_id,next(p for p in vi.input_pins if p.name=='Object').pin_id)
  BT.connect_pins(vi.output_pins[0].pin_id,next(p for p in bi.input_pins if p.name=='Condition').pin_id)
  for t in targets:BT.break_pins(eo.pin_id,t)
  BT.connect_pins(eo.pin_id,next(p for p in bi.input_pins if p.type_id=='Exec').pin_id)
  for t in targets:BT.connect_pins(next(p for p in bi.output_pins if p.name=='then').pin_id,t)
  r[name]='Retained existing graph; protected invalid reference during world teardown'
 BT.compile_blueprint(bp);r['status']=str(bp.get_editor_property('status'))
except Exception:r['error']=traceback.format_exc()
open('C:/Users/vk285/Documents/New folder/death-hud-teardown-fix.json','w').write(json.dumps(r,indent=2))
