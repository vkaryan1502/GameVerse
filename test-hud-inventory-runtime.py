import unreal,json,traceback,time,copy
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
report={'tests':[],'pending':['Live sprint, regeneration, pause/resume and session freeze']}
spawned=[]
def props(o,n):return json.loads(OT.get_properties(o,n))
def call(o,n,*a):return o.call_method(n,args=a)
def check(n,a,e):report['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e})
def save():
 report['passed']=sum(t['passed'] for t in report['tests']);report['total']=len(report['tests'])
 open(ROOT+'hud-runtime-tests.json','w').write(json.dumps(report,indent=2))
def cls(p):return unreal.load_class(None,p)
def items():return props(inv,['InventoryItems'])['InventoryItems']
def quantity(id):return call(inv,'GetItemQuantity',id)
def spawn(kind,count=1,itemtype=None,itemid=None):
 a=call(player,'SpawnHUDTestActor',kind);spawned.append(a)
 if kind!=5:
  d=props(a,['ItemData'])['ItemData'];d['quantity']=count
  if itemtype:d['itemType']=itemtype
  if itemid:d['itemId']=itemid
  if not OT.set_properties(a,json.dumps({'ItemData':d})):raise RuntimeError('Pickup fixture assignment failed')
 return a
def reset(power=40,health=100):
 call(inv,'ResetHUDTestInventory');call(player,'SetHUDTestVitals',float(power),float(health))
 for a in spawned:
  if unreal.SystemLibrary.is_valid(a):a.destroy_actor()
 spawned.clear()
def pickup(kind,count=1,itemtype=None,itemid=None):
 a=spawn(kind,count,itemtype,itemid);call(a,'Interact',player);return a
def worlddrops():return unreal.GameplayStatics.get_all_actors_of_class(world,cls('/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C'))
def drop(index,count):
 before={x.get_path_name() for x in worlddrops()}
 ok=call(inv,'DropItemQuantity',index,count)
 new=[x for x in worlddrops() if x.get_path_name() not in before]
 spawned.extend(new)
 return ok,new
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
 player=unreal.GameplayStatics.get_player_character(world,0)
 controller=unreal.GameplayStatics.get_player_controller(world,0)
 inv=player.get_component_by_class(cls('/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'))
 stamina=player.get_component_by_class(cls('/Game/Blueprints/Components/BPC_Stamina.BPC_Stamina_C'))
 session=unreal.GameplayStatics.get_game_state(world)
 mode=unreal.GameplayStatics.get_game_mode(world)
 hud=mode.get_editor_property('GameplayHUD')
 report['runtime']={'player':player.get_path_name(),'game_state':session.get_class().get_path_name(),'hud':hud.get_path_name() if hud else None}
 check('HUD initialized and visible',[bool(hud),props(hud,['HUDInitialized'])['HUDInitialized'],hud.is_in_viewport()],[True,True,True])
 check('Initial health and stamina bars',[hud.get_editor_property('HealthBar').get_editor_property('percent'),hud.get_editor_property('StaminaBar').get_editor_property('percent')],[1.0,1.0])
 reset();pickup(0);check('Battery first pickup',quantity('Battery'),1)
 pickup(0);check('Battery second pickup',quantity('Battery'),2)
 full=pickup(0);check('Battery third pickup retained',[quantity('Battery'),unreal.SystemLibrary.is_valid(full),props(full,['ItemData'])['ItemData']['quantity']],[2,True,1])
 check('Full feedback reaches HUD','full' in str(hud.get_editor_property('NotificationText').get_text()).lower(),True)
 check('Use battery frees capacity',[call(inv,'UseItem',0),quantity('Battery')],[True,1])
 call(full,'Interact',player);check('Previously rejected battery collectable after use',[quantity('Battery'),unreal.SystemLibrary.is_valid(full)],[2,False])
 reset();pickup(1,8);partial=pickup(1,5)
 check('Ammo partial pickup and retained remainder',[quantity('Ammo'),unreal.SystemLibrary.is_valid(partial),props(partial,['ItemData'])['ItemData']['quantity']],[10,True,3])
 call(partial,'Interact',player);check('Repeated full pickup preserves remainder',[quantity('Ammo'),props(partial,['ItemData'])['ItemData']['quantity']],[10,3])
 check('Partial feedback presented','full' in str(hud.get_editor_property('NotificationText').get_text()).lower(),True)
 reset();pickup(2,2);partial=pickup(2,2)
 check('Medkit partial pickup',[quantity('Medkit'),props(partial,['ItemData'])['ItemData']['quantity']],[3,1])
 reset();pickup(0,2);different=pickup(0,1,itemid='BatteryVariant')
 check('Capacity applies across IDs',[quantity('Battery'),quantity('BatteryVariant'),unreal.SystemLibrary.is_valid(different)],[2,0,True])
 reset();pickup(1,10);ok,new=drop(0,1)
 check('Drop one exact quantities',[ok,quantity('Ammo'),len(new),props(new[0],['ItemData'])['ItemData']['quantity'] if new else None],[True,9,1,1])
 if new:call(new[0],'Interact',player)
 check('Dropped item can be collected again',quantity('Ammo'),10)
 ok,new=drop(0,2);check('Drop two exact quantities',[ok,quantity('Ammo'),props(new[0],['ItemData'])['ItemData']['quantity'] if new else None],[True,8,2])
 check('Over-drop rejected',[call(inv,'DropItemQuantity',0,9),quantity('Ammo')],[False,8])
 check('Zero, negative and invalid index rejected',[call(inv,'DropItemQuantity',0,0),call(inv,'DropItemQuantity',0,-1),call(inv,'DropItemQuantity',99,1)],[False,False,False])
 before={a.get_path_name() for a in worlddrops()};ok=call(inv,'DropItem',0)
 new=[a for a in worlddrops() if a.get_path_name() not in before];spawned.extend(new)
 check('Drop all removes empty entry',[ok,len(items()),props(new[0],['ItemData'])['ItemData']['quantity'] if new else None],[True,0,8])
 reset();pickup(0,2)
 blockers=[]
 for direction in [player.get_actor_forward_vector(),player.get_actor_right_vector(),player.get_actor_right_vector()*-1]:
  a=spawn(5);mesh=a.get_component_by_class(unreal.StaticMeshComponent)
  mesh.set_mobility(unreal.ComponentMobility.MOVABLE);mesh.set_static_mesh(unreal.load_asset('/Engine/BasicShapes/Cube'))
  mesh.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
  mesh.set_collision_profile_name('BlockAll')
  a.set_actor_location(player.get_actor_location()+direction*140+unreal.Vector(0,0,-60),False,False);blockers.append(a)
 ok,new=drop(0,1);check('Blocked spawn preserves inventory',[ok,quantity('Battery'),len(new)],[False,2,0])
 for a in blockers:a.destroy_actor()
 reset();pickup(0,2);call(player,'ToggleInventory');widget=player.get_editor_property('InventoryWidget')
 call(widget,'SelectItem',0);call(widget,'DropSelectedItem')
 check('Existing Drop opens quantity dialog',[props(widget,['DropDialogOpen'])['DropDialogOpen'],props(widget,['DropQuantity'])['DropQuantity'],quantity('Battery')],[True,1,2])
 call(widget,'DropFive');check('Shortcut clamps to owned quantity',props(widget,['DropQuantity'])['DropQuantity'],2)
 call(widget,'DropMinus');call(widget,'ConfirmQuantityDrop');call(widget,'ConfirmQuantityDrop')
 check('Repeated confirm drops once',[quantity('Battery'),props(widget,['DropDialogOpen'])['DropDialogOpen'],props(widget,['SelectedItemIndex'])['SelectedItemIndex']],[1,False,-1])
 check('HUD remains when inventory opens',hud.is_in_viewport(),True)
 call(widget,'SelectItem',0);call(widget,'DropSelectedItem');call(inv,'UseItem',0);call(widget,'ConfirmQuantityDrop')
 check('Inventory mutation cancels stale dialog',[quantity('Battery'),props(widget,['DropDialogOpen'])['DropDialogOpen']],[0,False])
 call(player,'CloseInventory');check('Closing inventory restores input',[controller.is_move_input_ignored(),controller.is_look_input_ignored(),hud.is_in_viewport()],[False,False,True])
 reset();pickup(3,1,'Quest','MissionArtifact');check('Quest drop blocked',[call(inv,'DropItemQuantity',0,1),len(items())],[False,1])
 reset();pickup(4)
 check('Keycard ownership and mission progress',[props(inv,['OwnedKeycards'])['OwnedKeycards'],props(session,['ObjectiveIndex'])['ObjectiveIndex'],call(inv,'DropItemQuantity',0,1)],[['Blue'],1,False])
 check('Mission HUD reads authoritative objective','exit' in str(hud.get_editor_property('MissionText').get_text()).lower(),True)
 reset();unreal.GameplayStatics.apply_damage(player,25,None,None,unreal.DamageType)
 check('Damage immediately updates actual health and HUD',[props(player,['Health'])['Health'],hud.get_editor_property('HealthBar').get_editor_property('percent'),props(hud,['DamageFeedbackActive'])['DamageFeedbackActive']],[75,0.75,True])
 call(player,'SetHUDTestVitals',40.0,20.0);call(hud,'ClearDamageFeedback')
 check('Configurable low health warning','LOW HEALTH' in str(hud.get_editor_property('DamageText').get_text()),True)
 call(player,'SetHUDTestVitals',40.0,100.0)
 call(stamina,'UpdateStamina',0.5,True,True)
 check('Stamina drain updates component and HUD',[props(stamina,['Stamina'])['Stamina'],round(hud.get_editor_property('StaminaBar').get_editor_property('percent'),3)],[90,0.9])
 call(stamina,'UpdateStamina',0.5,False,False);check('Recovery disabled preserves stamina',props(stamina,['Stamina'])['Stamina'],90)
 call(stamina,'UpdateStamina',0.5,False,True);check('Recovery delay respected',props(stamina,['Stamina'])['Stamina'],90)
 call(stamina,'UpdateStamina',0.5,False,True);check('Regeneration after delay',props(stamina,['Stamina'])['Stamina'],97.5)
 for k in range(12):call(stamina,'UpdateStamina',0.5,True,True)
 call(player,'StartSprint');check('Exhaustion prevents sprint',[props(stamina,['Stamina'])['Stamina'],props(player,['IsSprinting'])['IsSprinting']],[0,False])
 for k in range(18):call(stamina,'UpdateStamina',0.5,False,True)
 check('Regeneration clamps at maximum',props(stamina,['Stamina'])['Stamina'],100)
 check('Weapon absent represented honestly',str(hud.get_editor_property('WeaponText').get_text()),'UNARMED')
 check('Session started from player gameplay',props(session,['SessionRunning'])['SessionRunning'],True)
 call(hud,'InitializeHUD');bindings=props(player,['OnVitalsChanged'])['OnVitalsChanged'];report['vitals_bindings']=bindings
 call(session,'RestartSession');check('Session restart resets elapsed time',props(session,['ElapsedSeconds'])['ElapsedSeconds'],0)
 # Live movement and time tests run across real game frames, not synthetic widget calls.
 call(player,'StartSprint');live_start=props(stamina,['Stamina'])['Stamina']
 phase={'n':0,'at':time.monotonic()}
 def tick(delta):
  try:
   now=time.monotonic();elapsed=now-phase['at'];n=phase['n']
   if n==0:
    player.add_movement_input(player.get_actor_forward_vector(),1.0,True)
    if elapsed>1.0:
     value=props(stamina,['Stamina'])['Stamina'];phase['depleted']=value
     check('Live player sprint drains stamina',value<live_start,True)
     check('Live sprint movement speed',player.get_velocity().length()>400,True)
     call(player,'StopSprint');phase.update(n=1,at=now)
   elif n==1 and elapsed>2.3:
    check('Live stop sprint regenerates after delay',props(stamina,['Stamina'])['Stamina']>phase['depleted'],True)
    phase['paused_elapsed']=props(session,['ElapsedSeconds'])['ElapsedSeconds'];phase['paused_game']=unreal.GameplayStatics.get_time_seconds(world)
    unreal.GameplayStatics.set_game_paused(world,True);phase.update(n=2,at=now)
   elif n==2 and elapsed>1.3:
    check('Pause freezes elapsed gameplay time',[props(session,['ElapsedSeconds'])['ElapsedSeconds'],unreal.GameplayStatics.get_time_seconds(world)],[phase['paused_elapsed'],phase['paused_game']])
    unreal.GameplayStatics.set_game_paused(world,False);phase.update(n=3,at=now)
   elif n==3 and elapsed>1.3:
    check('Resume advances gameplay timer',props(session,['ElapsedSeconds'])['ElapsedSeconds']>phase['paused_elapsed'],True)
    call(session,'EndSession',True);phase['ended_elapsed']=props(session,['ElapsedSeconds'])['ElapsedSeconds'];phase.update(n=4,at=now)
   elif n==4 and elapsed>1.3:
    check('Completed session freezes timer',props(session,['ElapsedSeconds'])['ElapsedSeconds'],phase['ended_elapsed'])
    check('Session end updates mission HUD','ESCAPED' in str(hud.get_editor_property('MissionText').get_text()),True)
    unreal.unregister_slate_post_tick_callback(handle)
    report['pending']=[];save();return
   save()
  except Exception:
   report['live_error']=traceback.format_exc();unreal.unregister_slate_post_tick_callback(handle);save()
 handle=unreal.register_slate_post_tick_callback(tick)
except Exception:report['error']=traceback.format_exc()
finally:save()



