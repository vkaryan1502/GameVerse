import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();hidden=[];checks=[]
for a in sub.get_all_level_actors():
 o,e=a.get_actor_bounds(False)
 if o.x+e.x>480 and o.x-e.x<1800 and o.y+e.y>-6480 and o.y-e.y<-4140 and o.z-e.z>=1340 and e.z<150:
  a.set_is_temporarily_hidden_in_editor(True);hidden.append(a.get_actor_label())
for x,y in [(850,-6000),(1450,-6000),(1140,-5700),(1140,-5200),(850,-4500),(1450,-4500),(570,-5160)]:
 hit=unreal.SystemLibrary.line_trace_single(world,unreal.Vector(x,y,930),unreal.Vector(x,y,870),unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE);checks.append({'point':[x,y],'floor_support':hit is not None})
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(1140,-3400,2950),unreal.Rotator(pitch=-63,yaw=-90),'')
unreal.AutomationLibrary.take_high_res_screenshot(1536,1024,str(R/'Room02_Reference_Comparison.png'),force_game_view=False)
(R/'room02-validation.json').write_text(json.dumps({'temporary_roof_cutaway':hidden,'floor_checks':checks},indent=2))
