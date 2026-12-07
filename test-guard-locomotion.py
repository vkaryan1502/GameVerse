import unreal,json,time,traceback,math
ROOT='C:/Users/vk285/Documents/New folder/'
r={'samples':[]}
def save():open(ROOT+'guard-locomotion-runtime-check.json','w').write(json.dumps(r,indent=2))
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();guards=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'));guard=guards[0];mesh=guard.get_component_by_class(unreal.SkeletalMeshComponent);anim=mesh.get_anim_instance();movement=guard.get_component_by_class(unreal.CharacterMovementComponent);controller=guard.get_controller()
 mesh.set_editor_property('visibility_based_anim_tick_option',unreal.VisibilityBasedAnimTickOption.ALWAYS_TICK_POSE_AND_REFRESH_BONES);controller.get_editor_property('brain_component').restart_logic();start=unreal.GameplayStatics.get_time_seconds(world);last=-1;stopped=False;real=time.monotonic()
 def tick(delta):
  global last,stopped,handle
  try:
   elapsed=unreal.GameplayStatics.get_time_seconds(world)-start
   if elapsed>=5 and not stopped:
    stopped=True;controller.get_editor_property('brain_component').stop_logic('Locomotion stop verification');controller.stop_movement();movement.stop_movement_immediately()
   if elapsed-last>=0.1:
    last=elapsed;vel=guard.get_velocity();acc=movement.get_current_acceleration();f=mesh.get_socket_location('foot_l');pelvis=mesh.get_socket_location('pelvis')
    r['samples'].append({'time':round(elapsed,3),'phase':'stopped' if stopped else 'patrol','speed':round(math.hypot(vel.x,vel.y),3),'acceleration':round(math.sqrt(acc.x*acc.x+acc.y*acc.y+acc.z*acc.z),3),'ground_speed':round(anim.get_editor_property('GroundSpeed'),3),'should_move':anim.get_editor_property('ShouldMove'),'left_foot_to_pelvis':round(math.sqrt((f.x-pelvis.x)**2+(f.y-pelvis.y)**2+(f.z-pelvis.z)**2),3)});save()
   if elapsed>=6.5 or time.monotonic()-real>20:
    unreal.unregister_slate_post_tick_callback(handle);moving=[s for s in r['samples'] if s['speed']>10 and s['phase']=='patrol'];idle=[s for s in r['samples'] if s['phase']=='stopped' and s['time']>5.5]
    r['checks']={'moving_samples_present':bool(moving),'moving_without_acceleration_animates':any(s['acceleration']<0.1 and s['should_move'] for s in moving),'stopped_returns_to_idle':bool(idle) and all(not s['should_move'] for s in idle),'foot_pose_changes_while_moving':len({s['left_foot_to_pelvis'] for s in moving})>3};r['passed']=all(r['checks'].values());save()
  except Exception:
   unreal.unregister_slate_post_tick_callback(handle);r['error']=traceback.format_exc();save()
 handle=unreal.register_slate_post_tick_callback(tick)
except Exception:r['error']=traceback.format_exc()
save()


