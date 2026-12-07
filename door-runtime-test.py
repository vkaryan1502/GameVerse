import unreal,json,pathlib,time,traceback
R=pathlib.Path('C:/Users/vk285/Documents/New folder');s={'phase':'waiting','at':time.monotonic(),'tests':[]}
def tick(dt):
 try:
  ws=unreal.EditorLevelLibrary.get_pie_worlds(False)
  if not ws:return
  w=ws[0];p=unreal.GameplayStatics.get_player_character(w,0)
  if not p or unreal.GameplayStatics.get_time_seconds(w)<.7:return
  now=time.monotonic()
  if s['phase']=='waiting':
   ds=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C'));d=next(a for a in ds if not a.get_editor_property('bIsLocked'));s['door']=d;s['player']=p
   for guard in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C')):
    guard.set_actor_tick_enabled(False);unreal.SystemLibrary.clear_timer(guard,'PumpStealthAI');unreal.SystemLibrary.clear_timer(guard,'UpdateDetection')
   mesh=d.get_editor_property('DoorMesh');center=mesh.get_world_location();loc=d.get_actor_location();s['info']={'door':d.get_path_name(),'location':str(loc),'mesh_location':str(center),'forward':str(d.get_actor_forward_vector())};p.set_actor_location(loc-d.get_actor_forward_vector()*115+unreal.Vector(0,0,95),False,True);rot=unreal.MathLibrary.find_look_at_rotation(p.get_actor_location(),loc+unreal.Vector(0,0,100));p.get_controller().set_control_rotation(rot);p.set_actor_rotation(unreal.Rotator(yaw=rot.yaw),True);s.update(phase='open',at=now)
  elif s['phase']=='open' and now-s['at']>.5:
   d=s['door'];before=d.get_editor_property('bIsOpen');p.call_method('Interact',args=(p,));s['tests'].append({'name':'E interaction opens unlocked door','before':before,'after':d.get_editor_property('bIsOpen'),'passed':d.get_editor_property('bIsOpen')!=before});s.update(phase='close',at=now)
  elif s['phase']=='close' and now-s['at']>1.5:
   d=s['door'];p.call_method('Interact',args=(p,));s['tests'].append({'name':'E interaction closes same door','after':d.get_editor_property('bIsOpen'),'passed':not d.get_editor_property('bIsOpen')});s['complete']=True;s['passed']=all(t['passed'] for t in s['tests']);unreal.unregister_slate_post_tick_callback(h)
  (R/'door-runtime-test.json').write_text(json.dumps({k:v for k,v in s.items() if k not in ['door','player']},indent=2))
 except Exception:
  (R/'door-runtime-test.json').write_text(json.dumps({'error':traceback.format_exc()},indent=2));unreal.unregister_slate_post_tick_callback(h)
h=unreal.register_slate_post_tick_callback(tick)

