import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];nav=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.RecastNavMesh)[0];r['doors']=[]
 for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor):
  if a.get_name().startswith('BP_Door_C_'):
   d={'name':a.get_name(),'open':a.get_editor_property('bIsOpen'),'components':[]}
   for c in a.get_components_by_class(unreal.SceneComponent):
    if c.get_name() in ['DoorPivot','DoorMesh']:d['components'].append({'name':c.get_name(),'rotation':str(c.get_editor_property('relative_rotation')),'loc':c.get_editor_property('relative_location').to_tuple()})
   loc=a.get_actor_location();path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,loc+unreal.Vector(-300,0,10),loc+unreal.Vector(300,0,10),nav);d['path_valid']=path.is_valid();d['path_partial']=path.is_partial();r['doors'].append(d)
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-pie-door-validation.json','w').write(json.dumps(r,indent=2))
