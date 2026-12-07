import unreal as u
p='/Game/Maps/LVL_LuxuryMansionEstate'
l=u.get_editor_subsystem(u.LevelEditorSubsystem)
assert l.load_level(p) if u.EditorAssetLibrary.does_asset_exist(p) else l.new_level(p)
u.get_editor_subsystem(u.UnrealEditorSubsystem).set_level_viewport_camera_info(u.Vector(-350,-650,520),u.Rotator(pitch=-30,yaw=61))
