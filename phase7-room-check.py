import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 config=json.load(open(R+'phase7-check-config.json'));room=config['room'];s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();actors=s.get_all_level_actors();nav=next(a for a in actors if isinstance(a,unreal.RecastNavMesh));r['routes']=[]
 for name,xyz in config['targets']:
  path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,unreal.Vector(*config['start']),unreal.Vector(*xyz),nav);r['routes'].append({'target':name,'valid':path.is_valid(),'partial':path.is_partial(),'waypoints':len(path.path_points)})
 r['bounds_errors']=[];r['room_actors']=0
 for a in actors:
  if a.get_actor_label().startswith('R'+room+'_'):
   r['room_actors']+=1
   if isinstance(a,unreal.TextRenderActor):a.set_folder_path('Underground_City/Room_'+room+'/Signage')
   if isinstance(a,unreal.PointLight):a.set_folder_path('Underground_City/Room_'+room+'/Lighting')
   if isinstance(a,unreal.StaticMeshActor):
    p,e=a.get_actor_bounds(False)
    if p.z-e.z<config['floor']-1 or p.z+e.z>config['floor']+501:r['bounds_errors'].append({'name':a.get_actor_label(),'min_z':p.z-e.z,'max_z':p.z+e.z})
 assert all(x['valid'] and not x['partial'] for x in r['routes']), 'Room route blocked'
 assert not r['bounds_errors'],'Mesh outside floor/ceiling'
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],True)
except Exception:r['error']=traceback.format_exc()
open(R+'phase7-room'+room+'-validation.json','w').write(json.dumps(r,indent=2))



