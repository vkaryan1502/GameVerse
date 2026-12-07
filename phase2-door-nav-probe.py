import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/'
r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
 r['paths_api']={n:getattr(unreal.NavigationSystemV1,n).__doc__ for n in ['project_point_to_navigation','find_path_to_location_synchronously']}
 for a in s.get_all_level_actors():
  if isinstance(a,unreal.RecastNavMesh):
   a.set_editor_property('agent_height',180.0);a.set_editor_property('runtime_generation',unreal.RuntimeGenerationType.DYNAMIC)
   r['resolution']=[{'cell_size':p.get_editor_property('cell_size'),'cell_height':p.get_editor_property('cell_height'),'agent_max_step_height':p.get_editor_property('agent_max_step_height')} for p in a.get_editor_property('nav_mesh_resolution_params')]
 cls=unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C')
 r['door_class']=str(cls)
 if cls:
  a=s.spawn_actor_from_class(cls,unreal.Vector(-1380,1380,360),unreal.Rotator(yaw=90));a.set_actor_label('Facility_Door_Control_Lab');a.set_folder_path('Underground_City/Architecture/Doors')
  r['door_path']=a.get_path_name();r['bounds']=[v.to_tuple() for v in a.get_actor_bounds(False)]
  r['door_components']=[{'name':c.get_name(),'mesh':str(c.get_editor_property('static_mesh')),'location':c.get_editor_property('relative_location').to_tuple(),'scale':c.get_editor_property('relative_scale3d').to_tuple()} for c in a.get_components_by_class(unreal.StaticMeshComponent)]
  for n in ['bIsLocked','IsLocked','Locked','DoorWidth','OpenAngle']:
   try:r[n]=str(a.get_editor_property(n))
   except:pass
 unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation')
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-door-nav-probe.json','w').write(json.dumps(r,indent=2))
