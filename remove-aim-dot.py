import unreal as u,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
bp=u.load_asset('/Game/UI/WBP_GameplayHUD');base=bp.get_path_name();r={}
for name in ['BuildCenterDot','UpdateAimDot']:
 g=u.load_object(None,base+':'+name)
 if g:
  for n in B.find_nodes(g):
   if n.get_class().get_name()=='K2Node_FunctionEntry':
    for p in B._get_node_info(n).output_pins:
     if p.type_id=='Exec':
      for q in list(p.connected_pins):B.break_pins(p.pin_id,q)
  r[name]='disabled'
B.compile_blueprint(bp,True);r['saved']=u.EditorAssetLibrary.save_loaded_asset(bp,False)
open('C:/Users/vk285/Documents/New folder/remove-aim-dot-result.json','w').write(json.dumps(r,indent=2))
