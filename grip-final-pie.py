import unreal as u,json,pathlib,time,traceback
from editor_toolset.toolsets.object import ObjectTools as O
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
out={}
q={}
def test(dt):
 ws=u.EditorLevelLibrary.get_pie_worlds(False)
 if not ws:return
 w=ws[0];p=u.GameplayStatics.get_player_character(w,0)
 if not p or u.GameplayStatics.get_time_seconds(w)<0.6:return
 try:
  if not q:
   cls=u.load_class(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol_C')
   gun=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,cls) if a.get_actor_label()=='WeaponSystem_Pistol_Pickup')
   gun.set_actor_location(p.get_actor_location()+u.Vector(75,0,0),False,True)
   assert gun.call_method('TryEquip',args=(p,))
   q.update(gun=gun,at=time.monotonic())
   return
  if time.monotonic()-q['at']<0.6:return
  gun=q['gun'];sk=p.get_component_by_class(u.SkeletalMeshComponent)
  root=gun.get_editor_property('root_component')
  st=sk.get_socket_transform('WeaponSocket')
  offset=root.get_editor_property('relative_location')
  pitch=root.get_editor_property('relative_rotation').pitch
  out['saved offset reached the equipped pistol']=abs(offset.x+120)<0.1 and abs(offset.z-155)<0.1 and abs(pitch+25)<0.1
  out['shift from original socket center cm']=(st.translation-gun.get_actor_location()).length()
  out['mesh scale']=str(gun.get_editor_property('ItemMesh').get_editor_property('relative_scale3d'))
  p.call_method('ToggleOwnedPistol',args=())
  out['holsters']=not gun.get_editor_property('IsEquipped')
  p.call_method('ToggleOwnedPistol',args=())
  out['re-equips on the same grip']=gun.get_editor_property('IsEquipped') and (root.get_editor_property('relative_location')-offset).length()<0.01
  O.set_properties(gun,json.dumps({'CurrentMagazineAmmo':3}))
  out['firing consumes one round']=bool(gun.call_method('FireFromPlayer',args=())) and gun.get_editor_property('CurrentMagazineAmmo')==2
  out['fire montage played']=bool(sk.get_anim_instance().get_current_active_montage())
  cam=p.get_component_by_class(u.CameraComponent)
  cam.detach_from_component(u.DetachmentRule.KEEP_WORLD,u.DetachmentRule.KEEP_WORLD,u.DetachmentRule.KEEP_WORLD)
  cam.set_editor_property('use_pawn_control_rotation',False)
  cam.set_field_of_view(52)
  target=sk.get_socket_location('WeaponSocket')
  pos=target+p.get_actor_right_vector()*-58+p.get_actor_forward_vector()*12+u.Vector(0,0,13)
  cam.set_world_location_and_rotation(pos,u.MathLibrary.find_look_at_rotation(pos,target),False,True)
 except:out['error']=traceback.format_exc()
 (r/'grip-final-pie.json').write_text(json.dumps(out,indent=2))
 u.unregister_slate_post_tick_callback(h)
h=u.register_slate_post_tick_callback(test)
L.editor_request_begin_play()
