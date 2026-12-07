import unreal,json,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={}
try:
 bp=unreal.load_asset('/Game/Blueprints/Items/BP_ItemBase');g=unreal.load_object(None,bp.get_path_name()+':ConfigureWorldDrop');nodes=BT.find_nodes(g);entry=next(n for n in nodes if n.get_class().get_name()=='K2Node_FunctionEntry');seen=set();queue=[entry];reachable=[]
 while queue:
  n=queue.pop(0)
  if n.get_path_name() in seen:continue
  seen.add(n.get_path_name());reachable.append(n)
  for p in BT._get_node_info(n).output_pins:
   if p.type_id=='Exec':queue.extend(x.node for x in p.connected_pins)
 r['reachable_count']=len(reachable)
 for n in nodes:
  if BT._get_node_info(n).type_id.endswith('ConfigureNearbyPickup') and n.get_path_name() not in seen:
   r['removed_exact_misconnected_task_hook']=n.get_path_name();BT.delete_node(n)
 terminal=next(n for n in reachable if BT._get_node_info(n).type_id.lower().endswith('setcollisionresponsetochannel') and any(p.type_id=='Exec' and not p.connected_pins for p in BT._get_node_info(n).output_pins))
 n=BT.create_node(g,'CallFunction|ConfigureNearbyPickup',unreal.IntPoint(BT._get_node_info(terminal).position.x+300,BT._get_node_info(terminal).position.y));BT.connect_pins(next(p for p in BT._get_node_info(terminal).output_pins if p.type_id=='Exec').pin_id,next(p for p in BT._get_node_info(n).input_pins if p.type_id=='Exec').pin_id)
 r['actual_terminal']=terminal.get_path_name();r['hook']=n.get_path_name();BT.compile_blueprint(bp);r['status']=str(bp.get_editor_property('status'))
except Exception:r['error']=traceback.format_exc()
open('C:/Users/vk285/Documents/New folder/nearby-drop-hook-fix.json','w').write(json.dumps(r,indent=2))
