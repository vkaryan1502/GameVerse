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
  dest=r/'BP_Pistol_before_player_socket_fix.uasset'
  if not dest.exists():shutil.copy2(src,dest)
  bp=u.load_asset(path)
  for name in ['TryEquip']:
   g=u.load_object(None,path+':'+name)
   count=0
   for n in B.find_nodes(g):
    i=B._get_node_info(n)
    kind=i.type_id.split('|')[-1]
    inputs={'SetActorRelativeRotation':('NewRelativeRotation',['Pitch','Yaw','Roll']),'SetActorRelativeLocation':('NewRelativeLocation',['X','Y','Z'])}
    if kind not in inputs:continue
    pin_name,axes=inputs[kind]
    source=next(p for p in i.input_pins if p.name==pin_name).connected_pins[0].node
    pins={p.name:p for p in B._get_node_info(source).input_pins}
    for axis in axes:
     B.set_pin_value(pins[axis].pin_id,'0.0')
     assert abs(float(B.get_pin_value(pins[axis].pin_id)))<0.001
    count+=1
   assert count==2
   out[name]=count
  B.compile_blueprint(bp,True)
  assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
  out['saved']=True
 except:out['error']=traceback.format_exc()
 (r/'player-socket-fix.json').write_text(json.dumps(out,indent=2))
handle=u.register_slate_post_tick_callback(apply)
if L.is_in_play_in_editor():L.editor_request_end_play()

