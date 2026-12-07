import unreal,json
R='C:/Users/vk285/Documents/New folder/';s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors();r={'actors':[],'dirty_maps':[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]};sm=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
for a in aa:
 label=a.get_actor_label()
 if not (label.startswith('R') and ('Equipment' in label or 'Storage' in label or 'Chair' in label or 'Chair_01' in str(a) or 'PH_' in label)):continue
 o,e=a.get_actor_bounds(False);rec={'label':label,'position':list(a.get_actor_location().to_tuple()),'bounds':[[o.x-e.x,o.y-e.y,o.z-e.z],[o.x+e.x,o.y+e.y,o.z+e.z]],'collision':a.get_actor_enable_collision(),'meshes':[]}
 for c in a.get_components_by_class(unreal.StaticMeshComponent):
  if c.static_mesh:rec['meshes'].append({'name':c.get_name(),'asset':c.static_mesh.get_path_name(),'enabled':str(c.get_collision_enabled()),'profile':str(c.get_collision_profile_name()),'simple_shapes':sm.get_simple_collision_count(c.static_mesh),'complexity':str(c.static_mesh.get_editor_property('body_setup').get_editor_property('collision_trace_flag'))})
 r['actors'].append(rec)
json.dump(r,open(R+'prop-repair-inspection.json','w'),indent=2)
o=unreal.get_default_object(unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings'));o.set_editor_property('bThrottleCPUWhenNotForeground',False)
