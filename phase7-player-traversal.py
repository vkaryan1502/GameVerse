import unreal,json,time,traceback,math
R='C:/Users/vk285/Documents/New folder/'
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);nav=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.RecastNavMesh)[0]
origin=p.get_actor_transform();start=unreal.Vector(-1500,-6000,730)
tests=[('13_utility_entry',(-300,5130,10),(670,4800,10)),('13_to_16_service',(660,5200,10),(660,6100,10)),('14_north_entry',(660,6100,10),(450,6840,10)),('14_repair_bench',(660,6500,10),(50,6600,10)),('15_checkpoint',(-1980,-400,370),(-1980,500,370)),('15_eastern_link',(-945,-500,370),(-945,500,370)),('15_lower_crossing',(-500,3405,10),(1410,3405,10)),('15_landing_stairs',(1410,1800,190),(1785,4000,10)),('16_main_spine',(1785,4000,10),(1785,6200,10)),('16_office_branch',(1785,4530,10),(3540,4530,10)),('16_washroom_branch',(1785,5820,10),(3540,6000,10)),('14_surgery_connection',(-1890,6630,190),(450,6840,10))]
for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor):
 loc=a.get_actor_location()
 if a.get_name().startswith('BP_Door_C_') and abs(loc.x+1980)<5 and abs(loc.y-30)<5:
  if not a.get_editor_property('bIsOpen'):a.call_method('OpenDoor',args=())
state={'i':0,'begin':None,'results':[],'waypoints':[],'wp':0}
def finish():
 try:
  aa=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor);by={a.get_name():a for a in aa};routes=[]
  for b in json.load(open(R+'phase7-preparation.json'))['before']:
   if b['label'].startswith('Floor_'):
    a=by[b['path'].rsplit('.',1)[-1]];q,e=a.get_actor_bounds(False);end=unreal.Vector(q.x,q.y,q.z+e.z+10)
    if b['label']=='Floor_Left_Middle_Chamber':end.x-=400
    if b['label']=='Floor_Lower_Central_Chamber':end.x+=400
    if b['label']=='Floor_Right_Main_Chamber':end=unreal.Vector(800,900,190)
    path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,unreal.Vector(-1500,-6000,730),end,nav);routes.append({'floor':b['label'],'valid':path.is_valid(),'partial':path.is_partial()})
  d=next(a for a in aa if a.get_name().startswith('BP_Door_C_') and abs(a.get_actor_location().x+1980)<5 and abs(a.get_actor_location().y-30)<5)
  door={'open':d.get_editor_property('bIsOpen'),'locked':d.get_editor_property('bIsLocked'),'pivot':[str(c.get_editor_property('relative_rotation')) for c in d.get_components_by_class(unreal.SceneComponent) if c.get_name()=='DoorPivot']}
  open(R+'phase7-runtime-navigation.json','w').write(json.dumps({'checkpoint':door,'routes':routes,'all_complete':len(routes)==31 and all(t['valid'] and not t['partial'] for t in routes)},indent=2))
 except Exception:open(R+'phase7-runtime-navigation.json','w').write(json.dumps({'error':traceback.format_exc()},indent=2))
 p.character_movement.stop_movement_immediately();p.set_actor_transform(origin,False,True);unreal.unregister_slate_post_tick_callback(room01_test_handle);open(R+'phase7-player-traversal.json','w').write(json.dumps({'complete':True,'results':state['results']},indent=2))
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
   state['results'].append({'route':name,'passed':passed,'nav_complete':state['valid'],'distance_to_goal':enddist,'feet_z':loc.z-90,'goal_z':end.z,'seconds':elapsed,'waypoints':len(state['waypoints'])});state['i']+=1;state['begin']=None;open(R+'phase7-player-traversal.json','w').write(json.dumps({'complete':False,'results':state['results']},indent=2));return
  if dist>1:p.add_movement_input(unreal.Vector(dx/dist,dy/dist,0),min(1.0,max(.20,dist/160)),True)
 except Exception:
  unreal.unregister_slate_post_tick_callback(room01_test_handle);p.set_actor_transform(origin,False,True);open(R+'phase7-player-traversal.json','w').write(json.dumps({'error':traceback.format_exc(),'results':state['results']},indent=2))
room01_test_handle=unreal.register_slate_post_tick_callback(tick)




