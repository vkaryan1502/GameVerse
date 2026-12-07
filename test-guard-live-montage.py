import unreal,json,time,traceback
ROOT='C:/Users/vk285/Documents/New folder/'
r={'samples':[],'mode':'live PIE animation notify; no manual hit request'}
def invoke(o,n,*a):return o.call_method(n,args=a)
def fixture(field,number=0.0,flag=False,obj=None):invoke(guard,'SetGuardAITestValue',field,float(number),flag,unreal.Vector(0,0,0),obj)
def save():open(ROOT+'guard-live-montage-test.json','w').write(json.dumps(r,indent=2))
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();player=unreal.GameplayStatics.get_player_character(world,0)
 guard=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'))[0]
 guard.get_controller().get_editor_property('brain_component').stop_logic('Live montage validation')
 for a,x in [(guard,20000),(player,20150)]:
  a.get_component_by_class(unreal.CharacterMovementComponent).disable_movement();a.set_actor_location(unreal.Vector(x,20000,3000),False,True)
 guard.set_actor_rotation(unreal.Rotator(0,0,0),True)
 invoke(guard,'CancelGuardAttack');invoke(guard,'FinishGuardInvestigation')
 fixture('PlayerHealth',100);fixture('PlayerIsHidden',flag=False);fixture('NextAttackTime',0);fixture('DetectionValue',100);fixture('bPlayerDetected',flag=True)
 invoke(guard,'UpdateStealthAI',0.1);r['started']=invoke(guard,'TryStartAttack')
 montage=unreal.load_asset('/Game/Characters/Mannequins/Anims/Unarmed/Attack/MM_Attack_01_Montage');anim=guard.get_component_by_class(unreal.SkeletalMeshComponent).get_anim_instance();r['montage_playing']=anim.montage_is_playing(montage)
 start=unreal.GameplayStatics.get_time_seconds(world);last=-1.0;real_start=time.monotonic()
 def tick(delta):
  global last,handle
  try:
   elapsed=unreal.GameplayStatics.get_time_seconds(world)-start
   if elapsed-last>=0.1:
    last=elapsed;invoke(guard,'TickGuardAttack');r['samples'].append({'time':round(elapsed,3),'health':player.get_editor_property('Health'),'requested':guard.get_editor_property('AttackHitRequested'),'consumed':guard.get_editor_property('AttackHitConsumed'),'attacking':guard.get_editor_property('IsAttacking')});save()
   if elapsed>=1.6 or time.monotonic()-real_start>25:
    unreal.unregister_slate_post_tick_callback(handle)
    r['passed']=r['started'] and r['montage_playing'] and player.get_editor_property('Health')==80.0 and any(s['requested'] for s in r['samples'])
    r['elapsed_game_seconds']=elapsed;invoke(guard,'CancelGuardAttack');save()
  except Exception:
   unreal.unregister_slate_post_tick_callback(handle);r['error']=traceback.format_exc();save()
 handle=unreal.register_slate_post_tick_callback(tick)
except Exception:r['error']=traceback.format_exc()
save()
