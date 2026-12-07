import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 r['world']=str(unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl'));unreal.EditorLevelLibrary.editor_set_game_view(True)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-reload.json','w').write(json.dumps(r,indent=2))






