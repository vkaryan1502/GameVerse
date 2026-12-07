import unreal as u,json
u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_end_play()
open('C:/Users/vk285/Documents/New folder/play-api.json','w').write(json.dumps([x for x in dir(u.LevelEditorSubsystem) if 'play' in x]))
