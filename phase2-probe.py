import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/'
r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
 a=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='Floor_Upper_Main')
 c=a.static_mesh_component
 c.set_material(0,unreal.load_asset('/Game/StarterContent/Materials/M_Concrete_Panels'))
 r['override']=[str(m) for m in c.get_editor_property('override_materials')]
 r['custom_input']=unreal.CustomInput.__doc__
 r['expression_input']=unreal.ExpressionInput.__doc__ if hasattr(unreal,'ExpressionInput') else None
 r['navigation_api']=[n for n in dir(unreal.NavigationSystemV1) if any(k in n for k in ['build','path','project','nav'])]
 nav=s.spawn_actor_from_class(unreal.NavMeshBoundsVolume,unreal.Vector(550,400,700))
 nav.set_actor_label('Facility_NavBounds_Phase2')
 r['nav_path']=nav.get_path_name();r['nav_bounds']=[v.to_tuple() for v in nav.get_actor_bounds(False)]
 r['nav_components']=[str(x) for x in nav.get_components_by_class(unreal.ActorComponent)]
 r['navprops']=[n for n in dir(nav) if 'brush' in n]
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-probe.json','w').write(json.dumps(r,indent=2))
