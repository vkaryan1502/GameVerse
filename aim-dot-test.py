import unreal as u,json,time,traceback
W=u.EditorLevelLibrary.get_pie_worlds(False)[0];p=u.GameplayStatics.get_player_character(W,0);C=u.load_class(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol_C');a=next(x for x in u.GameplayStatics.get_all_actors_of_class(W,C) if not x.get_editor_property('IsCollected'))
p.set_actor_location(a.get_actor_location()+u.Vector(0,0,100),False,True);a.call_method('TryEquip',args=(p,));a.set_editor_property('CurrentMagazineAmmo',10)
state={'at':time.monotonic(),'p':p,'gun':a}
def check_aim(dt):
 if time.monotonic()-state['at']<1:return
 try:
  p=state['p'];a=state['gun'];h=next(x for x in u.ObjectIterator(u.UserWidget) if x.get_world()==W and x.get_class().get_name()=='WBP_GameplayHUD_C')
  target=a.call_method('GetPlayerShotTarget',args=());origin=a.call_method('GetPlayerShotOrigin',args=());direction=a.call_method('GetPlayerShotDirection',args=());s=h.get_editor_property('AimDotSlot');o=h.get_editor_property('AimDotOutlineSlot')
  r={'target':str(target),'origin':str(origin),'direction':str(direction),'dot':str(s.get_position()),'outline':str(o.get_position()),'anchor':str(s.get_anchors()),'pc_projection_methods':[x for x in dir(p.get_controller()) if 'project' in x]}
  ammo=a.get_editor_property('CurrentMagazineAmmo');p.call_method('FireEquippedPistol',args=());r['shot_fired']=a.get_editor_property('CurrentMagazineAmmo')==ammo-1
  open('C:/Users/vk285/Documents/New folder/aim-dot-pie.json','w').write(json.dumps(r,indent=2))
 except Exception:open('C:/Users/vk285/Documents/New folder/aim-dot-pie.json','w').write(json.dumps({'error':traceback.format_exc()}))
 u.unregister_slate_post_tick_callback(aim_test_handle)
aim_test_handle=u.register_slate_post_tick_callback(check_aim)
