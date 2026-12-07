import unreal,json,traceback,time,math
R='C:/Users/vk285/Documents/New folder/'
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);nav=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.RecastNavMesh)[0]
original=p.get_actor_transform();tests=[]
for name,a,b in [('Left_Middle_South_Link',(-1080,3405,10),(-1080,2150,370)),('Door_Control_Lab',(-1680,1500,370),(-1080,1500,370)),('Door_Workshop_Exit',(810,6930,10),(1410,6930,10))]:
 tests.append({'name':name+'_forward','start':unreal.Vector(*a),'end':unreal.Vector(*b)});tests.append({'name':name+'_reverse','start':unreal.Vector(*b),'end':unreal.Vector(*a)})
state={'index':0,'started':None,'results':[],'original':original,'last':None}
def tick(dt):
 try:
  if state['index']>=len(tests):
   p.set_actor_transform(state['original'],False,True);unreal.unregister_slate_post_tick_callback(traversal_handle);open(R+'phase2-traversal-recheck.json','w').write(json.dumps({'complete':True,'results':state['results']},indent=2));return
  t=tests[state['index']]
  if state['started'] is None:
   p.character_movement.stop_movement_immediately();p.set_actor_location(t['start']+unreal.Vector(0,0,92),False,True);state['started']=time.monotonic()
  loc=p.get_actor_location();dest=t['end'];dx=dest.x-loc.x;dy=dest.y-loc.y;dist=math.sqrt(dx*dx+dy*dy);elapsed=time.monotonic()-state['started']
  if (dist<45 and abs(loc.z-90-dest.z)<60) or elapsed>7:
   state['results'].append({'name':t['name'],'passed':dist<45 and abs(loc.z-90-dest.z)<60,'distance':dist,'feet_height':loc.z-90,'target_height':dest.z,'seconds':elapsed});state['index']+=1;state['started']=None
   open(R+'phase2-traversal-recheck.json','w').write(json.dumps({'complete':False,'results':state['results']},indent=2));return
  if dist>1:p.add_movement_input(unreal.Vector(dx/dist,dy/dist,0),1.0,True)
 except Exception:
  unreal.unregister_slate_post_tick_callback(traversal_handle);open(R+'phase2-traversal-recheck.json','w').write(json.dumps({'error':traceback.format_exc(),'results':state['results']},indent=2))
traversal_handle=unreal.register_slate_post_tick_callback(tick)

