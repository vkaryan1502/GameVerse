import unreal,json,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={}
try:
 bp=unreal.load_asset('/Game/Blueprints/Characters/BP_Player');g=unreal.load_object(None,bp.get_path_name()+':Interact');entry=next(n for n in BT.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry');ei=BT._get_node_info(entry);out=next(p for p in ei.output_pins if p.type_id=='Exec');old=list(out.connected_pins)
 call=BT.create_node(g,'CallFunction|TryInteractNearbyItem',unreal.IntPoint(200,-250));ci=BT._get_node_info(call);branch=BT.create_node(g,'Utilities|FlowControl|Branch',unreal.IntPoint(450,-100));bi=BT._get_node_info(branch)
 for target in old:BT.break_pins(out.pin_id,target)
 BT.connect_pins(out.pin_id,next(p for p in ci.input_pins if p.type_id=='Exec').pin_id)
 BT.connect_pins(next(p for p in ci.output_pins if p.type_id=='Exec').pin_id,next(p for p in bi.input_pins if p.type_id=='Exec').pin_id)
 BT.connect_pins(next(p for p in ci.output_pins if p.name=='Handled').pin_id,next(p for p in bi.input_pins if p.name=='Condition').pin_id)
 for target in old:BT.connect_pins(next(p for p in bi.output_pins if p.name=='else').pin_id,target)
 BT.compile_blueprint(bp);r['status']=str(bp.get_editor_property('status'));r['interaction']='Displayed nearby item consumes existing interaction; original trace remains fallback'
except Exception:r['error']=traceback.format_exc()
open('C:/Users/vk285/Documents/New folder/nearby-item-input-wiring.json','w').write(json.dumps(r,indent=2))
