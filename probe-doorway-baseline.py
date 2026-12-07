import unreal,json,traceback
ROOT='C:/Users/vk285/Documents/New folder/'
r={}
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();guards=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'));g=guards[0]
 r['nav_bounds']={a.get_name():str(a.get_actor_bounds(False)) for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.NavMeshBoundsVolume)}
 for d in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C')):
  o=d.get_actor_location();f=d.get_actor_forward_vector();start=o-f*220+unreal.Vector(0,0,15);end=o+f*220+unreal.Vector(0,0,15)
  p=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,start,end,g)
  r[d.get_name()]={'start':start.to_tuple(),'end':end.to_tuple(),'valid':p.is_valid() if p else False,'partial':p.is_partial() if p else True,'points':[v.to_tuple() for v in p.path_points] if p else []}
except Exception:r['error']=traceback.format_exc()
open(ROOT+'doorway-nav-baseline.json','w').write(json.dumps(r,indent=2))
