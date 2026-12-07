import unreal,json,traceback
ROOT='C:/Users/vk285/Documents/New folder/'
r={}
try:
 actors=unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()
 r['guards']=[{'path':a.get_path_name(),'location':str(a.get_actor_location()),'patrol':[str(x) for x in a.get_editor_property('PatrolPoints')]} for a in actors if a.get_class().get_name()=='BP_Guard_C']
 r['animation_notify_api']=[n for n in dir(unreal.AnimationLibrary) if 'notif' in n.lower()]
 m=unreal.load_asset('/Game/Characters/Mannequins/Anims/Unarmed/Attack/MM_Attack_01_Montage')
 for name in ['get_animation_notify_events','get_animation_notify_event_names']:
  try:r[name]=str(getattr(unreal.AnimationLibrary,name)(m))
  except Exception as e:r[name]=str(e)
 try:r['notifies']=str(m.get_editor_property('notifies'))
 except Exception as e:r['notifies_error']=str(e)
 r['guard_cdo_functions']=[n for n in dir(unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'))) if 'stealth' in n.lower()]
except Exception:r['error']=traceback.format_exc()
open(ROOT+'guard-editor-inspection.json','w').write(json.dumps(r,indent=2))
