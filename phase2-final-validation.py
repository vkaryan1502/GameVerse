import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();actors=s.get_all_level_actors();by={a.get_path_name():a for a in actors}
 before=json.load(open(R+'facility-phase2-preparation.json'))['before'];r['missing_original']=[];r['changed_original_transforms']=[]
 for b in before:
  a=by.get(b['path'])
  if not a:r['missing_original'].append(b['label']);continue
  actual=list(a.get_actor_location().to_tuple())+[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll]+list(a.get_actor_scale3d().to_tuple());expected=b['location']+b['rotation']+b['scale']
  if any(abs(x-y)>.001 for x,y in zip(actual,expected)):r['changed_original_transforms'].append(b['label'])
 r['original_count']=len(before);r['total_actors']=len(actors);r['added_actors']=len(actors)-len(before);r['nav']={}
 nav=next(a for a in actors if isinstance(a,unreal.RecastNavMesh))
 for name in ['agent_radius','agent_height','runtime_generation','nav_mesh_resolution_params']:r['nav'][name]=str(nav.get_editor_property(name))
 r['nav']['resolution']=[{'cell_size':p.get_editor_property('cell_size'),'cell_height':p.get_editor_property('cell_height'),'step_height':p.get_editor_property('agent_max_step_height')} for p in nav.get_editor_property('nav_mesh_resolution_params')]
 r['navigation_building']=unreal.NavigationSystemV1.is_navigation_being_built(w)
 r['routes']=[];start=unreal.Vector(-1530,-5310,730)
 for a in actors:
  if a.get_actor_label().startswith('Floor_'):
   loc,e=a.get_actor_bounds(False);v=unreal.Vector(loc.x,loc.y,loc.z+e.z+10)
   if a.get_actor_label()=='Floor_Left_Middle_Chamber':v.x-=400
   if a.get_actor_label()=='Floor_Lower_Central_Chamber':v.x+=400
   path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,start,v,nav)
   r['routes'].append({'floor':a.get_actor_label(),'same_as_start':a.get_actor_label()=='Floor_Upper_Main','valid':path.is_valid(),'partial':path.is_partial(),'points':len(path.path_points)})
 r['doors']=[{'label':a.get_actor_label(),'locked':a.get_editor_property('bIsLocked'),'open':a.get_editor_property('bIsOpen')} for a in actors if a.get_actor_label().startswith('Facility_Door_')]
 assert not r['missing_original'] and not r['changed_original_transforms']
 assert all((t['valid'] and not t['partial']) or t['same_as_start'] for t in r['routes'])
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],True)
 r['dirty_maps']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
 unreal.SystemLibrary.execute_console_command(w,'DisableAllScreenMessages')
 s.clear_actor_selection_set()
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-final-validation.json','w').write(json.dumps(r,indent=2))
