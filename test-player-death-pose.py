import unreal,json,traceback,time,math
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
r={'tests':[]}
def prop(o,n):return json.loads(OT.get_properties(o,n))
def setp(o,d):
 if not OT.set_properties(o,json.dumps(d)):raise RuntimeError('Fixture assignment failed')
def call(o,n,*a):return o.call_method(n,args=a)
def check(n,a,e):r['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e})
def save():
 r['passed']=sum(t['passed'] for t in r['tests']);r['total']=len(r['tests']);open(ROOT+'death-pose-runtime-tests.json','w').write(json.dumps(r,indent=2))
def bone(name):
 v=mesh.get_socket_location(name);return [round(v.x,2),round(v.y,2),round(v.z,2)]
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();player=unreal.GameplayStatics.get_player_character(world,0);controller=unreal.GameplayStatics.get_player_controller(world,0)
 inv=player.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'));stamina=player.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Stamina.BPC_Stamina_C'));mesh=player.get_component_by_class(unreal.SkeletalMeshComponent);session=unreal.GameplayStatics.get_game_state(world)
 call(inv,'ValidationClearInventory');pickup=call(player,'ValidationSpawnActor',0,player.get_actor_location()+unreal.Vector(800,800,0));call(pickup,'Interact',player)
 call(player,'ToggleInventory');check('Alive inventory opens',prop(player,['IsInventoryOpen'])['IsInventoryOpen'],True)
 unreal.GameplayStatics.apply_damage(player,20,None,None,unreal.DamageType);check('Normal damage subtracts20',prop(player,['Health'])['Health'],80)
 r['standing_pelvis']=bone('pelvis');r['capsule_before']=[round(v,2) for v in player.get_actor_location().to_tuple()]
 unreal.GameplayStatics.apply_damage(player,80,None,None,unreal.DamageType)
 check('Exact zero latches death and closes inventory',[prop(player,['Health','IsDead','IsInventoryOpen'])],[{'Health':0,'IsDead':True,'IsInventoryOpen':False}])
 check('Movement disabled while capsule collision remains',[str(player.character_movement.get_editor_property('movement_mode')),str(player.capsule_component.get_collision_enabled())],['<MovementMode.MOVE_NONE: 0>','<CollisionEnabled.QUERY_AND_PHYSICS: 3>'])
 check('Move and look input locked',[controller.is_move_input_ignored(),controller.is_look_input_ignored()],[True,True])
 check('Death animation running before final pause',prop(mesh,['bPauseAnims'])['bPauseAnims'],False)
 start=prop(player,['DeathStartedAt'])['DeathStartedAt'];st=prop(stamina,['Stamina'])['Stamina'];inventory=prop(inv,['InventoryItems'])['InventoryItems']
 check('Dead use and drop rejected',[call(inv,'UseItem',0),call(inv,'DropItemQuantity',0,1)],[False,False])
 call(player,'Heal',50.0);call(player,'StartSprint');call(player,'StartCrouch');call(player,'ToggleInventory');call(player,'ToggleFlashlight');call(player,'Move',1.0,1.0)
 check('Direct actions cannot restore health or gameplay',prop(player,['Health','IsSprinting','IsCrouched','IsInventoryOpen','IsFlashlightOn']),{'Health':0,'IsSprinting':False,'IsCrouched':False,'IsInventoryOpen':False,'IsFlashlightOn':False})
 pickup=call(player,'ValidationSpawnActor',1,player.get_actor_location()+unreal.Vector(800,800,0));call(pickup,'Interact',player)
 check('Dead pickup is retained and inventory unchanged',[unreal.SystemLibrary.is_valid(pickup),prop(inv,['InventoryItems'])['InventoryItems']],[True,inventory])
 unreal.GameplayStatics.apply_damage(player,500,None,None,unreal.DamageType);call(player,'Die');check('Repeated death damage preserves original start',[prop(player,['DeathStartedAt'])['DeathStartedAt'],prop(player,['Health'])['Health']],[start,0])
 phase={'at':time.monotonic(),'stage':0}
 def tick(dt):
  try:
   elapsed=time.monotonic()-phase['at']
   if phase['stage']==0 and elapsed>0.45:
    r['mid_pelvis']=bone('pelvis');check('Death pose changes after animation starts',r['mid_pelvis']!=r['standing_pelvis'],True);phase['stage']=1
   if phase['stage']==1 and elapsed>4.5:
    r['final_pelvis']=bone('pelvis');r['final_head']=bone('head');phase['pose']=[bone('pelvis'),bone('head')];phase['location']=[round(v,2) for v in player.get_actor_location().to_tuple()]
    check('Death reaches nonloop final pose',[prop(player,['DeathPoseFinalized'])['DeathPoseFinalized'],prop(mesh,['bPauseAnims'])['bPauseAnims']],[True,True]);check('Pelvis falls toward ground',r['final_pelvis'][2]<r['standing_pelvis'][2]-35,True)
    phase['stage']=2;save()
   if phase['stage']==2 and elapsed>5.5:
    check('Dead pose remains stable',[bone('pelvis'),bone('head')],phase['pose']);check('Capsule remains stationary',[round(v,2) for v in player.get_actor_location().to_tuple()],r['capsule_before']);check('Stamina no longer updates',prop(stamina,['Stamina'])['Stamina'],st)
    check('Defeat ends authoritative session',[prop(session,['SessionEnded'])['SessionEnded'],prop(session,['SessionWon'])['SessionWon']],[True,False]);r['pending']=[];unreal.unregister_slate_post_tick_callback(handle);save()
  except Exception:r['callback_error']=traceback.format_exc();unreal.unregister_slate_post_tick_callback(handle);save()
 handle=unreal.register_slate_post_tick_callback(tick);r['pending']=['Final pose and resource stability'];save()
except Exception:r['error']=traceback.format_exc();save()
