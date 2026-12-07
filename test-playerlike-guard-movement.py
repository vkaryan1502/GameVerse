import unreal,json,time,math,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
r={'samples':[]}
def save():open(ROOT+'guard-playerlike-movement-runtime.json','w').write(json.dumps(r,indent=2))
def call(o,n,*args):return o.call_method(n,args=args)
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();guard=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'))[0];player=unreal.GameplayStatics.get_player_character(world,0);original_player=player.get_actor_transform();controller=guard.get_controller();movement=guard.get_component_by_class(unreal.CharacterMovementComponent);anim=guard.get_component_by_class(unreal.SkeletalMeshComponent).get_anim_instance()
 r['runtime_settings']=json.loads(OT.get_properties(movement,['navMovementProperties','maxAcceleration','brakingDecelerationWalking','rotationRate']))
 controller.get_editor_property('brain_component').stop_logic('Movement validation start');controller.stop_movement();movement.stop_movement_immediately();controller.get_editor_property('brain_component').restart_logic()
 start=unreal.GameplayStatics.get_time_seconds(world);last=-1;phase='patrol';real=time.monotonic();yaw0=None
 def tick(delta):
  global last,phase,handle,yaw0
  try:
   elapsed=unreal.GameplayStatics.get_time_seconds(world)-start
   if phase=='patrol' and elapsed>=3:
    phase='chase';origin=guard.get_actor_location();player.get_component_by_class(unreal.CharacterMovementComponent).disable_movement();call(player,'Heal',100.0)
    for angle in [0,90,180,270,45,135,225,315]:
     player.set_actor_location(unreal.Vector(origin.x+500*math.cos(math.radians(angle)),origin.y+500*math.sin(math.radians(angle)),origin.z),False,True);guard.set_actor_rotation(unreal.Rotator(0,angle,0),True)
     if call(guard,'EvaluateStealthSight'):break
    r['chase_initial_visibility']=call(guard,'EvaluateStealthSight')
    for i in range(24):call(guard,'UpdateStealthAI',0.1)
    r['initial_health']=player.get_editor_property('Health')
   if phase=='chase' and elapsed>=11:
    phase='stopped';controller.get_editor_property('brain_component').stop_logic('Movement validation stop');controller.stop_movement();movement.stop_movement_immediately()
   if elapsed-last>=0.025:
    last=elapsed;vel=guard.get_velocity();acc=movement.get_current_acceleration();forward=guard.get_actor_forward_vector();speed=math.hypot(vel.x,vel.y);dot=(forward.x*vel.x+forward.y*vel.y)/speed if speed>1 else 1.0;gp=guard.get_actor_location();pp=player.get_actor_location();distance=math.sqrt((gp.x-pp.x)**2+(gp.y-pp.y)**2+(gp.z-pp.z)**2)
    r['samples'].append({'time':round(elapsed,3),'phase':phase,'speed':round(speed,3),'acceleration':round(math.sqrt(acc.x*acc.x+acc.y*acc.y+acc.z*acc.z),3),'should_move':anim.get_editor_property('ShouldMove'),'facing_velocity_dot':round(dot,3),'yaw':round(guard.get_actor_rotation().yaw,3),'distance':round(distance,3),'state':str(guard.get_editor_property('AIState')),'health':player.get_editor_property('Health')});save()
   if elapsed>=12.2 or time.monotonic()-real>35:
    unreal.unregister_slate_post_tick_callback(handle);moving=[s for s in r['samples'] if s['phase']=='patrol' and s['speed']>10];chase=[s for s in r['samples'] if s['phase']=='chase'];idle=[s for s in r['samples'] if s['phase']=='stopped' and s['time']>11.5]
    r['checks']={'path_acceleration_enabled':r['runtime_settings']['navMovementProperties']['bUseAccelerationForPaths'],'player_acceleration_value':r['runtime_settings']['maxAcceleration']==1500,'smooth_velocity_ramp':any(1<s['speed']<170 and s['acceleration']>0 for s in r['samples']),'patrol_faces_travel':bool(moving) and sum(s['facing_velocity_dot']>0.6 for s in moving)/len(moving)>0.7,'locomotion_animates':bool(moving) and sum(s['should_move'] for s in moving)/len(moving)>0.85,'chase_reaches_melee_distance':any(s['distance']<=175 for s in chase),'chase_transitions_to_attack':any(s['state']=='Attack' for s in chase),'attack_deals_damage':any(s['health']<r.get('initial_health',100) for s in chase),'stop_returns_to_idle':bool(idle) and all(not s['should_move'] for s in idle)};r['passed']=all(r['checks'].values());player.set_actor_transform(original_player,False,True);save()
  except Exception:
   unreal.unregister_slate_post_tick_callback(handle);r['error']=traceback.format_exc();save()
 handle=unreal.register_slate_post_tick_callback(tick)
except Exception:r['error']=traceback.format_exc()
save()
