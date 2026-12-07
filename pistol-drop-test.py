import unreal as u,json,time,traceback
W=u.EditorLevelLibrary.get_pie_worlds(False)[0];C=u.load_class(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol_C');p=u.GameplayStatics.get_player_character(W,0)
a=next(x for x in u.GameplayStatics.get_all_actors_of_class(W,C) if not x.get_editor_property('IsCollected'));m=a.get_component_by_class(u.StaticMeshComponent)
p.set_actor_location(a.get_actor_location()+u.Vector(0,0,100),False,True)
p.call_method('CanPerformGameplay',args=())
a.call_method('TryEquip',args=(p,));a.set_editor_property('CurrentMagazineAmmo',7)
r={'picked_up':p.get_editor_property('EquippedPistol')==a,'ammo_before':a.get_editor_property('CurrentMagazineAmmo')}
p.call_method('DropOwnedPistol',args=())
r.update(reference_cleared=p.get_editor_property('EquippedPistol') is None,detached=a.get_attach_parent_actor() is None,simulating=m.is_simulating_physics(),collected=a.get_editor_property('IsCollected'),ammo_after=a.get_editor_property('CurrentMagazineAmmo'),drop_distance=a.get_actor_location().distance(p.get_actor_location()))
state={'at':time.monotonic(),'r':r,'gun':a,'mesh':m,'player':p,'phase':0}
def test_drop(dt):
 try:
  if time.monotonic()-state['at']<2:return
  a=state['gun'];p=state['player'];r=state['r'];m=state['mesh']
  if state['phase']==0:
   r['landed_z']=m.get_world_location().z
   p.set_actor_location(a.get_actor_location()+u.Vector(0,0,100),False,True);a.call_method('TryEquip',args=(p,))
   r.update(repicked=p.get_editor_property('EquippedPistol')==a,physics_stopped=not m.is_simulating_physics(),ammo_repick=a.get_editor_property('CurrentMagazineAmmo'))
   a.call_method('TogglePlayerPistol',args=());p.call_method('DropOwnedPistol',args=())
   r['holstered_drop']=p.get_editor_property('EquippedPistol') is None and m.is_simulating_physics()
   state['phase']=1;state['at']=time.monotonic();return
  open('C:/Users/vk285/Documents/New folder/pistol-drop-pie.json','w').write(json.dumps(r,indent=2));u.unregister_slate_post_tick_callback(drop_test_handle);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_end_play()
 except Exception:
  open('C:/Users/vk285/Documents/New folder/pistol-drop-pie.json','w').write(json.dumps({'error':traceback.format_exc(),'checks':state['r']},indent=2));u.unregister_slate_post_tick_callback(drop_test_handle)
drop_test_handle=u.register_slate_post_tick_callback(test_drop)
