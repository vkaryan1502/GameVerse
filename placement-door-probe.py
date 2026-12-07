import unreal,json,time,traceback
R='C:/Users/vk285/Documents/New folder/'
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();p=None;result=[]
try:
 assert json.load(open(R+'placement-player-traversal.json'))['complete']
 for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
  if a.get_actor_label() not in ['Facility_Door_Control_Lab','Facility_Door_Workshop_Exit','R15_A_Security_Door']:continue
  c=next(c for c in a.get_components_by_class(unreal.StaticMeshComponent) if c.get_name()=='DoorMesh');pv=c.get_attach_parent();rot=pv.get_editor_property('relative_rotation');center=a.get_actor_location()+unreal.Vector(0,0,140);v=a.get_actor_forward_vector()*65
  pv.set_relative_rotation(unreal.Rotator(),False,True)
  closed=unreal.SystemLibrary.line_trace_single(w,center-v,center+v,unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE)
  pv.set_relative_rotation(unreal.Rotator(yaw=90),False,True)
  opened=unreal.SystemLibrary.line_trace_single(w,center-v,center+v,unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE)
  pv.set_relative_rotation(rot,False,True)
  result.append({'label':a.get_actor_label(),'closed':str(closed),'opened':str(opened)})
 json.dump({'results':result,'probed':True},open(R+'placement-door-probe.json','w'),indent=2)
except Exception:json.dump({'error':traceback.format_exc(),'results':result},open(R+'placement-door-probe.json','w'),indent=2)


