import unreal,json,time,traceback,math
R='C:/Users/vk285/Documents/New folder/'
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);nav=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.RecastNavMesh)[0]
origin=p.get_actor_transform();start=unreal.Vector(-1500,-6000,730)
tests=[('09_office_entry',(2550,4530,10),(3540,4530,10)),('09_bookcase',(3060,4530,10),(3950,4430,10)),('10_dorm_aisle',(-2130,3200,10),(-2130,4850,10)),('10_bunk_access',(-2130,3700,10),(-2780,4100,10)),('10_east_passage',(-2130,4850,10),(-1100,5130,10)),('11_washroom_entry',(2550,5820,10),(3540,6000,10)),('11_shower_tray',(3540,6000,10),(3350,5505,20)),('11_washbasins',(3540,6000,10),(3370,6330,10)),('12_dorm_stairs_up',(-2130,4850,10),(-1980,6200,190)),('12_dorm_stairs_down',(-1980,6200,190),(-2130,4850,10)),('12_operating_aisle',(-1980,6200,190),(-1910,7040,190)),('12_east_exit',(-1890,6630,190),(700,6810,10))]
state={'i':0,'begin':None,'results':[],'waypoints':[],'wp':0}
def finish():
 p.character_movement.stop_movement_immediately();p.set_actor_transform(origin,False,True);unreal.unregister_slate_post_tick_callback(room01_test_handle);open(R+'phase6-player-traversal.json','w').write(json.dumps({'complete':True,'results':state['results']},indent=2))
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
   state['results'].append({'route':name,'passed':passed,'nav_complete':state['valid'],'distance_to_goal':enddist,'feet_z':loc.z-90,'goal_z':end.z,'seconds':elapsed,'waypoints':len(state['waypoints'])});state['i']+=1;state['begin']=None;open(R+'phase6-player-traversal.json','w').write(json.dumps({'complete':False,'results':state['results']},indent=2));return
  if dist>1:p.add_movement_input(unreal.Vector(dx/dist,dy/dist,0),min(1.0,max(.20,dist/160)),True)
 except Exception:
  unreal.unregister_slate_post_tick_callback(room01_test_handle);p.set_actor_transform(origin,False,True);open(R+'phase6-player-traversal.json','w').write(json.dumps({'error':traceback.format_exc(),'results':state['results']},indent=2))
room01_test_handle=unreal.register_slate_post_tick_callback(tick)



