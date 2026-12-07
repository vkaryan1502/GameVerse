import unreal,json
assert unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_name()=='Underground_city_lvl'
unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-1500,-6300,880),unreal.Rotator(-2,90,0))
