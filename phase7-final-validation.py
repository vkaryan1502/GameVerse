import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
regions={'13':[(480,1080,4620,5340,0)],'14':[(-180,1098,6300,7188,0)],'15':[(-2160,-1800,-660,720,360),(-1350,-540,-660,645,360),(-675,1380,3000,3810,0),(1005,1815,2760,4110,0)],'16':[(1380,2190,3810,6300,0),(480,840,5340,6300,0)]}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert w.get_name()=='Underground_city_lvl';actors=s.get_all_level_actors();by={a.get_path_name():a for a in actors};before=json.load(open(R+'phase7-preparation.json'))['before'];r['missing_original']=[];r['original_transform_changes']=[]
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
 runtime=json.load(open(R+'phase7-runtime-navigation.json'));r['runtime_navigation_all_complete']=runtime['all_complete'];r['runtime_navigation_floor_count']=len(runtime['routes']);assert r['runtime_navigation_all_complete']
 movement=json.load(open(R+'phase7-player-traversal.json'));r['player_tests_passed']=sum(x['passed'] for x in movement['results']);assert movement['complete'] and r['player_tests_passed']==12
 d=next(a for a in actors if a.get_actor_label()=='R15_A_Security_Door');r['saved_checkpoint_state']={'locked':d.get_editor_property('bIsLocked'),'open':d.get_editor_property('bIsOpen'),'pivot':[str(c.get_editor_property('relative_rotation')) for c in d.get_components_by_class(unreal.SceneComponent) if c.get_name()=='DoorPivot']};assert not r['saved_checkpoint_state']['locked'] and not r['saved_checkpoint_state']['open']
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],True);r['dirty_maps']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
except Exception:r['error']=traceback.format_exc()
open(R+'phase7-final-validation.json','w').write(json.dumps(r,indent=2))
