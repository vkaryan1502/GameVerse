import time
exec(compile((__import__('pathlib').Path('C:/Users/vk285/Documents/New folder/pistol-selection.py')).read_text(encoding='utf-8-sig'),'pistol-selection.py','exec'),globals())
if out.get('saved'):
 level=u.get_editor_subsystem(u.LevelEditorSubsystem)
 debug={'aim':[B._get_node_info(n).type_id for n in B.find_nodes(graph(player,'Aim'))],'pie_api':[n for n in dir(level) if 'play' in n.lower()]}
 (r/'pistol-selection-aim-probe.json').write_text(json.dumps(debug,indent=2))
 checks={}
 start=time.monotonic()
 def test(dt):
  worlds=u.EditorLevelLibrary.get_pie_worlds(False)
  if not worlds:
   if time.monotonic()-start<45:return
   checks['error']='No PIE world'
  else:
   w=worlds[0]
   p=u.GameplayStatics.get_player_character(w,0)
   if not p or u.GameplayStatics.get_time_seconds(w)<0.7:return
   try:
    cls=u.load_class(None,path(pistol)+'_C')
    gun=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,cls) if a.get_actor_label()=='WeaponSystem_Pistol_Pickup')
    gun.set_actor_location(p.get_actor_location()+u.Vector(100,0,0),False,True)
    checks['pickup']=bool(gun.call_method('TryEquip',args=(p,)))
    ammo=gun.get_editor_property('CurrentMagazineAmmo')
    p.call_method('ToggleOwnedPistol',args=())
    checks['holstered']=not gun.get_editor_property('IsEquipped') and bool(gun.is_hidden())
    checks['holstered fire blocked']=not gun.call_method('FireFromPlayer',args=())
    p.call_method('ToggleOwnedPistol',args=())
    checks['equipped']=gun.get_editor_property('IsEquipped') and not gun.is_hidden()
    checks['same pistol']=p.get_editor_property('EquippedPistol')==gun
    checks['same ammo']=ammo==gun.get_editor_property('CurrentMagazineAmmo')
    checks['duplicate blocked']=not gun.call_method('TryEquip',args=(p,))
   except:checks['error']=traceback.format_exc()
  (r/'pistol-selection-pie.json').write_text(json.dumps(checks,indent=2))
  u.unregister_slate_post_tick_callback(handle)
  if worlds:level.editor_request_end_play()
 assert u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world().get_path_name().startswith("/Game/Maps/LVL_Facility.")
 if hasattr(level,'editor_request_begin_play'):
  handle=u.register_slate_post_tick_callback(test)
  level.editor_request_begin_play()


