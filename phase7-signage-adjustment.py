import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();a=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='R13_Room_ID');a.set_actor_location(unreal.Vector(780,4635,440),False,False);a.text_render.set_world_size(16);r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],True)
except Exception:r['error']=traceback.format_exc()
open(R+'phase7-signage-adjustment.json','w').write(json.dumps(r,indent=2))
