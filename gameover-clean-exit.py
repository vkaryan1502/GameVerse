import unreal,json
R='C:/Users/vk285/Documents/New folder/'
o=unreal.get_default_object(unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings'));o.set_editor_property('bThrottleCPUWhenNotForeground',json.load(open(R+'gameover-cpu.json'))['old'])
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()
json.dump({'saved_clean':True},open(R+'gameover-final-clean.json','w'))
unreal.SystemLibrary.quit_editor()

