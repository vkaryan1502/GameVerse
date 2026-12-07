import unreal,json
cls=unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings');p=unreal.get_default_object(cls);old=p.get_editor_property('bThrottleCPUWhenNotForeground');json.dump({'old':old},open('C:/Users/vk285/Documents/New folder/placement-cpu.json','w'));p.set_editor_property('bThrottleCPUWhenNotForeground',False)
