import unreal,json
R='C:/Users/vk285/Documents/New folder/'
cls=unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings');o=unreal.get_default_object(cls);json.dump({'old':o.get_editor_property('bThrottleCPUWhenNotForeground')},open(R+'heal-cpu.json','w'));o.set_editor_property('bThrottleCPUWhenNotForeground',False)
json.dump({'ready':True},open(R+'heal-bridge-ready.json','w'))
