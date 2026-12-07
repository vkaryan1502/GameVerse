import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
regions={'13':[(480,1080,4620,5340,0)],'14':[(-180,1098,6300,7188,0)],'15':[(-2160,-1800,-660,720,360),(-1350,-540,-660,645,360),(-675,1380,3000,3810,0),(1005,1815,2760,4110,0)],'16':[(1380,2190,3810,6300,0),(480,840,5340,6300,0)]}
try:
 config=json.load(open(R+'phase7-check-config.json'));room=config['room'];s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();actors=s.get_all_level_actors();nav=next(a for a in actors if isinstance(a,unreal.RecastNavMesh));r['routes']=[]
 for target in config['targets']:
  name,xyz=target[:2];route_start=target[2] if len(target)>2 else config['start']
  path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,unreal.Vector(*route_start),unreal.Vector(*xyz),nav);r['routes'].append({'target':name,'valid':path.is_valid(),'partial':path.is_partial(),'waypoints':len(path.path_points)})
 r['room_actors']=0;r['bounds_errors']=[]
 for a in actors:
  if a.get_actor_label().startswith('R'+room+'_'):
   r['room_actors']+=1
   if isinstance(a,unreal.StaticMeshActor):
    p,e=a.get_actor_bounds(False)
    fits=any(p.x-e.x>=x0-1 and p.x+e.x<=x1+1 and p.y-e.y>=y0-1 and p.y+e.y<=y1+1 and p.z-e.z>=z-1 and p.z+e.z<=z+501 for x0,x1,y0,y1,z in regions[room])
    if not fits:r['bounds_errors'].append({'name':a.get_actor_label(),'min':(p-e).to_tuple(),'max':(p+e).to_tuple()})
 assert all(x['valid'] and not x['partial'] for x in r['routes']),'Room route blocked'
 assert not r['bounds_errors'],'Mesh outside assigned room'
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],True)
except Exception:r['error']=traceback.format_exc()
open(R+'phase7-room'+room+'-validation.json','w').write(json.dumps(r,indent=2))

