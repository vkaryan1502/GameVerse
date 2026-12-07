import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['counts']={};aa=s.get_all_level_actors();r['total']=len(aa);r['ref_actor_count']=sum('_Ref_' in a.get_actor_label() for a in aa);r['classes']={n:sum(a.get_class().get_name()==n for a in aa) for n in ['PointLight','SpotLight','StaticMeshActor']};r['missing_mesh']=[];r['missing_material']=[];r['architecture_collision_errors']=[];r['protected_transform_changes']=[]
 by={a.get_path_name():a for a in aa}
 for b in json.load(open(R+'reference-rework-inspection.json'))['before']:
  if b['label'].startswith(('Floor_','Wall_','Ceiling_','Stair_','Facility_Partition')) or b['label'] in ['Landscape','PlayerStart']:
   a=by.get(b['path']);assert a,b['label'];act=list(a.get_actor_location().to_tuple())+[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll]+list(a.get_actor_scale3d().to_tuple());exp=b['location']+b['rotation']+b['scale']
   if any(abs(x-y)>.001 for x,y in zip(act,exp)):r['protected_transform_changes'].append(b['label'])
 for a in aa:
  if isinstance(a,unreal.StaticMeshActor):
   c=a.static_mesh_component
   if not c.static_mesh:r['missing_mesh'].append(a.get_actor_label())
   for i in range(c.get_num_materials()):
    if not c.get_material(i):r['missing_material'].append(a.get_actor_label())
   if a.get_actor_label().startswith(('Floor_','Wall_','Ceiling_','Stair_','Facility_Partition')) and (not a.get_actor_enable_collision() or c.get_collision_enabled()==unreal.CollisionEnabled.NO_COLLISION):r['architecture_collision_errors'].append(a.get_actor_label())
 assert not r['protected_transform_changes'] and not r['missing_mesh'] and not r['missing_material'] and not r['architecture_collision_errors'];unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation');r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-preplay-validation.json','w').write(json.dumps(r,indent=2))
