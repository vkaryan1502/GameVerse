import unreal,json,pathlib,time,traceback,math
R=pathlib.Path('C:/Users/vk285/Documents/New folder');state={'phase':'waiting','at':time.monotonic(),'results':[]};routes=[('Hall central route',(-1530,-3900,820),(-1530,-6450,730)),('Across circular mechanism',(-2450,-5310,820),(-600,-5310,730)),('East Room02 stair connection',(-1530,-5310,820),(1140,-5200,910))]
cls=getattr(unreal,'EditorPythonScripting',None) or getattr(unreal,'EditorPythonScriptingLibrary',None)
cls.set_keep_python_script_alive(True)
def save():
 (R/'r01-live-route-progress.json').write_text(json.dumps({k:v for k,v in state.items() if k not in ['w','p','path','origin']},indent=2))
def finish(error=None):
 if error:state['error']=error
 state['complete']=True;save();unreal.unregister_slate_post_tick_callback(handle)
def start_route():
 i=len(state['results'])
 if i>=len(routes):finish();return
 label,start,end=routes[i];p=state['p'];w=state['w'];p.set_actor_location(unreal.Vector(*start),False,True);path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,unreal.Vector(start[0],start[1],start[2]-90),unreal.Vector(*end),p)
 if not path or not path.is_valid() or path.is_partial():
  state['results'].append({'route':label,'nav_complete':False,'walked':False});start_route();return
 state.update(phase='settle',at=time.monotonic(),path=list(path.path_points),wp=1,label=label,last_distance=1e9,stuck_at=time.monotonic());save()
def tick(dt):
 try:
  now=time.monotonic()
  if state['phase']=='waiting':
   worlds=unreal.EditorLevelLibrary.get_pie_worlds(False)
   if not worlds:
    if now-state['at']>45:finish('No PIE world appeared')
    return
   w=worlds[0];p=unreal.GameplayStatics.get_player_character(w,0)
   if not p:return
   state.update(w=w,p=p,origin=p.get_actor_transform());p.get_component_by_class(unreal.CharacterMovementComponent).set_editor_property('max_walk_speed',600.0)
   # Test only in temporary PIE: freeze guards so this measures collision and navigation.
   for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Character):
    if a!=p and 'Guard' in a.get_class().get_name():
     a.set_actor_tick_enabled(False);a.get_component_by_class(unreal.CharacterMovementComponent).disable_movement();c=a.get_controller()
     if c:c.stop_movement()
   start_route();return
  if state['phase']=='settle':
   if now-state['at']>.7:state.update(phase='walking',at=now,stuck_at=now)
   return
  p=state['p'];loc=p.get_actor_location();points=state['path']
  if state['wp']>=len(points):
   state['results'].append({'route':state['label'],'nav_complete':True,'walked':True,'end':list(loc.to_tuple()),'seconds':round(now-state['at'],2)});start_route();return
  target=points[state['wp']];delta=unreal.Vector(target.x-loc.x,target.y-loc.y,0);distance=delta.length()
  if distance<55:state['wp']+=1;state['last_distance']=1e9;state['stuck_at']=now;return
  if distance<state['last_distance']-5:state['last_distance']=distance;state['stuck_at']=now
  if now-state['stuck_at']>6 or now-state['at']>40:
   state['results'].append({'route':state['label'],'nav_complete':True,'walked':False,'position':list(loc.to_tuple()),'reason':'Movement stalled or timed out'});start_route();return
  p.add_movement_input(delta/distance,1.0,False)
 except Exception:finish(traceback.format_exc())
handle=unreal.register_slate_post_tick_callback(tick);save()

