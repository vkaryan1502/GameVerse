import unreal,json,time,statistics,traceback
R='C:/Users/vk285/Documents/New folder/';w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);origin=p.get_actor_transform();pc=unreal.GameplayStatics.get_player_controller(w,0);rotation=pc.get_control_rotation();tag=json.load(open(R+'reference-profile-request.json'))['tag'];poses=[('hall',(-1530,-6100,814),90),('water',(800,900,274),0),('quarantine',(-1200,5130,94),0)];st={'i':0,'begin':None,'samples':[],'results':[]}
def profile_tick(dt):
 try:
  if st['i']>=len(poses):
   p.set_actor_transform(origin,False,True);pc.set_control_rotation(rotation);unreal.unregister_slate_post_tick_callback(profile_handle);open(R+'reference-profile-'+tag+'.json','w').write(json.dumps({'type':'PIE world frame delta; editor overhead included, not a packaged GPU benchmark','views':st['results']},indent=2));return
  name,pos,yaw=poses[st['i']]
  if st['begin'] is None:p.character_movement.stop_movement_immediately();p.set_actor_location(unreal.Vector(*pos),False,True);pc.set_control_rotation(unreal.Rotator(yaw=yaw));st['begin']=time.monotonic();st['samples']=[]
  elapsed=time.monotonic()-st['begin']
  if elapsed>2:st['samples'].append(unreal.GameplayStatics.get_world_delta_seconds(w)*1000)
  if elapsed>7:
   v=sorted(st['samples']);st['results'].append({'view':name,'frames':len(v),'median_ms':statistics.median(v),'p95_ms':v[min(len(v)-1,int(.95*len(v)))],'mean_ms':statistics.mean(v),'approx_fps':1000/statistics.mean(v)});st['i']+=1;st['begin']=None
 except Exception:
  unreal.unregister_slate_post_tick_callback(profile_handle);open(R+'reference-profile-'+tag+'.json','w').write(json.dumps({'error':traceback.format_exc()},indent=2))
profile_handle=unreal.register_slate_post_tick_callback(profile_tick)

