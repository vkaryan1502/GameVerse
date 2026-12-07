import unreal,json
R='C:/Users/vk285/Documents/New folder/'
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()
open(R+'reference-clean-editor-relaunch.json','w').write(json.dumps({'saved_state_clean':True,'graceful_exit_requested':True},indent=2))
unreal.SystemLibrary.quit_editor()
