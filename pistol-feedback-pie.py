import unreal as u,json,pathlib,traceback
from editor_toolset.toolsets.object import ObjectTools as O
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
s={}; out={}
def props(a,**kw):O.set_properties(a,json.dumps(kw))
def tick(dt):
 try:
  ws=u.EditorLevelLibrary.get_pie_worlds(False)
  if not ws:return
  w=ws[0];p=u.GameplayStatics.get_player_character(w,0); now=u.GameplayStatics.get_time_seconds(w)
  if not p or now<0.65:return
  if not s:
   G=u.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C')
   g=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,G) if a.get_actor_label()=='BP_Guard9')
   for a in u.GameplayStatics.get_all_actors_of_class(w,G):
    for n in ['PumpStealthAI','UpdateDetection']:u.SystemLibrary.clear_timer(a,n)
    c=a.get_controller()
    if c:
     c.stop_movement()
     b=c.get_component_by_class(u.BrainComponent)
     if b:b.stop_logic('Weapon feedback PIE test')
   gp=g.get_editor_property('RangedPistol')
   assert gp and gp.get_editor_property('InfiniteAmmo')
   P=u.load_class(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol_C')
   gun=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,P) if a.get_actor_label()=='WeaponSystem_Pistol_Pickup')
   gun.set_actor_location(p.get_actor_location()+u.Vector(70,0,0),False,True)
   assert gun.call_method('TryEquip',args=(p,))
   ammo_class=u.load_class(None,'/Game/Blueprints/Items/BP_Ammo.BP_Ammo_C')
   inv=p.get_component_by_class(u.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'))
   props(gun,CurrentMagazineAmmo=3)
   props(gp,CurrentMagazineAmmo=1,NextFireTime=0)
   start=g.get_actor_location()+u.Vector(0,0,65)
   s.update(gun=gun,gp=gp,inv=inv,t=now,phase=0,ray=(start,u.Vector(0,0,1)))
   out['player shot']=bool(gun.call_method('FireFromPlayer',args=())) and gun.get_editor_property('CurrentMagazineAmmo')==2
   out['guard last round']=bool(gp.call_method('TryFire',args=s['ray'])) and gp.get_editor_property('CurrentMagazineAmmo')==0
   return
  gun,gp,inv=s['gun'],s['gp'],s['inv']
  if s['phase']==0:
   particles=[a for a in u.ObjectIterator(u.ParticleSystemComponent) if 'UEDPIE_' in a.get_path_name()]
   out['muzzle effects spawned']=sum(1 for a in particles if 'P_Explosion' in str(a.get_editor_property('template')))
   ammo=u.get_default_object(u.load_class(None,'/Game/Blueprints/Items/BP_Ammo.BP_Ammo_C')).get_editor_property('ItemData')
   inv.call_method('AddItemQuantity',args=(ammo,))
   gun.call_method('Reload',args=())
   out['player reload begins']=gun.get_editor_property('IsReloading')
   s['phase']=1
  if s['phase']==1 and now-s['t']>=gp.get_editor_property('FireDelay')+0.06:
   out['guard empty attack starts reload']=not gp.call_method('TryFire',args=s['ray']) and gp.get_editor_property('IsReloading')
   out['guard blocked while reloading']=not gp.call_method('TryFire',args=s['ray'])
   s.update(phase=2,reload=now)
  if s['phase']!=2 or now-s['reload']<max(2.23,gun.get_editor_property('ReloadDuration'))+0.25:return
  out['reload diagnostics']={'player_duration':gun.get_editor_property('ReloadDuration'),'guard_duration_override':gp.get_editor_property('ReloadDuration'),'player_reserve':inv.call_method('GetAmmunitionQuantity',args=()),'player_mag':gun.get_editor_property('CurrentMagazineAmmo'),'guard_mag':gp.get_editor_property('CurrentMagazineAmmo'),'guard_reloading':gp.get_editor_property('IsReloading')}
  out['player reload added rounds']=gun.get_editor_property('CurrentMagazineAmmo')>2 and not gun.get_editor_property('IsReloading')
  out['guard magazine refilled']=gp.get_editor_property('CurrentMagazineAmmo')==gp.get_editor_property('MagazineCapacity') and not gp.get_editor_property('IsReloading')
  out['guard fires after reload']=bool(gp.call_method('TryFire',args=s['ray']))
 except:out['error']=traceback.format_exc()
 (r/'pistol-feedback-pie.json').write_text(json.dumps(out,indent=2))
 u.unregister_slate_post_tick_callback(h)
 L.editor_request_end_play()
h=u.register_slate_post_tick_callback(tick)
L.editor_request_begin_play()

