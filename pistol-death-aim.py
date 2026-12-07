import unreal as u, pathlib, json, traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
U='/Game/Blueprints/Characters/BP_Player.BP_Player'
out={}
def ep(n,output):
 i=B._get_node_info(n)
 return next(p for p in (i.output_pins if output else i.input_pins) if p.type_id=='Exec')
try:
 bp=u.load_asset(U)
 g=u.load_object(None,U+':Die')
 entry=next(n for n in B.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry')
 old=list(ep(entry,True).connected_pins)
 assert old
 if not any('StopPistolAim' in B._get_node_info(p.node).type_id for p in old):
  call=u.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node(U+'_C:StopPistolAim')
  call.set_node_pos(u.IntPoint(200,-220))
  for p in old:B.break_pins(ep(entry,True).pin_id,p)
  B.connect_pins(ep(entry,True).pin_id,ep(call,False).pin_id)
  for p in old:B.connect_pins(ep(call,True).pin_id,p)
  assert ep(call,False).connected_pins and len(ep(call,True).connected_pins)==len(old)
 B.compile_blueprint(bp,True)
 assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
 out['saved']=True
except:out['error']=traceback.format_exc()
(r/'pistol-death-aim-result.json').write_text(json.dumps(out,indent=2))
