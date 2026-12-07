import unreal,json,time,traceback,math
R='C:/Users/vk285/Documents/New folder/'
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);nav=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.RecastNavMesh)[0]
origin=p.get_actor_transform();start=unreal.Vector(-1500,-6000,730)
tests=[('NW_cell',(-660,5130,10),(-660,4590,10)),('NE_cell',(0,5130,10),(0,4590,10)),('SW_cell',(-660,5130,10),(-660,5640,10)),('SE_cell',(0,5130,10),(0,5640,10)),('cell_passage',(-1300,5130,10),(660,5130,10)),('exit_approach',(1785,6410,10),(1110,7310,10)),('gate_crossing',(1110,7310,10),(1110,7800,10)),('exterior_stairs',(1110,7800,10),(1110,8320,-50)),('return_from_exterior',(1110,8320,-50),(1110,7310,10)),('full_facility_exit',(-1500,-6000,730),(1110,8320,-50))]
for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor):
 if a.get_name().startswith('BP_Door_C_') and not a.get_editor_property('bIsLocked'):
  if not a.get_editor_property('bIsOpen'):a.call_method('OpenDoor',args=())
state={'i':0,'begin':None,'results':[],'waypoints':[],'wp':0}
def finish():
 try:
  aa=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor);by={a.get_name():a for a in aa};routes=[]
  for b in json.load(open(R+'phase8-preparation.json'))['before']:
   if b['label'].startswith('Floor_'):
    a=by[b['path'].rsplit('.',1)[-1]];q,e=a.get_actor_bounds(False);end=unreal.Vector(q.x,q.y,q.z+e.z+10)
    if b['label']=='Floor_Left_Middle_Chamber':end.x-=400
    if b['label']=='Floor_Lower_Central_Chamber':end.x+=400
    if b['label']=='Floor_Right_Main_Chamber':end=unreal.Vector(800,900,190)
    path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,unreal.Vector(-1500,-6000,730),end,nav);routes.append({'floor':b['label'],'valid':path.is_valid(),'partial':path.is_partial()})
  armour=[]
  for a in aa:
   if a.get_name().startswith('BP_Door_C_') and a.get_actor_label().startswith('R17_'):
    c=next(c for c in a.get_components_by_class(unreal.StaticMeshComponent) if c.get_name()=='DoorMesh');pv=c.get_attach_parent();armour.append({'label':a.get_actor_label(),'mesh':str(c.static_mesh),'pivot_yaw':pv.get_editor_property('relative_rotation').yaw,'passed':'SM_SM_Isolation_Observation_Door' in c.static_mesh.get_name() and abs(pv.get_editor_property('relative_rotation').yaw)>89})
  open(R+'phase8-runtime-navigation.json','w').write(json.dumps({'armour':armour,'routes':routes,'all_complete':len(routes)==31 and all(t['valid'] and not t['partial'] for t in routes)},indent=2))
 except Exception:open(R+'phase8-runtime-navigation.json','w').write(json.dumps({'error':traceback.format_exc()},indent=2))
 p.character_movement.stop_movement_immediately();p.set_actor_transform(origin,False,True);unreal.unregister_slate_post_tick_callback(room01_test_handle);open(R+'phase8-player-traversal.json','w').write(json.dumps({'complete':True,'results':state['results']},indent=2))
ready_at=time.monotonic()+4
def tick(dt):
 try:
  if time.monotonic()<ready_at:return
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
  if passed or elapsed>(180 if name=='full_facility_exit' else 35) or not state['valid']:
   state['results'].append({'route':name,'passed':passed,'nav_complete':state['valid'],'distance_to_goal':enddist,'feet_z':loc.z-90,'goal_z':end.z,'seconds':elapsed,'waypoints':len(state['waypoints'])});state['i']+=1;state['begin']=None;open(R+'phase8-player-traversal.json','w').write(json.dumps({'complete':False,'results':state['results']},indent=2));return
  if dist>1:p.add_movement_input(unreal.Vector(dx/dist,dy/dist,0),min(1.0,max(.20,dist/160)),True)
 except Exception:
  unreal.unregister_slate_post_tick_callback(room01_test_handle);p.set_actor_transform(origin,False,True);open(R+'phase8-player-traversal.json','w').write(json.dumps({'error':traceback.format_exc(),'results':state['results']},indent=2))
room01_test_handle=unreal.register_slate_post_tick_callback(tick)






