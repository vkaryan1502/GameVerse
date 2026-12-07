import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();aa=s.get_all_level_actors();by={a.get_path_name():a for a in aa};base=json.load(open(R+'reference-rework-inspection.json'))['before'];r['total_actors']=len(aa);r['rooms']={str(i).zfill(2):sum(a.get_actor_label().startswith('R'+str(i).zfill(2)+'_') for a in aa) for i in range(1,19)};r['protected_layout_changes']=[];r['protected_layout_checked']=0;r['architecture_collision_errors']=[];r['missing_meshes']=[];r['missing_materials']=[];r['door_states']=[]
 for b in base:
  if b['label'].startswith(('Floor_','Wall_','Ceiling_','Stair_','Facility_Partition')) or b['label'] in ['Landscape','PlayerStart']:
   r['protected_layout_checked']+=1;a=by.get(b['path']);assert a,b['label'];actual=list(a.get_actor_location().to_tuple())+[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll]+list(a.get_actor_scale3d().to_tuple());expected=b['location']+b['rotation']+b['scale']
   if any(abs(x-y)>.001 for x,y in zip(actual,expected)):r['protected_layout_changes'].append(b['label'])
 for a in aa:
  label=a.get_actor_label()
  for c in a.get_components_by_class(unreal.StaticMeshComponent):
   if not c.static_mesh:r['missing_meshes'].append(label+'/'+c.get_name())
   else:
    for i in range(c.get_num_materials()):
     if not c.get_material(i):r['missing_materials'].append(label+'/'+c.get_name())
  if isinstance(a,unreal.StaticMeshActor) and label.startswith(('Floor_','Wall_','Ceiling_','Stair_','Facility_Partition')) and (not a.get_actor_enable_collision() or a.static_mesh_component.get_collision_enabled()==unreal.CollisionEnabled.NO_COLLISION):r['architecture_collision_errors'].append(label)
  if a.get_name().startswith('BP_Door_C_'):
   c=next(c for c in a.get_components_by_class(unreal.StaticMeshComponent) if c.get_name()=='DoorMesh');r['door_states'].append({'label':label,'open':a.get_editor_property('bIsOpen'),'locked':a.get_editor_property('bIsLocked'),'mesh':c.static_mesh.get_path_name()})
 r['light_counts']={'point':sum(isinstance(a,unreal.PointLight) for a in aa),'spot':sum(isinstance(a,unreal.SpotLight) for a in aa)};movement=json.load(open(R+'reference-player-traversal.json'));navigation=json.load(open(R+'reference-runtime-navigation.json'));r['player_tests_passed']=sum(t['passed'] for t in movement['results']);r['navigation_floor_count']=len(navigation['routes']);r['all_navigation_complete']=navigation['all_complete'];r['door_mesh_runtime_passed']=all(t['passed'] for t in navigation['armour'])
 assert movement['complete'] and r['player_tests_passed']==29 and navigation['all_complete'] and r['door_mesh_runtime_passed'];assert not r['protected_layout_changes'] and not r['architecture_collision_errors'] and not r['missing_meshes'] and not r['missing_materials'];assert all(r['rooms'].values()) and len(r['door_states'])==8 and all(not d['open'] for d in r['door_states'])
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);r['dirty_maps']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()];unreal.EditorLevelLibrary.editor_set_game_view(True)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-final-validation.json','w').write(json.dumps(r,indent=2))
