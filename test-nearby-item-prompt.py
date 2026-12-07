import unreal,json,time,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
r={'tests':[]};state={'index':0,'at':0,'phase':'enter'}
def prop(o,n):return json.loads(OT.get_properties(o,n))
def call(o,n,*a):return o.call_method(n,args=a)
def check(n,a,e):r['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e})
def save():
 r['passed']=sum(x['passed'] for x in r['tests']);r['total']=len(r['tests']);open(ROOT+'nearby-item-prompt-runtime-tests.json','w').write(json.dumps(r,indent=2))
def texts():return {'prompt':str(widget.get_editor_property('PromptText').get_text()),'name':str(widget.get_editor_property('RequirementText').get_text()),'visible':widget.is_visible()}
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();p=unreal.GameplayStatics.get_player_character(w,0);widget=p.get_editor_property('InteractionWidget');inv=p.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'));origin=p.get_actor_location()
 for g in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C')):
  g.set_actor_tick_enabled(False)
  if g.get_controller():g.get_controller().get_editor_property('brain_component').stop_logic('Item prompt validation')
 items=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C'))
 cases=[]
 for id in ['Battery','Ammo','Medkit','BlueKeycard','GreenKeycard','RedKeycard']:
  a=next(a for a in items if prop(a,['ItemData'])['ItemData']['itemId']==id);data=prop(a,['ItemData'])['ItemData'];cases.append((a,data['displayName'],id))
 def tick(dt):
  try:
   if state['index']<len(cases):
    a,label,id=cases[state['index']]
    if state['phase']=='enter':
     p.set_actor_location(a.get_actor_location()+unreal.Vector(30,0,92),False,True);p.character_movement.stop_movement_immediately();state.update(phase='near',at=time.monotonic());return
    if time.monotonic()-state['at']<.25:return
    if state['phase']=='near':
     t=texts();check(id+' nearby widget visible',t['visible'],True);check(id+' displays actual item name',t['name'],label);check(id+' pickup instruction',t['prompt'],'Press E to Pick Up');r[id]=t
     p.set_actor_location(origin,False,True);p.character_movement.stop_movement_immediately();state.update(phase='away',at=time.monotonic());return
    check(id+' prompt hides after leaving',widget.is_visible(),False);state.update(index=state['index']+1,phase='enter');save();return
   if state['phase']=='enter':
    medkit=cases[2][0];p.set_actor_location(medkit.get_actor_location()+unreal.Vector(30,0,92),False,True);state.update(phase='inventory-show',at=time.monotonic());return
   if time.monotonic()-state['at']<.25:return
   if state['phase']=='inventory-show':
    call(p,'ToggleInventory');state.update(phase='inventory-hide',at=time.monotonic());return
   if state['phase']=='inventory-hide':
    check('Item prompt hidden while inventory open',widget.is_visible(),False);call(p,'CloseInventory');state.update(phase='inventory-close',at=time.monotonic());return
   if state['phase']=='inventory-close':
    check('Item prompt returns after inventory close',widget.is_visible(),True)
    item=cases[2][0];state['collected_name']=p.get_editor_property('NearbyPromptItem').get_name();call(p,'Interact',p);state.update(phase='pickup',at=time.monotonic());return
   if state['phase']=='pickup':
    cached=p.get_editor_property('NearbyPromptItem');check('Collected item no longer owns widget',cached is None or cached.get_name()!=state['collected_name'],True)
    p.set_actor_location(origin,False,True);state.update(phase='drop',at=time.monotonic());return
   if state['phase']=='drop':
    entries=prop(inv,['InventoryItems'])['InventoryItems'];index=next(i for i,d in enumerate(entries) if d['itemType']=='Medkit');check('Inventory item drops successfully',call(inv,'DropItemQuantity',index,1),True);state.update(phase='dropped-near',at=time.monotonic());return
   if state['phase']=='dropped-near':
    t=texts();check('Dropped item also shows name',[t['visible'],t['name']],[True,'Medkit'])
    state['drop']=p.get_editor_property('NearbyPromptItem');ammo=cases[1][0];state['ammo_original']=ammo.get_actor_transform();ammo.set_actor_location(origin+p.get_actor_forward_vector()*90-unreal.Vector(0,0,90),False,True);state.update(phase='nearest',at=time.monotonic());return
   if state['phase']=='nearest':
    check('Closest item wins when two items are near',texts()['name'],'Ammo');cases[1][0].set_actor_transform(state['ammo_original'],False,True);state.update(phase='nearest-restore',at=time.monotonic());return
   if state['phase']=='nearest-restore':
    check('Prompt switches back after closer item leaves',texts()['name'],'Medkit');door=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C'))[0];state['door']=door;state['drop_original']=state['drop'].get_actor_transform();o=door.get_actor_location();f=door.get_actor_forward_vector();state['drop'].set_actor_location(o+f*60,False,True);p.set_actor_location(o-f*60+unreal.Vector(0,0,92),False,True);state.update(phase='occlusion',at=time.monotonic());return
   if state['phase']=='occlusion':
    check('Closed door hides item behind it',p.get_editor_property('NearbyPromptItem') is None,True);r['door_occlusion_widget']={'texts':texts(),'locked':state['door'].get_editor_property('bIsLocked'),'overlaps':[a.get_name() for a in p.get_overlapping_actors()]};check('Door prompt restored when item is occluded',widget.is_visible() and ('Unlock' if state['door'].get_editor_property('bIsLocked') else 'Open') in texts()['prompt'],True);state['door'].call_method('OpenDoor');state.update(phase='door-opening',at=time.monotonic());return
   if state['phase']=='door-opening':
    if time.monotonic()-state['at']<1.25:return
    check('Opening door reveals nearby item name',[p.get_editor_property('ItemPromptActive'),texts()['name']],[True,'Medkit']);state['door'].call_method('OpenDoor');state.update(phase='door-closing',at=time.monotonic());return
   if state['phase']=='door-closing':
    if time.monotonic()-state['at']<1.25:return
    r['door_closed_widget']={'texts':texts(),'locked':state['door'].get_editor_property('bIsLocked')};check('Closing door restores door interaction',widget.is_visible() and ('Unlock' if state['door'].get_editor_property('bIsLocked') else 'Open') in texts()['prompt'],True);state['drop'].set_actor_transform(state['drop_original'],False,True);p.set_actor_location(origin,False,True);state.update(phase='death-prepare',at=time.monotonic());return
   if state['phase']=='death-prepare':
    unreal.GameplayStatics.apply_damage(p,1000,None,None,unreal.DamageType);state.update(phase='dead',at=time.monotonic());return
   if state['phase']=='dead':
    check('Death hides nearby item widget',widget.is_visible(),False);check('Player death remains authoritative',prop(p,['IsDead'])['IsDead'],True);r['pending']=[];unreal.unregister_slate_post_tick_callback(handle);save()
  except Exception:r['error']=traceback.format_exc();unreal.unregister_slate_post_tick_callback(handle);save()
 handle=unreal.register_slate_post_tick_callback(tick);r['pending']=['Automatic proximity name, leaving, inventory, pickup, drop and death'];save()
except Exception:r['error']=traceback.format_exc();save()
