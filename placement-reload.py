import unreal,json
R='C:/Users/vk285/Documents/New folder/'
cls=unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings');p=unreal.get_default_object(cls);p.set_editor_property('bThrottleCPUWhenNotForeground',json.load(open(R+'placement-cpu.json'))['old'])
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl');unreal.EditorLevelLibrary.editor_set_game_view(True)
json.dump({'reloaded':True},open(R+'placement-reload.json','w'))
