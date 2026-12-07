import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
 a=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='R07_Pump_Motor');p=a.get_actor_location();p.z=240;a.set_actor_location(p,False,False)
 r['pump_location']=p.to_tuple()
except Exception:r['error']=traceback.format_exc()
open(R+'phase5-room07-alignment.json','w').write(json.dumps(r,indent=2))
