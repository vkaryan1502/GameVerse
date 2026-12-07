import unreal as u,json,pathlib,traceback,shutil
from editor_toolset.toolsets.object import ObjectTools as O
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
  dest=r/'BP_Pistol_before_grip_alignment.uasset'
  if not dest.exists():shutil.copy2(src,dest)
  bp=u.load_asset(path)
  cdo=u.get_default_object(u.load_class(None,path+'_C'))
  keys=['AttachmentLocation','AttachmentRotation','MuzzleOffset']
  out['old']=O.get_properties(cdo,keys)
  cdo.modify()
  O.set_properties(cdo,json.dumps({
   'AttachmentLocation':'(X=-120,Y=0,Z=155)',
   'AttachmentRotation':'(Pitch=-25,Yaw=0,Roll=0)',
   'MuzzleOffset':'(X=-10.8,Y=0,Z=-5.3)'
  }))
  B.compile_blueprint(bp,True)
  cdo=u.get_default_object(u.load_class(None,path+'_C'))
  out['new']=O.get_properties(cdo,keys)
  assert abs(cdo.get_editor_property('AttachmentLocation').z-155)<0.1
  assert abs(cdo.get_editor_property('AttachmentRotation').pitch+25)<0.1
  assert abs(cdo.get_editor_property('MuzzleOffset').x+10.8)<0.1
  assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
  out['saved']=True
 except:out['error']=traceback.format_exc()
 (r/'grip-save-result.json').write_text(json.dumps(out,indent=2))
handle=u.register_slate_post_tick_callback(apply)
if L.is_in_play_in_editor():L.editor_request_end_play()
