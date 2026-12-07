import unreal as u,pathlib,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
w=u.EditorLevelLibrary.get_pie_worlds(False)[0]
p=u.GameplayStatics.get_player_character(w,0)
g=u.GameplayStatics.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C'))[0]
start=p.get_actor_location()+u.Vector(0,0,20)
rot=p.get_base_aim_rotation(); rot.pitch=0; rot.roll=0
end=start+u.MathLibrary.get_forward_vector(rot)*125
trace=u.SystemLibrary.sphere_trace_single(w,start,end,25,u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[p],u.DrawDebugTrace.NONE,True)
o={'trace':str(trace.to_tuple()[9]) if trace else None,'guard':g.get_path_name(),'yaw':rot.yaw,'distance':p.get_distance_to(g),'rear':g.get_horizontal_dot_product_to(p),'detected':g.get_editor_property('bPlayerDetected'),'note':p.get_editor_property('IsReadingNote'),'can':p.call_method('CanPerformGameplay',args=())}
o['direct_try']=p.call_method('TryCloseCombat',args=(True,))
o['dead']=g.get_editor_property('GuardIsDead')
(r/'close-rear-key-diag.json').write_text(json.dumps(o,indent=2))
