import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
 d=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='Facility_Door_Control_Lab')
 r['components']=[{'name':c.get_name(),'loc':c.get_editor_property('relative_location').to_tuple(),'parent':str(c.get_attach_parent())} for c in d.get_components_by_class(unreal.SceneComponent)]
 # Navigation projection and paths from Room 01 to each floor centre.
 floors=[a for a in s.get_all_level_actors() if a.get_actor_label().startswith('Floor_')]
 nav=next(a for a in s.get_all_level_actors() if isinstance(a,unreal.RecastNavMesh))
 r['build']=unreal.NavigationSystemV1.is_navigation_being_built(w);r['routes']=[]
 start=unreal.Vector(-1530,-5310,730)
 for a in floors:
  p,e=a.get_actor_bounds(False);end=unreal.Vector(p.x,p.y,p.z+e.z+10)
  proj=unreal.NavigationSystemV1.project_point_to_navigation(w,end,nav,None,unreal.Vector(100,100,100))
  path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,start,end,nav)
  r['routes'].append({'floor':a.get_actor_label(),'end':end.to_tuple(),'projected':proj.to_tuple() if proj else None,'valid':path.is_valid() if path else False,'partial':path.is_partial() if path else None,'points':len(path.path_points) if path else 0})
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-path-audit.json','w').write(json.dumps(r,indent=2))
