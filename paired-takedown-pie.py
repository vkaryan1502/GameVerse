import unreal as u, pathlib,json,traceback
from editor_toolset.toolsets.object import ObjectTools as O
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
s={};out={}
def tick(dt):
 try:
  ws=u.EditorLevelLibrary.get_pie_worlds(False)
  if not ws:return
  w=ws[0];p=u.GameplayStatics.get_player_character(w,0); now=u.GameplayStatics.get_time_seconds(w)
  if not p or now<.8:return
  if not s:
   cls=u.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C')
   guards=u.GameplayStatics.get_all_actors_of_class(w,cls);g=guards[0]
   for a in guards:
    for n in ['PumpStealthAI','UpdateDetection']:u.SystemLibrary.clear_timer(a,n)
    c=a.get_controller()
    if c:
     c.stop_movement()
     b=c.get_component_by_class(u.BrainComponent)
     if b:b.stop_logic('PIE melee test')
   p.set_actor_rotation(u.Rotator(yaw=0),True)
   loc=p.get_actor_location()+u.Vector(0,-600,0)
   p.set_actor_location(loc,False,True)
   g.set_actor_location(loc+u.Vector(260,0,0),False,True)
   out['out of range rejected']=not p.call_method('TryCloseCombat',args=(False,))
   g.set_actor_location(loc+u.Vector(98,0,0),False,True)
   g.set_actor_rotation(u.Rotator(yaw=180),True)
   before=g.get_editor_property('GuardHealth')
   a=p.get_actor_location()+u.Vector(0,0,24)
   b=a+p.get_actor_forward_vector()*120
   trace=u.SystemLibrary.sphere_trace_single(w,a,b,22,u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[p],u.DrawDebugTrace.NONE,True)
   out['trace']=[str(x) for x in trace.to_tuple()]
   out['positions']=[str(p.get_actor_location()),str(g.get_actor_location()),str(p.get_actor_forward_vector())]
   out['collision']=str(g.get_component_by_class(u.CapsuleComponent).get_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY))
   out['state']=[p.call_method('CanPerformGameplay',args=()),str(p.get_editor_property('EquippedPistol')),p.get_editor_property('NextCloseCombatTime'),before]
   p.call_method('Interact',args=(p,))
   out['front E does no damage']=g.get_editor_property('GuardHealth')==before
   p.call_method('FireEquippedPistol',args=())
   out['left click melee deals 35 damage']=abs(g.get_editor_property('GuardHealth')-(before-35))<0.01
   anim=p.get_component_by_class(u.SkeletalMeshComponent).get_anim_instance()
   out['direct melee after input']=p.call_method('TryCloseCombat',args=(False,))
   out['melee montage active']='MM_Attack_01_Montage' in str(anim.get_current_active_montage())
   after=g.get_editor_property('GuardHealth')
   p.call_method('Interact',args=(p,))
   p.call_method('FireEquippedPistol',args=())
   out['repeat left click blocked during swing']=g.get_editor_property('GuardHealth')==after
   s.update(t=now,g=g)
   return
  if now-s['t']<1.15:return
  if s.get('takedown'):
   g=s['g']
   if now-s['takedown']<4.7:return
   mesh=g.get_component_by_class(u.SkeletalMeshComponent)
   out['victim ragdoll']=mesh.is_simulating_physics('pelvis')
   out['victim settled low']=mesh.get_socket_location('pelvis').z<60
  else:
   g=s['g'];g.set_actor_rotation(u.Rotator(yaw=0),True)
   O.set_properties(g,json.dumps({'PlayerDetected':False}))
   p.call_method('Interact',args=(p,))
   out['E from behind takes guard down']=g.get_editor_property('GuardIsDead')
   out['guard health zero']=g.get_editor_property('GuardHealth')==0
   out['attacker takedown montage active']='SE_AM_M_relaxed_takedown_stand_B_A' in str(p.get_component_by_class(u.SkeletalMeshComponent).get_anim_instance().get_current_active_montage())
   out['victim takedown selected']=g.get_editor_property('UseRearTakedownFall')
   s['takedown']=now
   return
 except:out['error']=traceback.format_exc()
 (r/'paired-takedown-pie.json').write_text(json.dumps(out,indent=2))
 u.unregister_slate_post_tick_callback(h)
 L.editor_request_end_play()
h=u.register_slate_post_tick_callback(tick)
L.editor_request_begin_play()






