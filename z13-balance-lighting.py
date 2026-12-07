import unreal,json
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
 if isinstance(a,unreal.PointLight):a.point_light_component.set_intensity(a.point_light_component.intensity*0.025)
 if a.get_actor_label().startswith('Ceiling_') and not a.get_actor_label().startswith('Ceiling_Cool'):a.set_is_temporarily_hidden_in_editor(True)
p=sub.spawn_actor_from_class(unreal.PostProcessVolume,unreal.Vector());p.set_actor_label('Z13_Exposure_Control');p.set_editor_property('unbound',True)
s=p.get_editor_property('settings');s.set_editor_property('override_auto_exposure_min_brightness',True);s.set_editor_property('override_auto_exposure_max_brightness',True);s.set_editor_property('auto_exposure_min_brightness',1.0);s.set_editor_property('auto_exposure_max_brightness',1.0);p.set_editor_property('settings',s)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(0,1850,2150),unreal.Rotator(pitch=-53,yaw=-90),'')
unreal.EditorLoadingAndSavingUtils.save_map(world,'/Game/Maps/LVL_Z13_ContainmentHall')
open('C:/Users/vk285/Documents/New folder/z13-lighting-result.json','w').write(json.dumps({'saved':True}))
