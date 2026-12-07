import unreal,json,traceback,collections
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert w.get_name()=='Underground_city_lvl';actors=s.get_all_level_actors();before=json.load(open(R+'phase6-preparation.json'))['before'];by={a.get_path_name():a for a in actors};r['missing_original']=[];r['original_transform_changes']=[]
 for b in before:
  a=by.get(b['path'])
  if not a:r['missing_original'].append(b['label']);continue
  actual=list(a.get_actor_location().to_tuple())+[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll]+list(a.get_actor_scale3d().to_tuple());expected=b['location']+b['rotation']+b['scale']
  if any(abs(x-y)>.001 for x,y in zip(actual,expected)):r['original_transform_changes'].append(b['label'])
 r['total_actors']=len(actors);r['original_count']=len(before);r['room_counts']={k:len([a for a in actors if a.get_actor_label().startswith('R'+k+'_')]) for k in ['09','10','11','12']}
 assert not r['missing_original'] and not r['original_transform_changes']
 nav=next(a for a in actors if isinstance(a,unreal.RecastNavMesh));r['routes']=[]
 for a in actors:
  if a.get_actor_label().startswith('Floor_'):
   p,e=a.get_actor_bounds(False);end=unreal.Vector(p.x,p.y,p.z+e.z+10)
   if a.get_actor_label()=='Floor_Left_Middle_Chamber':end.x-=400
   if a.get_actor_label()=='Floor_Right_Main_Chamber':end=unreal.Vector(800,900,190)
   if a.get_actor_label()=='Floor_Lower_Central_Chamber':end.x+=400
   path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,unreal.Vector(-1500,-6000,730),end,nav);r['routes'].append({'floor':a.get_actor_label(),'valid':path.is_valid(),'partial':path.is_partial()})
 assert all(t['valid'] and not t['partial'] for t in r['routes'])
 r['new_mesh_bounds_errors']=[]
 for a in actors:
  n=a.get_actor_label()
  if isinstance(a,unreal.StaticMeshActor) and n[:4] in ['R09_','R10_','R11_','R12_']:
   x0,x1,y0,y1,z={'R09_':(2910,4170,4050,5010,0),'R10_':(-3180,-1500,3000,5280,0),'R11_':(2910,4170,5370,6630,0),'R12_':(-2820,-960,6000,7260,180)}[n[:4]];p,e=a.get_actor_bounds(False)
   if p.x-e.x<x0-1 or p.x+e.x>x1+1 or p.y-e.y<y0-1 or p.y+e.y>y1+1 or p.z-e.z<z-1 or p.z+e.z>z+501:r['new_mesh_bounds_errors'].append(n)
 assert not r['new_mesh_bounds_errors']
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],True);r['dirty_maps']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
except Exception:r['error']=traceback.format_exc()
open(R+'phase6-final-validation.json','w').write(json.dumps(r,indent=2))



