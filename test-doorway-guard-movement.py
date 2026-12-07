import unreal,json,time,traceback,math
ROOT='C:/Users/vk285/Documents/New folder/'
r={'tests':[],'runs':[]};state={'index':0,'phase':'start','at':0}
def save():
 r['passed']=sum(x['passed'] for x in r['tests']);r['total']=len(r['tests']);open(ROOT+'doorway-guard-movement-tests.json','w').write(json.dumps(r,indent=2))
def check(n,a,e):r['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e})
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();g=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'))[0];gc=g.get_controller();gc.get_editor_property('brain_component').stop_logic('Doorway movement validation');g.set_actor_tick_enabled(False);g.call_method('CancelGuardAttack');g.character_movement.set_editor_property('max_walk_speed',520.0)
 original=g.get_actor_transform();doors=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C'));runs=[(d,s) for d in doors for s in [-1,1]]
 def tick(dt):
  try:
   if state['index']>=len(runs):
    gc.stop_movement();g.set_actor_transform(original,False,True);r['pending']=[];unreal.unregister_slate_post_tick_callback(handle);save();return
   d,side=runs[state['index']];o=d.get_actor_location();f=d.get_actor_forward_vector()
   if state['phase']=='start':
    gc.stop_movement();g.character_movement.stop_movement_immediately();start=o+f*(220*side)+unreal.Vector(0,0,90);end=o-f*(220*side)+unreal.Vector(0,0,90);g.set_actor_location(start,False,True)
    state.update(phase='settle',at=time.monotonic(),goal=end,crossings=[],previous=start);return
   if state['phase']=='settle':
    if time.monotonic()-state['at']<.6:return
    state['request']=str(gc.move_to_location(state['goal'],acceptance_radius=8.0,stop_on_overlap=False,use_pathfinding=True,project_destination_to_navigation=True,can_strafe=False,allow_partial_path=False));state['path']=[v.to_tuple() for v in unreal.NavigationSystemV1.find_path_to_location_synchronously(w,g.get_actor_location(),state['goal'],g).path_points];state.update(phase='move',at=time.monotonic());return
   now=g.get_actor_location();last=state['previous'];a=(last-o).dot(f);b=(now-o).dot(f)
   if a*b<=0 and abs(a-b)>.001:
    q=last+(now-last)*(a/(a-b));state['crossings'].append(round((q-o).dot(d.get_actor_right_vector()),2))
   state['previous']=now
   dist=(now-state['goal']).length()
   if dist<25 or time.monotonic()-state['at']>4:
    name=d.get_name()+(' forward' if side==-1 else ' reverse');crossed=any(abs(v)<35 for v in state['crossings']);arrived=dist<25
    check(name+' reaches other side',arrived,True);check(name+' passes through doorway',crossed,True)
    r['runs'].append({'door':name,'request':state['request'],'path':state.get('path'),'final':now.to_tuple(),'goal':state['goal'].to_tuple(),'distance':round(dist,2),'crossing_offsets':state['crossings'],'seconds':round(time.monotonic()-state['at'],2)})
    state.update(index=state['index']+1,phase='start');save()
  except Exception:r['error']=traceback.format_exc();unreal.unregister_slate_post_tick_callback(handle);save()
 handle=unreal.register_slate_post_tick_callback(tick);r['pending']=['Guard walks through four actual open doors in both directions'];save()
except Exception:r['error']=traceback.format_exc();save()

