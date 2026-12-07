import unreal,json,time,traceback,math
R='C:/Users/vk285/Documents/New folder/'
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);nav=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.RecastNavMesh)[0]
origin=p.get_actor_transform();start=unreal.Vector(-1500,-6000,730)
tests=[('07_north_access_down',(1760,405,290),(1760,70,190)),('07_south_access_up',(1760,1920,190),(1760,1595,290))]
for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor):
 if a.get_name().startswith('BP_Door_C_') and abs(a.get_actor_location().x+1380)<10 and not a.get_editor_property('bIsOpen'):a.call_method('OpenDoor',args=())
state={'i':0,'begin':None,'results':[],'waypoints':[],'wp':0}
def finish():
 p.character_movement.stop_movement_immediately();p.set_actor_transform(origin,False,True);unreal.unregister_slate_post_tick_callback(room01_test_handle);open(R+'phase5-basin-stair-recheck.json','w').write(json.dumps({'complete':True,'results':state['results']},indent=2))
def tick(dt):
 try:
  if state['i']>=len(tests):finish();return
  name,startxyz,xyz=tests[state['i']];start=unreal.Vector(*startxyz);end=unreal.Vector(*xyz)
  if state['begin'] is None:
   p.character_movement.stop_movement_immediately();p.set_actor_location(start+unreal.Vector(0,0,84),False,True)
   path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,start,end,nav)
   state['valid']=path.is_valid() and not path.is_partial();state['waypoints']=list(path.path_points);state['wp']=1 if len(path.path_points)>1 else 0;state['begin']=time.monotonic()
  loc=p.get_actor_location();elapsed=time.monotonic()-state['begin'];dest=end
  if state['wp']<len(state['waypoints']):dest=state['waypoints'][state['wp']]
  dx=dest.x-loc.x;dy=dest.y-loc.y;dist=math.hypot(dx,dy)
  if dist<12 and state['wp']<len(state['waypoints'])-1:state['wp']+=1;return
  enddist=math.hypot(end.x-loc.x,end.y-loc.y);passed=enddist<50 and abs(loc.z-90-end.z)<60
  if passed or elapsed>35 or not state['valid']:
   state['results'].append({'route':name,'passed':passed,'nav_complete':state['valid'],'distance_to_goal':enddist,'feet_z':loc.z-90,'goal_z':end.z,'seconds':elapsed,'waypoints':len(state['waypoints'])});state['i']+=1;state['begin']=None;open(R+'phase5-basin-stair-recheck.json','w').write(json.dumps({'complete':False,'results':state['results']},indent=2));return
  if dist>1:p.add_movement_input(unreal.Vector(dx/dist,dy/dist,0),min(1.0,max(.20,dist/160)),True)
 except Exception:
  unreal.unregister_slate_post_tick_callback(room01_test_handle);p.set_actor_transform(origin,False,True);open(R+'phase5-basin-stair-recheck.json','w').write(json.dumps({'error':traceback.format_exc(),'results':state['results']},indent=2))
room01_test_handle=unreal.register_slate_post_tick_callback(tick)



