import unreal,json
R='C:/Users/vk285/Documents/New folder/';w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];aa=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor);wall=next(a for a in aa if a.get_actor_label()=='Wall_Elevated_Left_Chambers_041');ignore=[a for a in aa if a!=wall];r=[]
for x in [-1480,-1440,-1395]:
 for z in [365,500,700,850]:
  hit=unreal.SystemLibrary.line_trace_single(w,unreal.Vector(x,2350,z),unreal.Vector(x,2240,z),unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,ignore,unreal.DrawDebugTrace.NONE);r.append({'x':x,'z':z,'blocked':hit is not None})
p=unreal.GameplayStatics.get_player_character(w,0);old=p.get_actor_transform();p.set_actor_location(unreal.Vector(-1435,2370,450),False,True);end=unreal.Vector(-1435,2215,450);hit=p.set_actor_location(end,True,False);player={'blocked':hit is not None,'distance_short_of_target':(p.get_actor_location()-end).length()};p.set_actor_transform(old,False,True)
json.dump({'seam_tests':r,'player':player,'passed':all(t['blocked'] for t in r) and player['blocked'] and player['distance_short_of_target']>40},open(R+'wall-gap-collision.json','w'),indent=2)
exec(open(R+'wall-gap-player-traversal.py').read())
