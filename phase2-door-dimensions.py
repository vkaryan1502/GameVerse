import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
 for n in ['SM_Door','SM_DoorFrame']:
  m=unreal.load_asset('/Game/StarterContent/Props/'+n);b=m.get_bounding_box();r[n]={'min':b.min.to_tuple(),'max':b.max.to_tuple()}
 d=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='Facility_Door_Control_Lab')
 try:d.set_editor_property('bIsLocked',False);r['unlock']=str(d.get_editor_property('bIsLocked'))
 except Exception as e:r['unlock_error']=str(e)
 r['door_methods']=[n for n in dir(d) if any(k in n.lower() for k in ['unlock','open','interact'])]
 nav=next(a for a in s.get_all_level_actors() if isinstance(a,unreal.RecastNavMesh))
 p=nav.get_editor_property('nav_mesh_resolution_params')
 for v in p:v.set_editor_property('cell_size',10.0);v.set_editor_property('cell_height',5.0);v.set_editor_property('agent_max_step_height',45.0)
 nav.set_editor_property('nav_mesh_resolution_params',p)
 unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation')
 r['camera']=str(unreal.EditorLevelLibrary.get_level_viewport_camera_info())
 unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-1530,-6000,950),unreal.Rotator(pitch=-4,yaw=90,roll=0))
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-door-dimensions.json','w').write(json.dumps(r,indent=2))
