import unreal,json
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 cls=unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings');assert cls;p=unreal.get_default_object(cls);r['old_background_throttle']=p.get_editor_property('bThrottleCPUWhenNotForeground');p.set_editor_property('bThrottleCPUWhenNotForeground',False)
except Exception as e:r['error']=str(e)
open(R+'reference-temporary-profile-settings.json','w').write(json.dumps(r,indent=2))

