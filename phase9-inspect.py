import unreal,json,traceback,collections
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();aa=s.get_all_level_actors();assert w.get_name()=='Underground_city_lvl'
 r['before']=[{'path':a.get_path_name(),'label':a.get_actor_label(),'folder':str(a.get_folder_path()),'location':a.get_actor_location().to_tuple(),'rotation':[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll],'scale':a.get_actor_scale3d().to_tuple()} for a in aa]
 r['classes']=dict(collections.Counter(a.get_class().get_name() for a in aa));r['lights']=[];r['postprocess']=[];r['missing_meshes']=[];r['floors']=[];r['mesh_groups']=collections.Counter()
 for a in aa:
  if isinstance(a,unreal.Light):
   c=a.light_component;v={'label':a.get_actor_label(),'folder':str(a.get_folder_path()),'pos':a.get_actor_location().to_tuple(),'class':a.get_class().get_name(),'intensity':c.intensity,'shadow':c.cast_shadows,'mobility':str(c.mobility)}
   for prop in ['attenuation_radius','max_draw_distance','max_distance_fade_range']:
    try:v[prop]=c.get_editor_property(prop)
    except:pass
   r['lights'].append(v)
  if isinstance(a,unreal.PostProcessVolume):r['postprocess'].append({'name':a.get_actor_label(),'unbound':a.unbound,'settings':str(a.settings)})
  if isinstance(a,unreal.StaticMeshActor):
   c=a.static_mesh_component
   if not c.static_mesh:r['missing_meshes'].append(a.get_actor_label())
   else:r['mesh_groups'][c.static_mesh.get_path_name()]+=1
   if a.get_actor_label().startswith('Floor_'):
    p,e=a.get_actor_bounds(False);r['floors'].append({'label':a.get_actor_label(),'centre':p.to_tuple(),'extent':e.to_tuple()})
 r['api']={'decal':unreal.DecalComponent.__doc__,'pp':unreal.PostProcessSettings.__doc__,'ism':unreal.InstancedStaticMeshComponent.add_instances.__doc__}
except Exception:r['error']=traceback.format_exc()
open(R+'phase9-inspection.json','w').write(json.dumps(r,indent=2))
