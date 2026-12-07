import unreal,json,traceback,time,math
R='C:/Users/vk285/Documents/New folder/'
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);nav=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.RecastNavMesh)[0]
original=p.get_actor_transform();groups={}
for a in json.load(open(R+'facility-phase2-preparation.json'))['before']:
 if '/Stairs/' in a['folder']:groups.setdefault(a['folder'].split('/')[-1],[]).append(a)
tests=[]
for name,aa in groups.items():
 axis=0 if max(a['location'][0] for a in aa)-min(a['location'][0] for a in aa)>max(a['location'][1] for a in aa)-min(a['location'][1] for a in aa) else 1
 lo=min(aa,key=lambda a:a['location'][2]+a['scale'][2]*50);hi=max(aa,key=lambda a:a['location'][2]+a['scale'][2]*50)
 direction=1 if hi['location'][axis]>lo['location'][axis] else -1
 ends=[]
 for a,sgn in [(lo,-direction),(hi,direction)]:
  v=list(a['location']);v[axis]+=sgn*(a['scale'][axis]*50+100);v[2]+=a['scale'][2]*50+20
  q=unreal.NavigationSystemV1.project_point_to_navigation(w,unreal.Vector(*v),nav,None,unreal.Vector(120,120,150))
  ends.append(q)
 if all(ends):
  tests.append({'name':name+'_up','start':ends[0],'end':ends[1]});tests.append({'name':name+'_down','start':ends[1],'end':ends[0]})
state={'index':0,'started':None,'results':[],'original':original,'last':None}
def tick(dt):
 try:
  if state['index']>=len(tests):
   p.set_actor_transform(state['original'],False,True);unreal.unregister_slate_post_tick_callback(traversal_handle);open(R+'phase2-traversal.json','w').write(json.dumps({'complete':True,'results':state['results']},indent=2));return
  t=tests[state['index']]
  if state['started'] is None:
   p.character_movement.stop_movement_immediately();p.set_actor_location(t['start']+unreal.Vector(0,0,92),False,True);state['started']=time.monotonic()
  loc=p.get_actor_location();dest=t['end'];dx=dest.x-loc.x;dy=dest.y-loc.y;dist=math.sqrt(dx*dx+dy*dy);elapsed=time.monotonic()-state['started']
  if (dist<45 and abs(loc.z-90-dest.z)<60) or elapsed>7:
   state['results'].append({'name':t['name'],'passed':dist<45 and abs(loc.z-90-dest.z)<60,'distance':dist,'feet_height':loc.z-90,'target_height':dest.z,'seconds':elapsed});state['index']+=1;state['started']=None
   open(R+'phase2-traversal.json','w').write(json.dumps({'complete':False,'results':state['results']},indent=2));return
  if dist>1:p.add_movement_input(unreal.Vector(dx/dist,dy/dist,0),1.0,True)
 except Exception:
  unreal.unregister_slate_post_tick_callback(traversal_handle);open(R+'phase2-traversal.json','w').write(json.dumps({'error':traceback.format_exc(),'results':state['results']},indent=2))
traversal_handle=unreal.register_slate_post_tick_callback(tick)
