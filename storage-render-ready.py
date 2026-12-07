import unreal,json
R='C:/Users/vk285/Documents/New folder/';o=unreal.get_default_object(unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings'));o.set_editor_property('bThrottleCPUWhenNotForeground',False);unreal.EditorLevelLibrary.editor_set_game_view(True);json.dump({'render_ready':True},open(R+'storage-render-ready.json','w'))
