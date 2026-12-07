import unreal as u,pathlib,time,json,traceback
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
l=u.get_editor_subsystem(u.LevelEditorSubsystem)
out={'samples':[]}
state={}
def tick(dt):
 try:
  worlds=u.EditorLevelLibrary.get_pie_worlds(False)
  if not worlds:return
  w=worlds[0]
  now=u.GameplayStatics.get_time_seconds(w)
  if now<1:return
  if not state:
   cls=u.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C')
   g=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,cls) if a.get_actor_label()=='BP_Guard9')
   m=g.get_component_by_class(u.SkeletalMeshComponent)
   state.update(g=g,m=m,start=now,last=now)
   out['standing']=m.get_socket_location('pelvis').z
   u.GameplayStatics.apply_damage(g,500,None,None,None)
   return
  if now-state['last']<0.22:return
  state['last']=now
  g,m=state['g'],state['m']
  out['samples'].append({'t':round(now-state['start'],2),'pelvis':round(m.get_socket_location('pelvis').z,2),'head':round(m.get_socket_location('head').z,2),'mode':str(m.get_animation_mode()),'pos':m.get_position(),'playing':m.is_playing()})
  if now-state['start']<4:return
  out['dead']=g.get_editor_property('GuardIsDead')
  out['grounded']=out['standing']-out['samples'][-1]['pelvis']>45
 except:out['error']=traceback.format_exc()
 (r/'guard-death-playback-pie.json').write_text(json.dumps(out,indent=2))
 u.unregister_slate_post_tick_callback(h)
h=u.register_slate_post_tick_callback(tick)
l.editor_request_begin_play()
