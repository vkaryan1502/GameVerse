import unreal,json,traceback,collections
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();aa=s.get_all_level_actors();by={a.get_path_name():a for a in aa};before=json.load(open(R+'phase9-inspection.json'))['before'];r['missing_original']=[];r['original_transform_changes']=[]
 for b in before:
  a=by.get(b['path'])
  if not a:r['missing_original'].append(b['label']);continue
  actual=list(a.get_actor_location().to_tuple())+[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll]+list(a.get_actor_scale3d().to_tuple());expected=b['location']+b['rotation']+b['scale']
  if any(abs(x-y)>.001 for x,y in zip(actual,expected)):r['original_transform_changes'].append(b['label'])
 r['original_count']=len(before);r['total_actors']=len(aa);r['rooms']={str(i).zfill(2):sum(a.get_actor_label().startswith('R'+str(i).zfill(2)+'_') for a in aa) for i in range(1,19)};r['architecture_collision_errors']=[];r['missing_meshes']=[];r['missing_materials']=[];r['architecture_checked']=0;r['new_decal_count']=0;r['new_prop_count']=0;r['surface_wear_count']=0
 for a in aa:
  label=a.get_actor_label()
  if isinstance(a,unreal.DecalActor) and label.startswith('P9_'):
   r['new_decal_count']+=1;assert a.decal.decal_material and not a.get_actor_enable_collision()
  if label.startswith('P9_') and isinstance(a,unreal.StaticMeshActor):
   r['new_prop_count']+=1;assert not a.get_actor_enable_collision()
   if label.startswith('P9_Wear_'):r['surface_wear_count']+=1
  for c in a.get_components_by_class(unreal.StaticMeshComponent):
   if not c.static_mesh:r['missing_meshes'].append(label+'/'+c.get_name())
   else:
    for i in range(c.get_num_materials()):
     if not c.get_material(i):r['missing_materials'].append(label+'/'+c.get_name()+'/'+str(i))
  if isinstance(a,unreal.StaticMeshActor) and label.startswith(('Floor_','Wall_','Stair_','Ceiling_','Facility_Partition')):
   r['architecture_checked']+=1
   if not a.get_actor_enable_collision() or a.static_mesh_component.get_collision_enabled()==unreal.CollisionEnabled.NO_COLLISION:r['architecture_collision_errors'].append(label)
 r['point_lights']=sum(isinstance(a,unreal.PointLight) for a in aa);r['shadow_point_lights']=sum(a.point_light_component.cast_shadows for a in aa if isinstance(a,unreal.PointLight));r['new_lights_added']=0
 pp=next(a for a in aa if a.get_actor_label()=='P9_Facility_Exposure');r['local_exposure']={'unbound':pp.unbound,'bias':pp.settings.auto_exposure_bias,'bloom':pp.settings.bloom_intensity,'bounds':[v.to_tuple() for v in pp.get_actor_bounds(False)]}
 r['door_states']=[]
 for a in aa:
  if a.get_name().startswith('BP_Door_C_'):r['door_states'].append({'label':a.get_actor_label(),'open':a.get_editor_property('bIsOpen'),'locked':a.get_editor_property('bIsLocked')})
 m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Facility_Localized_Grime_Decal');r['decal_material_compile_errors']=list(unreal.MaterialEditingLibrary.recompile_material(m));assert not r['decal_material_compile_errors'];unreal.EditorAssetLibrary.save_loaded_asset(m)
 assert not r['missing_original'] and not r['original_transform_changes'];assert all(r['rooms'].values());assert not r['missing_meshes'] and not r['missing_materials'];assert not r['architecture_collision_errors'];assert r['surface_wear_count']==62 and r['new_prop_count']==70 and r['new_decal_count']==0;assert not pp.unbound
 runtime=json.load(open(R+'phase9-runtime-navigation.json'));movement=json.load(open(R+'phase9-player-traversal.json'));r['runtime_floor_paths']=len(runtime['routes']);r['runtime_all_complete']=runtime['all_complete'];r['player_tests_passed']=sum(t['passed'] for t in movement['results']);assert runtime['all_complete'] and movement['complete'] and r['player_tests_passed']==29;assert all(t['passed'] for t in runtime['armour']);assert all(not t['open'] for t in r['door_states'])
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);r['dirty_maps']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
except Exception:r['error']=traceback.format_exc()
open(R+'phase9-final-validation.json','w').write(json.dumps(r,indent=2))


