import unreal,json,pathlib
unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl')
R=pathlib.Path('C:/Users/vk285/Documents/New folder');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();out={'restored':[],'verified':[]}
for a in sub.get_all_level_actors():
 label=a.get_actor_label();o,e=a.get_actor_bounds(False)
 is_roof=('ceiling' in label.lower() or 'roof' in label.lower())
 if is_roof:
  a.modify();a.set_is_temporarily_hidden_in_editor(False);a.set_actor_hidden_in_game(False);a.set_actor_enable_collision(True)
  for c in a.get_components_by_class(unreal.StaticMeshComponent):c.set_visibility(True);c.set_hidden_in_game(False);c.set_collision_profile_name('BlockAll');c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
  out['restored'].append(label)
 # Undo temporary architectural cutaways made for room comparison views.
 if label.startswith('Facility_Crown_') or label.startswith('Wall_'):
  a.set_is_temporarily_hidden_in_editor(False)
for name,points,z in [('Room02',[(700,-6200),(1140,-5310),(1600,-4500)],1400),('Room03',[(-2400,-2400),(-1530,-1740),(-600,-1100)],860)]:
 for x,y in points:
  hit=unreal.SystemLibrary.line_trace_single(world,unreal.Vector(x,y,z-50),unreal.Vector(x,y,z+100),unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE);out['verified'].append({'room':name,'point':[x,y],'roof_collision':hit is not None})
out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False)
(R/'restored-room-roofs-result.json').write_text(json.dumps(out,indent=2))

