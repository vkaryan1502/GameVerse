import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);checks=[]
for a in sub.get_all_level_actors():
 o,e=a.get_actor_bounds(False)
 if (o.x+e.x>-2820 and o.x-e.x<-240 and o.y+e.y>-2820 and o.y-e.y<-660 and o.z-e.z>=800 and e.z<100) or isinstance(a,unreal.Landscape):a.set_is_temporarily_hidden_in_editor(True)
for y in [-2700,-2400,-2100,-1800,-1500,-1200,-900]:
 hit=unreal.SystemLibrary.line_trace_single(w,unreal.Vector(-1530,y,390),unreal.Vector(-1530,y,330),unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE);checks.append({'y':y,'floor_support':hit is not None})
camera=sub.spawn_actor_from_class(unreal.CameraActor,unreal.Vector(-1530,-3550,2400),unreal.Rotator(pitch=-51,yaw=90));camera.set_actor_label('R03_Z13_Comparison_Camera');camera.set_folder_path('Facility/Room03_AnimalLaboratory');camera.camera_component.set_field_of_view(65)
saved=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
unreal.AutomationLibrary.take_high_res_screenshot(1536,1024,str(R/'Room03_Z13_Rebuilt.png'),camera=camera,force_game_view=False)
(R/'room03-validation.json').write_text(json.dumps({'saved':saved,'central_aisle_floor_checks':checks},indent=2))
