import unreal,json
R='C:/Users/vk285/Documents/New folder/';o=unreal.get_default_object(unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings'));json.dump({'old':o.get_editor_property('bThrottleCPUWhenNotForeground')},open(R+'wall-gap-cpu.json','w'));o.set_editor_property('bThrottleCPUWhenNotForeground',False)
