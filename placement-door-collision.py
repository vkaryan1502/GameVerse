import unreal,json,time,traceback
R='C:/Users/vk285/Documents/New folder/'
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);result=[]
try:
 assert json.load(open(R+'placement-player-traversal.json'))['complete']
 for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor):
  if a.get_actor_label() not in ['Facility_Door_Control_Lab','Facility_Door_Workshop_Exit','R15_A_Security_Door']:continue
  c=next(c for c in a.get_components_by_class(unreal.StaticMeshComponent) if c.get_name()=='DoorMesh');pv=c.get_attach_parent();rot=pv.get_editor_property('relative_rotation');center=a.get_actor_location()+unreal.Vector(0,0,140);v=a.get_actor_forward_vector()*65
  pv.set_relative_rotation(unreal.Rotator(),False,True)
  closed=unreal.SystemLibrary.line_trace_single(w,center-v,center+v,unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[p],unreal.DrawDebugTrace.NONE)
  pv.set_relative_rotation(rot,False,True)
  opened=unreal.SystemLibrary.line_trace_single(w,center-v,center+v,unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[p],unreal.DrawDebugTrace.NONE)
  result.append({'label':a.get_actor_label(),'closed_blocks':closed is not None,'open_clear':opened is None,'passed':closed is not None and opened is None})
 json.dump({'results':result,'passed':len(result)==3 and all(d['passed'] for d in result)},open(R+'placement-door-collision.json','w'),indent=2)
except Exception:json.dump({'error':traceback.format_exc(),'results':result},open(R+'placement-door-collision.json','w'),indent=2)
