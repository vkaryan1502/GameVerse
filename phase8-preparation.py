import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert w.get_name()=='Underground_city_lvl'
 r['before']=[{'path':a.get_path_name(),'label':a.get_actor_label(),'folder':str(a.get_folder_path()),'location':a.get_actor_location().to_tuple(),'rotation':[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll],'scale':a.get_actor_scale3d().to_tuple()} for a in s.get_all_level_actors()]
 r['rooms']={}
 for label in ['Floor_Sleeping_Cell_NW','Floor_Sleeping_Cell_NE','Floor_Sleeping_Cell_SW','Floor_Sleeping_Cell_SE','Floor_Sleeping_Crosspassage','Floor_Lower_Central_Chamber']:
  a=next(a for a in s.get_all_level_actors() if a.get_actor_label()==label);p,e=a.get_actor_bounds(False);r['rooms'][label]={'centre':p.to_tuple(),'extent':e.to_tuple()}
 r['lights']=[{'name':a.get_actor_label(),'folder':str(a.get_folder_path()),'pos':a.get_actor_location().to_tuple()} for a in s.get_all_level_actors() if isinstance(a,unreal.PointLight)]
except Exception:r['error']=traceback.format_exc()
open(R+'phase8-preparation.json','w').write(json.dumps(r,indent=2))


