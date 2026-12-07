import unreal,json,time,traceback,math
ROOT='C:/Users/vk285/Documents/New folder/'
r={'tests':[]}
def check(n,a,e):r['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e})
def save():
 r['passed']=sum(x['passed'] for x in r['tests']);r['total']=len(r['tests']);open(ROOT+'doorway-chase-regression-tests.json','w').write(json.dumps(r,indent=2))
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();g=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'))[0];gc=g.get_controller();brain=gc.get_editor_property('brain_component');p=unreal.GameplayStatics.get_player_character(w,0)
 origG=g.get_actor_transform();origP=p.get_actor_transform();doors=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C'));d=next(x for x in doors if x.get_name()=='BP_ExitDoor_C_4');o=d.get_actor_location();f=d.get_actor_forward_vector();right=d.get_actor_right_vector()
 gc.stop_movement();g.character_movement.stop_movement_immediately();g.call_method('CancelGuardAttack');g.call_method('FinishGuardInvestigation')
 g.set_actor_location(o-f*220+unreal.Vector(0,0,90),False,True);g.set_actor_rotation(unreal.Rotator(0,d.get_actor_rotation().yaw,0),True);p.set_actor_location(o+f*330+unreal.Vector(0,0,92),False,True)
 for i in range(20):g.call_method('UpdateStealthAI',args=(.1,))
 check('Guard sees player through open doorway',g.get_editor_property('CanSeePlayer'),True);check('Existing detection enters chase',g.get_editor_property('bPlayerDetected'),True)
 brain.restart_logic();g.set_actor_tick_enabled(True);phase={'stage':'chase','at':time.monotonic(),'last':g.get_actor_location(),'cross':[]}
 def tick(dt):
  try:
   if phase['stage']=='chase':
    now=g.get_actor_location();last=phase['last'];a=(last-o).dot(f);b=(now-o).dot(f)
    if a*b<=0 and abs(a-b)>.001:
     q=last+(now-last)*(a/(a-b));phase['cross'].append(round((q-o).dot(right),2))
    phase['last']=now
    if (now-o).dot(f)>45 or time.monotonic()-phase['at']>7:
     check('Live chase crosses door plane',(now-o).dot(f)>45,True);check('Live chase uses doorway opening',any(abs(v)<35 for v in phase['cross']),True);r['chase_crossings']=phase['cross'];r['chase_end']=now.to_tuple()
     brain.stop_logic('Doorway close regression');g.set_actor_tick_enabled(False);gc.stop_movement();g.call_method('CancelGuardAttack');g.set_actor_transform(origG,False,True);p.set_actor_transform(origP,False,True)
     for door in doors:door.call_method('OpenDoor')
     phase.update(stage='closed',at=time.monotonic());save();return
   if phase['stage']=='closed' and time.monotonic()-phase['at']>3:
    for door in doors:
     center=door.get_actor_location();forward=door.get_actor_forward_vector();path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,center-forward*220+unreal.Vector(0,0,15),center+forward*220+unreal.Vector(0,0,15),g);offset=[];pts=list(path.path_points) if path else []
     for a,b in zip(pts,pts[1:]):
      da=(a-center).dot(forward);db=(b-center).dot(forward)
      if da*db<=0 and abs(da-db)>.001:offset.append((a+(b-a)*(da/(da-db))-center).dot(door.get_actor_right_vector()))
     check(door.get_name()+' closed door remains blocked',not any(abs(v)<35 for v in offset),True)
    unreal.unregister_slate_post_tick_callback(handle);r['pending']=[];save()
  except Exception:r['error']=traceback.format_exc();unreal.unregister_slate_post_tick_callback(handle);save()
 handle=unreal.register_slate_post_tick_callback(tick);r['pending']=['Live existing chase and closed-door path regression'];save()
except Exception:r['error']=traceback.format_exc();save()

