import unreal as u,pathlib,traceback,json,shutil
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
out={}
def apply(dt):
 if L.is_in_play_in_editor():return
 u.unregister_slate_post_tick_callback(handle)
 try:
  path='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'
  src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/Weapons/BP_Pistol.uasset')
  dest=r/'BP_Pistol_before_reference_angle.uasset'
  if not dest.exists():shutil.copy2(src,dest)
  bp=u.load_asset(path)
  for name in ['TryEquip','EquipGuard']:
   g=u.load_object(None,path+':'+name)
   count=0
   for n in B.find_nodes(g):
    i=B._get_node_info(n)
    if not i.type_id.endswith('|SetActorRelativeRotation'):continue
    source=next(p for p in i.input_pins if p.name=='NewRelativeRotation').connected_pins[0].node
    pins={p.name:p for p in B._get_node_info(source).input_pins}
    for k,v in {'Pitch':'-34.0','Roll':'-20.0'}.items():
     B.set_pin_value(pins[k].pin_id,v)
     assert abs(float(B.get_pin_value(pins[k].pin_id))-float(v))<0.001
    count+=1
   assert count==(1 if name=='TryEquip' else 2)
   out[name]=count
  B.compile_blueprint(bp,True)
  assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
  out['saved']=True
 except:out['error']=traceback.format_exc()
 (r/'grip-reference-save.json').write_text(json.dumps(out,indent=2))
handle=u.register_slate_post_tick_callback(apply)
if L.is_in_play_in_editor():L.editor_request_end_play()
