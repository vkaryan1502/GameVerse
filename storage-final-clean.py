import unreal,json
R='C:/Users/vk285/Documents/New folder/'
o=unreal.get_default_object(unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings'));o.set_editor_property('bThrottleCPUWhenNotForeground',json.load(open(R+'storage-cpu.json'))['old'])
assert not unreal.EditorLevelLibrary.get_pie_worlds(False)
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()
json.dump({'saved_clean':True,'preference_restored':o.get_editor_property('bThrottleCPUWhenNotForeground'),'exit_requested':True},open(R+'storage-final-clean.json','w'),indent=2)
unreal.SystemLibrary.quit_editor()
