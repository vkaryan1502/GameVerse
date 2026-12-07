import unreal,json,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
r={'tests':[],'mode':'PIE Blueprint functions; deterministic boundary checks within one editor frame'}
def save():open(ROOT+'guard-runtime-tests.json','w').write(json.dumps(r,indent=2))
def props(o,n):return json.loads(OT.get_properties(o,n))
def invoke(o,n,*a):return o.call_method(n,args=a)
def setp(o,**v):
 for n,x in v.items():
  field=('Player'+n) if o==player else n
  number=float(x) if isinstance(x,(float,int)) and not isinstance(x,bool) else 0.0
  flag=x if isinstance(x,bool) else False
  vector=x if isinstance(x,unreal.Vector) else unreal.Vector(0,0,0)
  obj=x if isinstance(x,unreal.Actor) else None
  invoke(o if o!=player else guard,'SetGuardAITestValue',field,number,flag,vector,obj)
def check(n,a,e):r['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e});save()
def loc(o,x,y=20000,z=3000):o.set_actor_location(unreal.Vector(x,y,z),False,True)
def meter():return props(guard,['DetectionValue'])['DetectionValue']
def reset():
 invoke(guard,'CancelGuardAttack');invoke(guard,'FinishGuardInvestigation')
 setp(guard,DetectionValue=0.0,bPlayerDetected=False,CanSeePlayer=False,DetectedActor=None,IsInAttackRange=False,NextAttackTime=0.0,ReturningToPatrol=False)
 setp(player,Health=100.0,IsHidden=False,IsCrouched=False)
 loc(guard,20000);guard.set_actor_rotation(unreal.Rotator(0,0,0),True);loc(player,20800)
def contact(distance=150):
 reset();loc(player,20000+distance);setp(guard,DetectionValue=100.0,bPlayerDetected=True);invoke(guard,'UpdateStealthAI',0.1)
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
 player=unreal.GameplayStatics.get_player_character(world,0)
 cls=unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C')
 guard=unreal.GameplayStatics.get_all_actors_of_class(world,cls)[0]
 controller=guard.get_controller();bb=controller.get_component_by_class(unreal.BlackboardComponent)
 controller.get_editor_property("brain_component").stop_logic('Deterministic AI validation')
 original=guard.get_actor_transform();player_original=player.get_actor_transform();route=list(guard.get_editor_property('PatrolPoints'))
 r['controller_class']=controller.get_class().get_path_name();r['guard']=guard.get_path_name();r['route_count']=len(route)
 reset();check('Unobstructed in-cone visibility',invoke(guard,'EvaluateStealthSight'),True)
 for i in range(8):invoke(guard,'UpdateStealthAI',0.1)
 check('Distant detection accumulates gradually',round(meter(),2),20.0)
 for i in range(7):invoke(guard,'UpdateStealthAI',0.1)
 check('Suspicion threshold state',str(guard.get_editor_property('AIState')),'Suspicious')
 for i in range(30):invoke(guard,'UpdateStealthAI',0.1)
 check('Sustained visibility acquires chase',[bb.get_value_as_bool('PlayerDetected'),bb.get_value_as_object('TargetActor')==player,str(guard.get_editor_property('AIState'))],[True,True,'Chase'])
 memory=bb.get_value_as_vector('LastKnownLocation');loc(player,19800);invoke(guard,'UpdateStealthAI',0.1)
 check('Loss of sight clears current target but retains memory',[bb.get_value_as_object('TargetActor') is None,bb.get_value_as_bool('PlayerDetected'),bb.get_value_as_vector('LastKnownLocation')==memory],[True,False,True])
 check('Detection hysteresis remains latched above release',guard.get_editor_property('bPlayerDetected'),True)
 loc(player,20800);invoke(guard,'UpdateStealthAI',0.1);check('Reacquisition resumes chase',bb.get_value_as_bool('PlayerDetected'),True)
 reset();loc(player,20120);invoke(guard,'UpdateStealthAI',0.1);check('Visible near-range instant detection',meter(),100.0)
 reset();loc(player,19880);check('Near range still respects field of view',invoke(guard,'EvaluateStealthSight'),False)
 reset();loc(player,22000);check('Sight range enforced',invoke(guard,'EvaluateStealthSight'),False)
 reset();setp(player,IsHidden=True);check('Existing concealment flag respected',invoke(guard,'EvaluateStealthSight'),False)
 reset();invoke(guard,'UpdateStealthAI',0.1);standing=meter();reset();setp(player,IsCrouched=True);invoke(guard,'UpdateStealthAI',0.1)
 check('Crouching reduces detection',round(meter()/standing,2),0.45)
 reset();wall=invoke(guard,'SpawnGuardAITestActor',1,unreal.Vector(20400,20000,3000));mesh=wall.get_component_by_class(unreal.StaticMeshComponent);mesh.set_mobility(unreal.ComponentMobility.MOVABLE);mesh.set_static_mesh(unreal.load_asset('/Engine/BasicShapes/Cube'));mesh.set_collision_profile_name('BlockAll');wall.set_actor_scale3d(unreal.Vector(0.5,10,10))
 check('Solid wall blocks sight',invoke(guard,'EvaluateStealthSight'),False)
 invoke(guard,'UpdateStealthAI',0.1);check('Wall prevents detection gain',meter(),0.0)
 loc(wall,30000)
 contact();check('Valid attack starts',invoke(guard,'TryStartAttack'),True)
 check('Windup does not immediately damage',player.get_editor_property('Health'),100.0)
 setp(guard,AttackHitRequested=True);invoke(guard,'TickGuardAttack')
 check('Hit uses existing player health',player.get_editor_property('Health'),80.0)
 invoke(guard,'TickGuardAttack');invoke(guard,'TickGuardAttack');check('One hit maximum per attack',player.get_editor_property('Health'),80.0)
 check('Attack cannot restart during recovery',invoke(guard,'TryStartAttack'),False)
 invoke(guard,'CancelGuardAttack');check('Attack cooldown persists after cancellation',invoke(guard,'TryStartAttack'),False)
 contact();invoke(guard,'TryStartAttack');loc(player,20800);setp(guard,AttackHitRequested=True);invoke(guard,'TickGuardAttack');check('Leaving range during windup prevents damage',player.get_editor_property('Health'),100.0)
 contact();invoke(guard,'TryStartAttack');loc(wall,20075);wall.set_actor_scale3d(unreal.Vector(0.1,10,10));setp(guard,AttackHitRequested=True);invoke(guard,'TickGuardAttack');check('Wall inserted during windup prevents damage',player.get_editor_property('Health'),100.0);loc(wall,30000)
 contact();invoke(guard,'TryStartAttack');guard.set_actor_rotation(unreal.Rotator(0,180,0),True);setp(guard,AttackHitRequested=True);invoke(guard,'TickGuardAttack');check('Facing revalidated at hit',player.get_editor_property('Health'),100.0)
 reset();setp(guard,DetectionValue=20.0);loc(player,19800);invoke(guard,'UpdateStealthAI',0.1);check('Unseen subthreshold detection decays gradually',round(meter(),2),16.5)
 reset();setp(guard,HasLastKnownLocation=True,SearchEndsAt=-1.0,IsSearching=True);loc(player,19800);invoke(guard,'UpdateStealthAI',0.1);check('Search timeout clears memory',guard.get_editor_property('HasLastKnownLocation'),False)
 reset();second=invoke(guard,'SpawnGuardAITestActor',0,unreal.Vector(23000,20000,3000));second.spawn_default_controller();c2=second.get_controller();c2.get_editor_property("brain_component").stop_logic('Multiguard validation');bb2=c2.get_component_by_class(unreal.BlackboardComponent);bb.set_value_as_object('CurrentPatrolPoint',guard);bb2.set_value_as_object('CurrentPatrolPoint',second)
 check('Patrol Blackboard keys remain independent',[bb.get_value_as_object('CurrentPatrolPoint')==guard,bb2.get_value_as_object('CurrentPatrolPoint')==second],[True,True])
 setp(second,DetectionValue=13.0);invoke(guard,'UpdateStealthAI',0.1);check('Detection state remains independent',second.get_editor_property('DetectionValue'),13.0)
 check('Assigned patrol route preserved',list(guard.get_editor_property('PatrolPoints'))==route,True)
 reset();guard.set_actor_transform(original,False,True);setp(guard,LastKnownLoacation=original.translation,SearchEndsAt=unreal.GameplayStatics.get_time_seconds(world)+18.0);invoke(guard,'BuildSearchPoints');points=list(guard.get_editor_property('SearchPoints'));r['generated_search_points']=[{'x':v.x,'y':v.y,'z':v.z} for v in points];check('Search point generation bounded',len(points)<=4,True);check('Search candidate uniqueness',len({(v.x,v.y,v.z) for v in points})==len(points),True)
 contact();invoke(guard,'TryStartAttack');setp(player,Health=0.0);setp(guard,AttackHitRequested=True);invoke(guard,'UpdateStealthAI',0.1);check('Player defeat stops attack and clears target',[guard.get_editor_property('IsAttacking'),bb.get_value_as_object('TargetActor') is None,bb.get_value_as_bool('PlayerDetected')],[False,True,False])
 r['passed']=sum(t['passed'] for t in r['tests']);r['total']=len(r['tests'])
except Exception:r['error']=traceback.format_exc()
finally:
 try:
  invoke(guard,'CancelGuardAttack');guard.set_actor_transform(original,False,True);player.set_actor_transform(player_original,False,True);setp(player,Health=100.0,IsHidden=False,IsCrouched=False)
 except Exception:r['restore_error']=traceback.format_exc()
 save()



