import unreal,json,pathlib,time,traceback
R=pathlib.Path('C:/Users/vk285/Documents/New folder');s={'phase':'door_open','at':time.monotonic(),'tests':[]};w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);I=unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C');inv=p.get_component_by_class(I);doors=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C'));door=next(d for d in doors if not d.get_editor_property('bIsLocked'));p.call_method('CloseNoteReader',args=())
def chk(n,a,e=True):s['tests'].append({'name':n,'actual':a,'expected':e,'passed':a==e})
def save():(R/'notes-regression-results.json').write_text(json.dumps(s,indent=2,default=str))
def finish(err=None):
 if err:s['error']=err
 s['complete']=True;s['passed']=not err and all(t['passed'] for t in s['tests']);save();unreal.unregister_slate_post_tick_callback(h)
def near(a,offset=unreal.Vector(0,0,95)):p.set_actor_location(a.get_actor_location()+offset,False,True)
def tick(dt):
 try:
  now=time.monotonic();phase=s['phase']
  if now-s['at']<.5:return
  if phase=='door_open':
   near(door,-door.get_actor_forward_vector()*115+unreal.Vector(0,0,95));rot=unreal.MathLibrary.find_look_at_rotation(p.get_actor_location(),door.get_actor_location()+unreal.Vector(0,0,100));p.get_controller().set_control_rotation(rot);p.call_method('Interact',args=(p,));chk('Door still opens through E after reading',door.get_editor_property('bIsOpen'));s.update(phase='door_close',at=now);save();return
  if phase=='door_close' and now-s['at']>1.3:
   p.call_method('Interact',args=(p,));chk('Door still closes through E after reading',door.get_editor_property('bIsOpen'),False);ammo=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Items/BP_Ammo.BP_Ammo_C'))[0];near(ammo,unreal.Vector(0,60,95));s['ammo_before']=inv.call_method('GetAmmunitionQuantity',args=());s.update(phase='ammo',at=now);save();return
  if phase=='ammo':
   p.call_method('Interact',args=(p,));chk('Ammo pickup still adds rounds through E',inv.call_method('GetAmmunitionQuantity',args=()),s['ammo_before']+5);guns=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol_C'));gun=next(g for g in guns if not g.get_editor_property('IsEquipped'));near(gun,unreal.Vector(30,0,95));s.update(phase='pistol',at=now);save();return
  if phase=='pistol':
   p.call_method('Interact',args=(p,));chk('Pistol pickup still equips through E',bool(p.get_editor_property('EquippedPistol')));cards=[a for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C')) if 'Keycard' in a.get_class().get_name()]
   if cards:s['card']=cards[0].get_path_name();near(cards[0],unreal.Vector(0,55,95));s.update(phase='keycard',at=now);save();return
   finish('No existing keycard available for regression');return
  if phase=='keycard':
   c=unreal.find_object(None,s['card']);p.call_method('Interact',args=(p,));chk('Keycard pickup still collects through E',not unreal.SystemLibrary.is_valid(c) or c.get_editor_property('IsCollected'));n=next(n for n in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Items/BP_InteractableNote.BP_InteractableNote_C')) if str(n.get_editor_property('NoteID'))=='Z13_DIRECTIVE_04');near(n,unreal.Vector(-80,0,95));p.get_controller().set_control_rotation(unreal.Rotator(yaw=0,pitch=-10));p.call_method('RefreshNearbyItemPrompt',args=());finish()
 except Exception:finish(traceback.format_exc())
h=unreal.register_slate_post_tick_callback(tick);save()
