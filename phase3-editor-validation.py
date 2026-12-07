import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();nav=next(a for a in s.get_all_level_actors() if isinstance(a,unreal.RecastNavMesh));start=unreal.Vector(-1500,-6000,730);r['routes']=[]
 for a in s.get_all_level_actors():
  if a.get_actor_label().startswith('Floor_'):
   p,e=a.get_actor_bounds(False);end=unreal.Vector(p.x,p.y,p.z+e.z+10)
   if a.get_actor_label()=='Floor_Left_Middle_Chamber':end.x-=400
   if a.get_actor_label()=='Floor_Lower_Central_Chamber':end.x+=400
   path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,start,end,nav);r['routes'].append({'floor':a.get_actor_label(),'valid':path.is_valid(),'partial':path.is_partial(),'points':len(path.path_points)})
 r['original_missing']=[];r['transforms_changed']=[];by={a.get_path_name():a for a in s.get_all_level_actors()}
 for b in json.load(open(R+'phase3-preparation.json'))['before']:
  a=by.get(b['path'])
  if not a:r['original_missing'].append(b['label']);continue
  actual=list(a.get_actor_location().to_tuple())+[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll]+list(a.get_actor_scale3d().to_tuple());expected=b['location']+b['rotation']+b['scale']
  if any(abs(x-y)>.001 for x,y in zip(actual,expected)):r['transforms_changed'].append(b['label'])
 r['added_count']=len(s.get_all_level_actors())-len(json.load(open(R+'phase3-preparation.json'))['before'])
except Exception:r['error']=traceback.format_exc()
open(R+'phase3-editor-validation.json','w').write(json.dumps(r,indent=2))
