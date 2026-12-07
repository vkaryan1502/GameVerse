import unreal,json,pathlib,time,traceback,math
from editor_toolset.toolsets.object import ObjectTools as OT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');state={'phase':'waiting','at':time.monotonic(),'tests':[],'details':{}}
PCLS=unreal.load_class(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol_C');GCLS=unreal.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C');ICLS=unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C')
def setp(o,**v):OT.set_properties(o,json.dumps(v,default=lambda obj:{'refPath':obj.get_path_name()}))
def check(name,actual,expected):state['tests'].append({'name':name,'passed':actual==expected,'actual':actual,'expected':expected})
def save():
 data={k:v for k,v in state.items() if k not in ['w','p','inv','gun','target','wall']};(R/'weapon-runtime-results.json').write_text(json.dumps(data,indent=2,default=str))
def finish(error=None):
 if error:state['error']=error
 state['complete']=True;state['passed']=not error and all(t['passed'] for t in state['tests']);save();unreal.unregister_slate_post_tick_callback(handle)
def spawn(cls,loc,rot=None):
 a=state['gun'].call_method('ValidationSpawnWall' if cls==unreal.StaticMeshActor else 'ValidationSpawnGuard',args=());a.set_actor_location(loc,False,True);a.set_actor_rotation(rot or unreal.Rotator(),True);return a
def reserve():return state['inv'].call_method('GetAmmunitionQuantity',args=())
def mag():return state['gun'].get_editor_property('CurrentMagazineAmmo')
def fire():
 p=state['p'];g=state['target'];start=p.get_actor_location()+unreal.Vector(0,0,30);end=g.get_actor_location()+unreal.Vector(0,0,30);delta=end-start
 return state['gun'].call_method('TryFire',args=(start,delta/delta.length()))
def tick(dt):
 try:
  now=time.monotonic();phase=state['phase']
  if phase=='waiting':
   worlds=unreal.EditorLevelLibrary.get_pie_worlds(False)
   if not worlds:
    if now-state['at']>90:finish('No PIE world appeared')
    return
   w=worlds[0];p=unreal.GameplayStatics.get_player_character(w,0)
   if not p or unreal.GameplayStatics.get_time_seconds(w)<.5:return
   inv=p.get_component_by_class(ICLS)
   if not inv:finish('Existing player has no BPC_Inventory');return
   state.update(w=w,p=p,inv=inv)
   for g in unreal.GameplayStatics.get_all_actors_of_class(w,GCLS):
    weapons=[a for a in unreal.GameplayStatics.get_all_actors_of_class(w,PCLS) if a.get_editor_property('WeaponOwner')==g]
    if g.get_editor_property('UsePistol'):
     state['details']['placed_ranged_guard_weapon_count']=len(weapons)
     state['details']['placed_guard_equipped']=[a.get_editor_property('IsEquipped') for a in weapons]
    setp(g,GuardIsDead=True);g.set_actor_tick_enabled(False)
    unreal.SystemLibrary.clear_timer(g,'PumpStealthAI');unreal.SystemLibrary.clear_timer(g,'UpdateDetection')
    c=g.get_controller()
    if c:
     c.stop_movement();brain=c.get_component_by_class(unreal.BrainComponent)
     if brain:brain.stop_logic('Temporary weapon validation fixture')
   ammo=unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Items/BP_Ammo.BP_Ammo_C')).get_editor_property('ItemData')
   for i in range(6):inv.call_method('AddItemQuantity',args=(ammo,))
   state['initial_reserve']=reserve()
   guns=[a for a in unreal.GameplayStatics.get_all_actors_of_class(w,PCLS) if not a.get_editor_property('InfiniteAmmo') and not a.get_editor_property('IsEquipped')]
   check('Pistol world pickup exists',bool(guns),True)
   if not guns:finish('No placed pistol');return
   gun=min(guns,key=lambda a:(a.get_actor_location()-p.get_actor_location()).length());state['gun']=gun
   p.call_method('RefreshNearbyItemPrompt',args=());state['details']['prompt_target_before']=str(p.get_editor_property('NearbyPromptItem'))
   state.update(phase='pickup',at=now);save();return
  if phase=='pickup' and now-state['at']>.2:
   p=state['p'];gun=state['gun'];p.call_method('Interact',args=(p,))
   check('Existing player E-interaction equips pistol',gun.get_editor_property('IsEquipped'),True)
   if not gun.get_editor_property('IsEquipped'):finish('Pickup did not equip; inspect prompt and interact graph');return
   check('Equipped reference stored on existing player',p.get_editor_property('EquippedPistol')==gun,True)
   check('Duplicate pickup refused',gun.call_method('TryEquip',args=(p,)),False)
   check('Weapon remains attached to player',gun.get_attach_parent_actor()==p,True)
   check('World pickup collision disabled',gun.get_actor_enable_collision(),False)
   check('Pistol prompt target cleared',p.get_editor_property('NearbyPromptItem')!=gun,True)
   state['details']['attach_socket']=str(gun.get_editor_property('RootComponent').get_attach_socket_name())
   state['details']['weapon_defaults']={k:str(gun.get_editor_property(k)) for k in ['Damage','FireDelay','MagazineCapacity','ReloadDuration','AttachmentSocket']}
   state.update(phase='loaded',at=now);save();return
  if phase=='loaded' and now-state['at']>1.7:
   gun=state['gun'];check('Reload filled magazine from reserve',mag(),min(12,state['initial_reserve']));check('Reload transferred reserve exactly',reserve(),max(0,state['initial_reserve']-12))
   floor=19.5001;p=state['p'];p.set_actor_location(unreal.Vector(-3500,1800,floor+95),False,True);p.set_actor_rotation(unreal.Rotator(yaw=0),True);p.get_controller().set_control_rotation(unreal.Rotator(yaw=0))
   target=spawn(GCLS,unreal.Vector(-2700,1800,floor+95),unreal.Rotator(yaw=180));state['target']=target;target.get_component_by_class(unreal.CharacterMovementComponent).disable_movement();target.set_actor_tick_enabled(False);setp(target,UsePistol=False,GuardHealth=100.0,GuardIsDead=False);unreal.SystemLibrary.clear_timer(target,'PumpStealthAI');unreal.SystemLibrary.clear_timer(target,'UpdateDetection')
   c=target.get_controller()
   if c:c.stop_movement();brain=c.get_component_by_class(unreal.BrainComponent);brain.stop_logic('Temporary weapon target') if brain else None
   state.update(phase='shot',at=now);save();return
  if phase=='shot' and now-state['at']>.5:
   state['before_shot_mag']=mag();fired=fire();check('Player shot succeeds',fired,True);check('One successful shot uses one round',mag(),state['before_shot_mag']-1);check('Exactly one damage application',state['target'].get_editor_property('GuardHealth'),75.0)
   m=mag();health=state['target'].get_editor_property('GuardHealth');check('Immediate repeat is cooldown blocked',fire(),False);check('Cooldown consumes no extra ammo',mag(),m);check('Cooldown deals no duplicate damage',state['target'].get_editor_property('GuardHealth'),health)
   wall=spawn(unreal.StaticMeshActor,unreal.Vector(-3100,1800,170));wall.static_mesh_component.set_mobility(unreal.ComponentMobility.MOVABLE);wall.static_mesh_component.set_static_mesh(unreal.load_asset('/Engine/BasicShapes/Cube'));wall.set_actor_scale3d(unreal.Vector(1,3,3));wall.static_mesh_component.set_collision_profile_name('BlockAll');state['wall']=wall
   state.update(phase='wall',at=now);save();return
  if phase=='wall' and now-state['at']>.5:
   health=state['target'].get_editor_property('GuardHealth');before=mag();check('Shot against wall is a valid spent shot',fire(),True);check('Wall blocks damage',state['target'].get_editor_property('GuardHealth'),health);check('Wall impact still spends one round',mag(),before-1)
   # Empty the remaining magazine against the wall, bypassing cooldown only in this fixture.
   for i in range(mag()):setp(state['gun'],NextFireTime=0.0);fire()
   setp(state['gun'],NextFireTime=0.0);check('Empty magazine cannot fire',fire(),False);check('Ammo does not become negative',mag(),0)
   ammo=unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Items/BP_Ammo.BP_Ammo_C')).get_editor_property('ItemData');state['inv'].call_method('AddItemQuantity',args=(ammo,));state['reserve_before_reload']=reserve();state['gun'].call_method('Reload',args=());state.update(phase='reloaded',at=now);save();return
  if phase=='reloaded' and now-state['at']>1.7:
   check('Second reload transfers consistent magazine',mag(),min(12,state['reserve_before_reload']));check('Second reload consumes exact reserve',reserve(),max(0,state['reserve_before_reload']-12))
   state['wall'].destroy_actor();target=state['target'];setp(target,UsePistol=True)
   target.call_method('InitializeGuardPistol',args=());target.call_method('InitializeGuardPistol',args=());weapons=[a for a in unreal.GameplayStatics.get_all_actors_of_class(state['w'],PCLS) if a.get_editor_property('WeaponOwner')==target];check('Repeated guard initialization creates one pistol',len(weapons),1)
   state['details']['guard_weapon']=[{k:str(a.get_editor_property(k)) for k in ['InfiniteAmmo','AttachmentSocket','IsEquipped']} for a in weapons]
   for i in range(3):target.call_method('UpdateStealthAI',args=(1.0,))
   state.update(phase='guardshot',at=now);save();return
  if phase=='guardshot' and now-state['at']>.3:
   target=state['target'];weapon=target.get_editor_property('RangedPistol')
   if weapon:setp(weapon,NextFireTime=0.0)
   health=state['p'].get_editor_property('Health');fired=target.call_method('TryRangedAttack',args=());check('Detected visible target allows guard shot',fired,True);check('Guard bullet uses player damage system',state['p'].get_editor_property('Health'),health-12.0)
   wall=spawn(unreal.StaticMeshActor,unreal.Vector(-3100,1800,170));wall.static_mesh_component.set_mobility(unreal.ComponentMobility.MOVABLE);wall.static_mesh_component.set_static_mesh(unreal.load_asset('/Engine/BasicShapes/Cube'));wall.set_actor_scale3d(unreal.Vector(1,3,3));wall.static_mesh_component.set_collision_profile_name('BlockAll');state['wall']=wall
   state.update(phase='guardwall',at=now);save();return
  if phase=='guardwall' and now-state['at']>.4:
   target=state['target'];health=state['p'].get_editor_property('Health');weapon=target.get_editor_property('RangedPistol')
   if weapon:setp(weapon,NextFireTime=0.0)
   check('Guard cannot shoot through a solid wall',target.call_method('TryRangedAttack',args=()),False);check('Guard wall block deals no damage',state['p'].get_editor_property('Health'),health)
   state['wall'].destroy_actor();state['health_at_guard_death']=state['p'].get_editor_property('Health')
   unreal.GameplayStatics.apply_damage(target,200.0,state['p'].get_controller(),state['gun'],None);check('Damage event triggers guard death',target.get_editor_property('GuardIsDead'),True);check('Guard health clamps to zero',target.get_editor_property('GuardHealth'),0.0)
   check('Dead guard cannot shoot',target.call_method('TryRangedAttack',args=()),False);unreal.GameplayStatics.apply_damage(target,10.0,state['p'].get_controller(),state['gun'],None)
   state.update(phase='deathpose',at=now);save();return
  if phase=='deathpose' and now-state['at']>3:
   target=state['target'];mesh=target.get_component_by_class(unreal.SkeletalMeshComponent);state['details']['death_animation_mode']=str(mesh.get_editor_property('animation_mode'));check('Dead guard remains in single-node death animation','SINGLE_NODE' in str(mesh.get_editor_property('animation_mode')),True);check('Death remains latched after further damage',target.get_editor_property('GuardIsDead'),True);check('Dead guard deals no later damage',state['p'].get_editor_property('Health'),state['health_at_guard_death'])
   second=spawn(GCLS,unreal.Vector(-2500,1800,114.5),unreal.Rotator(yaw=180));setp(second,UsePistol=True);second.get_component_by_class(unreal.CharacterMovementComponent).disable_movement();second.call_method('InitializeGuardPistol',args=())
   for i in range(3):second.call_method('UpdateStealthAI',args=(1.0,))
   state['p'].call_method('ApplyHealthDamage',args=(state['p'].get_editor_property('Health'),));setp(state['gun'],NextFireTime=0.0);check('Dead player cannot fire',fire(),False);check('Live guard stops shooting at dead player',second.call_method('TryRangedAttack',args=()),False);finish()
 except Exception:finish(traceback.format_exc())
handle=unreal.register_slate_post_tick_callback(tick);save()



