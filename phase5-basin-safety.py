import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();nav=next(a for a in s.get_all_level_actors() if isinstance(a,unreal.RecastNavMesh));v=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='R07_Water_Nav_Exclusion');a=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='R07_Water_Surface')
 q=unreal.NavigationSystemV1.project_point_to_navigation(w,unreal.Vector(1760,1000,188),nav,None,unreal.Vector(20,20,35));r['basin_floor_nav_projection']=q.to_tuple() if q else None;r['water_collision']=a.get_actor_enable_collision();r['nav_area']=str(v.get_editor_property('area_class'));r['water_material']=str(a.static_mesh_component.get_material(0));assert q is None;assert not r['water_collision']
except Exception:r['error']=traceback.format_exc()
open(R+'phase5-basin-safety.json','w').write(json.dumps(r,indent=2))
