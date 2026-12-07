import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(0,2350,2650),unreal.Rotator(pitch=-53,yaw=-90),'')
report={'map':'/Game/Maps/LVL_Z13_ContainmentHall','saved':unreal.EditorLoadingAndSavingUtils.save_map(world,'/Game/Maps/LVL_Z13_ContainmentHall'),'actors':len(unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors())}
(R/'z13-final-save.json').write_text(json.dumps(report,indent=2))
