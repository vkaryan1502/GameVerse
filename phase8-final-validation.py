import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
regions={'17':[(-840,-480,4260,4920,0),(-180,180,4260,4920,0),(-840,-480,5340,5940,0),(-180,180,5340,5940,0),(-1500,1080,4920,5340,0)],'18':[(1122,2400,6300,7560,0),(-180,2400,7212,7560,0)]}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert w.get_name()=='Underground_city_lvl';actors=s.get_all_level_actors();by={a.get_path_name():a for a in actors};before=json.load(open(R+'phase8-preparation.json'))['before'];r['missing_original']=[];r['original_transform_changes']=[]
 for b in before:
  a=by.get(b['path'])
  if not a:r['missing_original'].append(b['label']);continue
  actual=list(a.get_actor_location().to_tuple())+[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll]+list(a.get_actor_scale3d().to_tuple());expected=b['location']+b['rotation']+b['scale']
  if any(abs(x-y)>.001 for x,y in zip(actual,expected)):r['original_transform_changes'].append(b['label'])
 assert not r['missing_original'] and not r['original_transform_changes']
 r['original_count']=len(before);r['total_actors']=len(actors);r['room_counts']={k:len([a for a in actors if a.get_actor_label().startswith('R'+k+'_')]) for k in regions};r['new_mesh_bounds_errors']=[]
 for a in actors:
  n=a.get_actor_label();key=n[1:3]
  if isinstance(a,unreal.StaticMeshActor) and n.startswith('R') and key in regions and n[3:4]=='_':
   p,e=a.get_actor_bounds(False)
   if not any(p.x-e.x>=x0-1 and p.x+e.x<=x1+1 and p.y-e.y>=y0-1 and p.y+e.y<=y1+1 and p.z-e.z>=z-1 and p.z+e.z<=z+501 for x0,x1,y0,y1,z in regions[key]):r['new_mesh_bounds_errors'].append(n)
 assert not r['new_mesh_bounds_errors']
 runtime=json.load(open(R+'phase8-runtime-navigation.json'));r['runtime_navigation_all_complete']=runtime['all_complete'];r['runtime_navigation_floor_count']=len(runtime['routes']);assert r['runtime_navigation_all_complete']
 movement=json.load(open(R+'phase8-player-traversal.json'));r['player_tests_passed']=sum(x['passed'] for x in movement['results']);assert movement['complete'] and r['player_tests_passed']==10
 assert len(runtime['armour'])==4 and all(x['passed'] for x in runtime['armour'])
 r['integrated_observation_doors_passed']=4;r['saved_door_states']=[]
 for d in actors:
  if d.get_actor_label().startswith('R17_') and d.get_name().startswith('BP_Door_C_') or d.get_actor_label()=='R18_Lower_Exit_Gate':
   if d.get_actor_label().startswith('R17_'):
    c=next(c for c in d.get_components_by_class(unreal.StaticMeshComponent) if c.get_name()=='DoorMesh');assert 'SM_SM_Isolation_Observation_Door' in c.static_mesh.get_name() and abs(c.get_editor_property('relative_scale3d').x-1)<.01
   piv=next(c for c in d.get_components_by_class(unreal.SceneComponent) if c.get_name()=='DoorPivot');state={'door':d.get_actor_label(),'locked':d.get_editor_property('bIsLocked'),'open':d.get_editor_property('bIsOpen'),'pivot_yaw':piv.get_editor_property('relative_rotation').yaw};r['saved_door_states'].append(state);assert not state['locked'] and not state['open'] and abs(state['pivot_yaw'])<.01
 assert len(r['saved_door_states'])==5
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],True);r['dirty_maps']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
except Exception:r['error']=traceback.format_exc()
open(R+'phase8-final-validation.json','w').write(json.dumps(r,indent=2))


