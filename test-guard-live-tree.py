import unreal,json,time,math,traceback
ROOT='C:/Users/vk285/Documents/New folder/'
r={'samples':[],'tests':[],'mode':'live existing Behavior Tree; patrol, reported footstep, bounded search, attack'}
def save():open(ROOT+'guard-live-tree-test.json','w').write(json.dumps(r,indent=2))
def call(o,n,*args):return o.call_method(n,args=args)
def fixture(field,number=0.0,flag=False,vector=None):call(guard,'SetGuardAITestValue',field,float(number),flag,vector or unreal.Vector(0,0,0),None)
def v(p):return {'x':round(p.x,2),'y':round(p.y,2),'z':round(p.z,2)}
def check(n,a,e):r['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e})
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();player=unreal.GameplayStatics.get_player_character(world,0);guard=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'))[0]
 controller=guard.get_controller();bb=controller.get_component_by_class(unreal.BlackboardComponent)
 fixture('PlayerHealth',100);fixture('PlayerIsHidden',flag=True);player.get_component_by_class(unreal.CharacterMovementComponent).disable_movement();player.set_actor_location(unreal.Vector(20000,20000,3000),False,True)
 call(guard,'CancelGuardAttack');call(guard,'FinishGuardInvestigation');controller.get_editor_property('brain_component').restart_logic()
 start=unreal.GameplayStatics.get_time_seconds(world);real_start=time.monotonic();last=-1;phase='patrol';reported=None
 def tick(delta):
  global last,phase,reported,handle,attack_start
  try:
   now=unreal.GameplayStatics.get_time_seconds(world);elapsed=now-start
   if phase=='patrol' and elapsed>=4:
    phase='hearing';p=guard.get_actor_location();reported=unreal.Vector(p.x+250,p.y,p.z);r['reported_noise']=v(reported);player.set_actor_location(reported,False,True);call(player,'ReportFootstepNoise',1.0);player.set_actor_location(unreal.Vector(20000,20000,3000),False,True)
   if phase=='hearing' and elapsed>=13:
    phase='search';call(guard,'FinishGuardInvestigation');fixture('LastKnownLoacation',vector=guard.get_actor_location());fixture('HasLastKnownLocation',flag=True);fixture('SearchEndsAt',now+18);fixture('IsSearching',flag=False);call(guard,'UpdateDetection')
   if phase=='search' and elapsed>=32:
    phase='attack';attack_start=elapsed;call(guard,'FinishGuardInvestigation');call(guard,'CancelGuardAttack');fixture('PlayerHealth',100);fixture('PlayerIsHidden',flag=False);fixture('NextAttackTime',0);guard.get_component_by_class(unreal.CharacterMovementComponent).disable_movement();origin=guard.get_actor_location()
    for angle in [0,90,180,270,45,135,225,315]:
     player.set_actor_location(unreal.Vector(origin.x+120*math.cos(math.radians(angle)),origin.y+120*math.sin(math.radians(angle)),origin.z),False,True);guard.set_actor_rotation(unreal.Rotator(0,angle,0),True)
     if call(guard,'EvaluateStealthSight'):break
    r['attack_visible']=call(guard,'EvaluateStealthSight');call(guard,'UpdateDetection')
   if elapsed-last>=0.25:
    last=elapsed;r['samples'].append({'time':round(elapsed,3),'phase':phase,'state':str(guard.get_editor_property('AIState')),'location':v(guard.get_actor_location()),'index':guard.get_editor_property('CurrentPatrolIndex'),'patrol_target':str(bb.get_value_as_object('CurrentPatrolPoint')),'noise':guard.get_editor_property('CanHearNoise'),'noise_location':v(guard.get_editor_property('NoiseLocation')),'searching':guard.get_editor_property('IsSearching'),'search_index':guard.get_editor_property('CurrentSearchIndex'),'memory':guard.get_editor_property('HasLastKnownLocation'),'health':player.get_editor_property('Health'),'attacking':guard.get_editor_property('IsAttacking')});save()
   if (phase=='attack' and elapsed-attack_start>=4.0) or time.monotonic()-real_start>65:
    unreal.unregister_slate_post_tick_callback(handle)
    patrol=[s for s in r['samples'] if s['phase']=='patrol'];hear=[s for s in r['samples'] if s['phase']=='hearing'];search=[s for s in r['samples'] if s['phase']=='search'];attack=[s for s in r['samples'] if s['phase']=='attack']
    check('Live patrol moves along assigned route',len({str(s['location']) for s in patrol})>1,True)
    check('Existing footstep report reaches hearing',any(s['noise'] for s in hear),True)
    check('Heard location remains the reported location',any(s['noise'] and s['noise_location']==v(reported) for s in hear),True)
    check('Live tree enters search',any(s['searching'] for s in search),True)
    check('Live search advances candidates',max([s['search_index'] for s in search] or [0])>=1,True)
    check('Search returns to patrol within budget',any(not s['memory'] and not s['searching'] and s['state'] in ['Patrol','ReturnToPatrol'] for s in search),True)
    check('Tree attack uses actual montage hit',any(s['health']<100 for s in attack),True)
    r['passed']=sum(t['passed'] for t in r['tests']);r['total']=len(r['tests']);r['elapsed_game_seconds']=elapsed;save()
  except Exception:
   unreal.unregister_slate_post_tick_callback(handle);r['error']=traceback.format_exc();save()
 handle=unreal.register_slate_post_tick_callback(tick)
except Exception:r['error']=traceback.format_exc()
save()

