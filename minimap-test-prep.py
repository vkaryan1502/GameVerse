import unreal,json
R='C:/Users/vk285/Documents/New folder/'
cls=unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings');o=unreal.get_default_object(cls);json.dump({'old':o.get_editor_property('bThrottleCPUWhenNotForeground')},open(R+'minimap-cpu.json','w'));o.set_editor_property('bThrottleCPUWhenNotForeground',False)
unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl')
exec(compile(open(R+'map-gate-components.py').read(),R+'map-gate-components.py','exec'))
