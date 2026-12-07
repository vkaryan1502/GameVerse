import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();aa=s.get_all_level_actors();by={a.get_actor_label():a for a in aa};r['doors']=[]
 for n in ['Facility_Door_Control_Lab','Facility_Door_Workshop_Exit','R15_A_Security_Door']:
  a=by[n];cs={c.get_name():c for c in a.get_components_by_class(unreal.StaticMeshComponent)};pv=cs['DoorMesh'].get_attach_parent();pv.set_relative_rotation(unreal.Rotator(),False,True)
  r['doors'].append({'label':n,'mesh':cs['DoorMesh'].static_mesh.get_path_name(),'frame':cs['DoorFrame'].static_mesh.get_path_name(),'closed':not a.get_editor_property('bIsOpen'),'yaw':pv.get_editor_property('relative_rotation').yaw})
  assert 'Solid_Security_Door' in r['doors'][-1]['mesh'] and 'Security_Door_Frame' in r['doors'][-1]['frame'] and r['doors'][-1]['closed']
 base=json.load(open(R+'placement-before.json'));allowed=set(json.load(open(R+'placement-applied.json'))['moved']);r['unexpected_changes']=[]
 for b in base:
  a=by[b['label']];p=list(a.get_actor_location().to_tuple());rot=a.get_actor_rotation();v=[rot.pitch,rot.yaw,rot.roll]
  if b['label'] not in allowed and (any(abs(x-y)>.001 for x,y in zip(p,b['location'])) or any(abs(x-y)>.001 for x,y in zip(v,b['rotation']))):r['unexpected_changes'].append(b['label'])
 assert not r['unexpected_changes'];assert len(aa)==len(base)
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);r['dirty_maps']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()];r['dirty_content']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()]
 r['player_tests']=json.load(open(R+'placement-player-traversal.json'));r['nav_complete']=json.load(open(R+'placement-runtime-navigation.json'))['all_complete'];assert r['player_tests']['complete'] and all(t['passed'] for t in r['player_tests']['results']) and r['nav_complete']
except Exception:r['error']=traceback.format_exc()
json.dump(r,open(R+'placement-final-validation.json','w'),indent=2)
