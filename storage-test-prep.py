import unreal,json
R='C:/Users/vk285/Documents/New folder/';o=unreal.get_default_object(unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings'));json.dump({'old':o.get_editor_property('bThrottleCPUWhenNotForeground')},open(R+'storage-cpu.json','w'));o.set_editor_property('bThrottleCPUWhenNotForeground',False)
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation')
