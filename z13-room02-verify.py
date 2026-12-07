import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder')
w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall')
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
actors=list(s.get_all_level_actors());checks=[]
def trace(p,q):
 h=unreal.SystemLibrary.line_trace_single(w,unreal.Vector(*p),unreal.Vector(*q),unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE)
 return bool(h and unreal.GameplayStatics.break_hit_result(h)[0])
for x,y in [(0,-1100),(0,-1300),(0,-1400),(300,-1800),(0,-2000),(-280,-2250),(280,-2450)]:
 checks.append({'point':[x,y],'floor':trace((x,y,260),(x,y,200)),'roof':trace((x,y,680),(x,y,820))})
for x in [-280,280]:checks.append({'side_route':x,'clear':not trace((x,-1430,330),(x,-2700,330))})
result={'map':w.get_path_name(),'room_actor_count':sum(a.get_actor_label().startswith('R02_Z13_') for a in actors),'checks':checks,'tanks':sum(a.get_actor_label().startswith('R02_Z13_Tank_Base') for a in actors),'gate_removed':not any(a.get_actor_label()=='Rear_Sealed_Gate' for a in actors)}
(R/'z13-room02-validation.json').write_text(json.dumps(result,indent=2))
