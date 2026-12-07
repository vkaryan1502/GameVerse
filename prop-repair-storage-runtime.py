import unreal,json,time,traceback,math
R='C:/Users/vk285/Documents/New folder/';w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);cls=unreal.load_class(None,'/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage_C');aa=list(unreal.GameplayStatics.get_all_actors_of_class(w,cls));r={'tests':[],'failures':[]};state={'phase':0,'at':unreal.GameplayStatics.get_time_seconds(w)};origin=p.get_actor_transform();cam=p.get_component_by_class(unreal.CameraComponent);camloc=list(cam.get_editor_property('relative_location').to_tuple());cr=cam.get_editor_property('relative_rotation');camrot=[cr.pitch,cr.yaw,cr.roll]
def check(n,a,e):r['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e})
def save():r['passed']=all(t['passed'] for t in r['tests']) and not r['failures'];json.dump(r,open(R+'prop-repair-storage-runtime.json','w'),indent=2)
for g in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C')):
 g.set_actor_tick_enabled(False);c=g.get_controller()
 if c:
  c.stop_movement();b=c.get_component_by_class(unreal.BrainComponent)
  if b:b.stop_logic('Storage interaction validation')
check('All placed storage is present',len(aa),100);check('All storage starts closed',sum(not a.get_editor_property('bIsOpen') and a.get_editor_property('StorageAlpha')==0 for a in aa),100)
for a in aa:a.call_method('Interact',args=(p,))
def tick(dt):
 try:
  elapsed=unreal.GameplayStatics.get_time_seconds(w)-state['at']
  if state['phase']==0 and elapsed>.1:
   check('Opening uses animated intermediate states',any(0<a.get_editor_property('StorageAlpha')<1 for a in aa),True);state['phase']=1
  elif state['phase']==1 and elapsed>1:
   opened=0
   for a in aa:
    goal=a.get_editor_property('StorageAngle');motion=a.get_editor_property('StorageMotion');pv=next(c for c in a.get_components_by_class(unreal.SceneComponent) if c.get_name()=='DoorPivot');rr=pv.get_editor_property('relative_rotation');v=rr.yaw if motion==0 else rr.roll if motion==1 else pv.get_editor_property('relative_location').y;expected=goal if motion<2 else a.get_editor_property('StorageTravel')
    ok=a.get_editor_property('bIsOpen') and abs(a.get_editor_property('StorageAlpha')-1)<.001 and abs(v-expected)<.1
    if ok:opened+=1
    else:r['failures'].append({'label':a.get_actor_label(),'motion':motion,'actual':v,'expected':expected,'alpha':a.get_editor_property('StorageAlpha')})
   check('Every door lid and drawer reaches open',opened,100);check('Completed storage stops ticking',sum(not a.is_actor_tick_enabled() for a in aa),100)
   for a in aa:a.call_method('Interact',args=(p,))
   state.update(phase=2,at=unreal.GameplayStatics.get_time_seconds(w))
  elif state['phase']==2 and elapsed>1:
   check('Every storage closes again',sum(not a.get_editor_property('bIsOpen') and a.get_editor_property('StorageAlpha')<.001 for a in aa),100)
   # Run the actual existing player E-interaction function against cabinet, crate and drawer targets.
   samples=[next(a for a in aa if a.get_actor_label().startswith('R01_Storage_0_')),next(a for a in aa if a.get_actor_label().startswith('R01_West_Equipment_Case_2_')),next(a for a in aa if a.get_actor_label().startswith('R09_Primary_Desk_Worktop_'))]
   r['player_E_trace_tests']=[]
   for a in samples:
    front=a.get_actor_right_vector();z=next(c for c in a.get_components_by_class(unreal.BoxComponent) if c.get_name()=='InteractionBox').get_editor_property('relative_location').z;target=a.get_actor_location()+unreal.Vector(0,0,z);p.set_actor_location(a.get_actor_location()+front*140+unreal.Vector(0,0,90),False,True);cp=target+front*200;cam.set_world_location(cp,False,True);cam.set_world_rotation(unreal.MathLibrary.find_look_at_rotation(cp,target),False,True);p.call_method('Interact',args=(p,));ok=a.get_editor_property('bIsOpen');r['player_E_trace_tests'].append({'label':a.get_actor_label(),'opened':ok});check('Player E trace opens '+a.get_actor_label(),ok,True)
   p.set_actor_transform(origin,False,True);cam.set_relative_location(unreal.Vector(*camloc),False,True);cam.set_relative_rotation(unreal.Rotator(pitch=camrot[0],yaw=camrot[1],roll=camrot[2]),False,True);save();unreal.unregister_slate_post_tick_callback(handle)
 except Exception:
  r['error']=traceback.format_exc();save();unreal.unregister_slate_post_tick_callback(handle)
handle=unreal.register_slate_post_tick_callback(tick)




