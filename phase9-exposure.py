import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);a=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='P9_Facility_Exposure');a.set_actor_location(unreal.Vector(500,600,650),False,False);a.set_actor_scale3d(unreal.Vector(38,78,8.5));a.set_editor_property('unbound',False);a.set_editor_property('blend_radius',200.0);a.set_editor_property('priority',1.0);q=a.settings
 for prop,val in [('override_auto_exposure_bias',True),('auto_exposure_bias',-.85),('override_bloom_intensity',True),('bloom_intensity',.15),('override_auto_exposure_speed_up',True),('auto_exposure_speed_up',2.0),('override_auto_exposure_speed_down',True),('auto_exposure_speed_down',1.0)]:q.set_editor_property(prop,val)
 a.set_editor_property('settings',q);r['bounds']=[v.to_tuple() for v in a.get_actor_bounds(False)];r['exposure_bias']=a.settings.auto_exposure_bias;r['unbound']=a.unbound;w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'phase9-exposure.json','w').write(json.dumps(r,indent=2))
