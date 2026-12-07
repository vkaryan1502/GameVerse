import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
regions={'17':[(-840,-480,4260,4920,0),(-180,180,4260,4920,0),(-840,-480,5340,5940,0),(-180,180,5340,5940,0),(-1500,1080,4920,5340,0)],'18':[(1122,2400,6300,7560,0),(-180,2400,7212,7560,0)]}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();aa=s.get_all_level_actors();r['bounds_errors']=[];r['closed_armour']=[];r['room_counts']={k:len([a for a in aa if a.get_actor_label().startswith('R'+k+'_')]) for k in regions}
 for a in aa:
  n=a.get_actor_label();key=n[1:3]
  if isinstance(a,unreal.StaticMeshActor) and n.startswith('R') and key in regions and n[3:4]=='_':
   p,e=a.get_actor_bounds(False)
   if not any(p.x-e.x>=x0-1 and p.x+e.x<=x1+1 and p.y-e.y>=y0-1 and p.y+e.y<=y1+1 and p.z-e.z>=z-1 and p.z+e.z<=z+501 for x0,x1,y0,y1,z in regions[key]):r['bounds_errors'].append({'name':n,'min':(p-e).to_tuple(),'max':(p+e).to_tuple()})
   if n.startswith('R17_') and '_Armour_' in n:r['closed_armour'].append({'name':a.get_name(),'label':n,'location':a.get_actor_location().to_tuple(),'parent':str(a.root_component.get_attach_parent())})
 nav=next(a for a in aa if isinstance(a,unreal.RecastNavMesh));r['exit_approach_routes']=[]
 for end in [(1510,6930,10),(1110,7310,10),(1800,7080,10)]:
  p=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,unreal.Vector(1785,6410,10),unreal.Vector(*end),nav);r['exit_approach_routes'].append({'target':end,'valid':p.is_valid(),'partial':p.is_partial()})
 assert not r['bounds_errors'];assert len(r['closed_armour'])==0;assert all(x['valid'] and not x['partial'] for x in r['exit_approach_routes'])
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],True)
except Exception:r['error']=traceback.format_exc()
open(R+'phase8-regional-validation.json','w').write(json.dumps(r,indent=2))

