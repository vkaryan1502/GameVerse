import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 r['loaded']=str(unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl'))
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-reload.json','w').write(json.dumps(r,indent=2))
