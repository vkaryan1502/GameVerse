import unreal,json
R='C:/Users/vk285/Documents/New folder/'
cls=unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings');o=unreal.get_default_object(cls);o.set_editor_property('bThrottleCPUWhenNotForeground',json.load(open(R+'minimap-cpu.json'))['old'])
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl');unreal.EditorLevelLibrary.editor_set_game_view(True)
exec(compile(open(R+'map-gate-inspect-after.py').read(),R+'map-gate-inspect-after.py','exec'))
exec(compile(open(R+'map-gate-components.py').read(),R+'map-gate-components.py','exec'))
