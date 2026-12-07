import unreal,json,pathlib,math
R=pathlib.Path('C:/Users/vk285/Documents/New folder');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();report={'checks':[]}
for side in [-1,1]:
 a=sub.spawn_actor_from_class(unreal.PointLight,unreal.Vector(side*420,1250,550));a.set_actor_label('Z13C_Stair_And_Door_Readability');a.set_folder_path('Lighting');a.point_light_component.set_light_color(unreal.LinearColor(.65,.73,.85));a.point_light_component.set_intensity(45);a.point_light_component.set_attenuation_radius(1000);a.point_light_component.set_cast_shadows(False)
for a in sub.get_all_level_actors():
 if a.get_actor_label()=='Reference_Overview_Camera':
  a.set_actor_location(unreal.Vector(0,2050,2450),False,True);a.set_actor_rotation(unreal.Rotator(pitch=-53,yaw=-90),True)
 # Restore readability of both red door fronts in the temporary comparison view.
 if a.get_actor_label().startswith('Front_Wall_'):a.set_is_temporarily_hidden_in_editor(True)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(0,2050,2450),unreal.Rotator(pitch=-53,yaw=-90),'')
# Trace only below props/above floor to check continuous floor support on the principal circulation paths.
for x,y in [(0,700),(0,-450),(-650,-60),(650,-60),(-600,350),(600,350),(0,950),(-250,-620),(250,-620)]:
 hit=unreal.SystemLibrary.line_trace_single(world,unreal.Vector(x,y,270),unreal.Vector(x,y,200),unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE);report['checks'].append({'location':[x,y],'floor_support':hit is not None})
report['saved']=unreal.EditorLoadingAndSavingUtils.save_map(world,'/Game/Maps/LVL_Z13_ContainmentHall')
report['screenshot_api']=str(unreal.AutomationLibrary.take_high_res_screenshot.__doc__)
(R/'z13-correction-pass-c-result.json').write_text(json.dumps(report,indent=2))
