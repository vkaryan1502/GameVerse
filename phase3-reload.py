import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 r['world']=str(unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl'))
 r['game_view_available']=hasattr(unreal.EditorLevelLibrary,'editor_set_game_view')
 if r['game_view_available']:unreal.EditorLevelLibrary.editor_set_game_view(True)
 unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-1530,-6760,910),unreal.Rotator(pitch=-2,yaw=90,roll=0))
except Exception:r['error']=traceback.format_exc()
open(R+'phase3-reload.json','w').write(json.dumps(r,indent=2))
