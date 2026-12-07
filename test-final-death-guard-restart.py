import unreal,json,traceback,time
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
r={'tests':[]}
def prop(o,n):return json.loads(OT.get_properties(o,n))
def setp(o,d):
 if not OT.set_properties(o,json.dumps(d)):raise RuntimeError('Could not set fixture')
def call(o,n,*a):return o.call_method(n,args=a)
def check(n,a,e):r['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e})
def save():
 r['passed']=sum(t['passed'] for t in r['tests']);r['total']=len(r['tests']);open(ROOT+'death-guard-restart-runtime-tests.json','w').write(json.dumps(r,indent=2))
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();player=unreal.GameplayStatics.get_player_character(world,0);controller=unreal.GameplayStatics.get_player_controller(world,0);inv=player.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'));mesh=player.get_component_by_class(unreal.SkeletalMeshComponent);session=unreal.GameplayStatics.get_game_state(world);origin=player.get_actor_location()
 check('Restart restores living player',[prop(player,['Health','IsDead'])['Health'],prop(player,['IsDead'])['IsDead'],controller.is_move_input_ignored(),controller.is_look_input_ignored(),mesh.is_simulating_physics()],[100,False,False,False,False])
 for kind,name in [(0,'Battery'),(1,'Ammo'),(2,'Medkit'),(3,'Blue'),(4,'Green'),(5,'Red')]:
  call(inv,'ValidationClearInventory');a=call(player,'ValidationSpawnActor',kind,origin+unreal.Vector(900,900,0));call(a,'Interact',player)
  before={x.get_path_name() for x in unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C'))}
  ok=call(inv,'DropItemQuantity',0,1);drops=[x for x in unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C')) if x.get_path_name() not in before]
  check(name+' dropped mesh responds to interaction trace',[ok,len(drops),call(player,'ValidationTracePickup',drops[0]) if drops else False],[True,1,True])
  if kind==3:
   check('Dropping required keycard restores acquisition objective',prop(session,['ObjectiveIndex'])['ObjectiveIndex'],0)
  if drops:
   call(drops[0],'Interact',player)
   if kind==3:check('Recollecting keycard restores exit objective',prop(session,['ObjectiveIndex'])['ObjectiveIndex'],1)
 call(player,'ToggleInventory');widget=player.get_editor_property('InventoryWidget');call(widget,'SelectItem',0)
 check('Keycard drop button enabled',widget.get_editor_property('DropButton').get_is_enabled(),True);call(player,'CloseInventory')
 guard=call(player,'ValidationSpawnActor',8,origin+unreal.Vector(-150,0,0));guard.spawn_default_controller();gc=guard.get_controller()
 if gc:
  brain=gc.get_editor_property('brain_component')
  if brain:brain.stop_logic('Death integration validation')
 guard.set_actor_rotation(unreal.Rotator(0,0,0),True);guard.set_actor_tick_enabled(False)
 guard.set_editor_property('bPlayerDetected',True);guard.set_editor_property('DetectedActor',player)
 unreal.GameplayStatics.apply_damage(player,95,None,None,unreal.DamageType);call(guard,'UpdateStealthAI',0.1)
 check('Existing guard attack starts',call(guard,'TryStartAttack'),True)
 phase={'at':time.monotonic(),'done':False}
 def tick(dt):
  try:
   call(guard,'UpdateStealthAI',0.1)
   if time.monotonic()-phase['at']<1.2:return
   check('Guard overkill clamps health and enters death',[prop(player,['Health'])['Health'],prop(player,['IsDead'])['IsDead']],[0,True])
   started=prop(player,['DeathStartedAt'])['DeathStartedAt'];call(guard,'UpdateStealthAI',0.1)
   check('Guard cancels attack on dead target',prop(guard,['IsAttacking'])['IsAttacking'],False)
   check('Guard cannot start another dead-target attack',call(guard,'TryStartAttack'),False)
   call(guard,'TickGuardAttack');unreal.GameplayStatics.apply_damage(player,500,None,guard,unreal.DamageType)
   check('Repeated guard damage cannot restart death',[prop(player,['Health'])['Health'],prop(player,['DeathStartedAt'])['DeathStartedAt']],[0,started])
   if gc:
    bb=gc.get_component_by_class(unreal.BlackboardComponent)
    if bb:check('Guard clears dead player blackboard target',[bb.get_value_as_object('TargetActor') is None,bb.get_value_as_bool('PlayerDetected')],[True,False])
   unreal.unregister_slate_post_tick_callback(handle);r['pending']=[];save()
  except Exception:r['callback_error']=traceback.format_exc();unreal.unregister_slate_post_tick_callback(handle);save()
 handle=unreal.register_slate_post_tick_callback(tick);r['pending']=['Live guard windup and hit'];save()
except Exception:r['error']=traceback.format_exc();save()


