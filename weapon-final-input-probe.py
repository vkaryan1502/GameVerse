import unreal,json,pathlib,gc
from editor_toolset.toolsets.object import ObjectTools as OT
for f in gc.get_objects():
 if callable(f) and getattr(f,'__name__','')=='tick_input':
  try:unreal.unregister_slate_post_tick_callback(f.__globals__['input_handle'])
  except:pass
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);g=p.get_editor_property('EquippedPistol');r={'mag_after_R':g.get_editor_property('CurrentMagazineAmmo'),'reserve_after_R':g.call_method('GetReserveAmmo',args=())};OT.set_properties(g,json.dumps({'NextFireTime':0}));p.call_method('FireEquippedPistol',args=());mesh=p.get_component_by_class(unreal.SkeletalMeshComponent);anim=mesh.get_anim_instance();r['montage_after_fire']=str(anim.get_current_active_montage());r['mag_after_fire']=g.get_editor_property('CurrentMagazineAmmo');unreal.GameplayStatics.set_game_paused(w,True);before=g.get_editor_property('CurrentMagazineAmmo');r['paused_fire']=g.call_method('TryFire',args=(p.get_actor_location(),unreal.Vector(1,0,0)));r['paused_ammo_unchanged']=before==g.get_editor_property('CurrentMagazineAmmo');unreal.GameplayStatics.set_game_paused(w,False);pathlib.Path('C:/Users/vk285/Documents/New folder/weapon-final-input-results.json').write_text(json.dumps(r,indent=2))
