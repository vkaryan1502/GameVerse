import unreal,json,traceback,collections
R='C:/Users/vk285/Documents/New folder/';r={'light_changes':[],'small_prop_changes':[]}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();aa=s.get_all_level_actors();groups=collections.defaultdict(list)
 for a in aa:
  if isinstance(a,unreal.PointLight) and str(a.get_folder_path()).startswith('Underground_City/Interior_Lighting'):groups[str(a.get_folder_path())].append(a)
 keep=set()
 for group,lights in groups.items():
  lights.sort(key=lambda a:a.get_actor_label())
  for i,a in enumerate(lights):
   if i%3==0:keep.add(a.get_path_name())
 for a in aa:
  if isinstance(a,unreal.PointLight) and str(a.get_folder_path()).startswith('Underground_City/'):
   c=a.point_light_component;old={'intensity':c.intensity,'shadows':c.cast_shadows,'radius':c.attenuation_radius,'draw_distance':c.get_editor_property('max_draw_distance')};c.modify()
   if a.get_actor_label().startswith('Light_'):
    if c.intensity>1500:c.set_intensity(600 if 'Chamber' in a.get_actor_label() else 500)
    c.set_cast_shadows(a.get_path_name() in keep)
   if a.get_actor_label().startswith('R17_'):c.set_intensity(65);c.set_attenuation_radius(360)
   if a.get_actor_label().startswith('R18_'):c.set_intensity(170);c.set_attenuation_radius(520)
   if a.get_actor_label().startswith('R16_'):c.set_intensity(110);c.set_attenuation_radius(550)
   c.set_editor_property('max_draw_distance',2500.0);c.set_editor_property('max_distance_fade_range',500.0)
   r['light_changes'].append({'label':a.get_actor_label(),'old':old,'new':{'intensity':c.intensity,'shadows':c.cast_shadows,'radius':c.attenuation_radius,'draw_distance':c.get_editor_property('max_draw_distance')}})
  if isinstance(a,unreal.StaticMeshActor) and a.get_actor_label().startswith('R') and not a.get_actor_enable_collision():
   p,e=a.get_actor_bounds(False)
   if max(e.x,e.y,e.z)<=45:
    c=a.static_mesh_component;c.modify();c.set_cast_shadow(False);c.set_cull_distance(2200);r['small_prop_changes'].append(a.get_actor_label())
 r['shadow_point_lights_after']=sum(a.point_light_component.cast_shadows for a in aa if isinstance(a,unreal.PointLight));r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'phase9-lighting-optimization.json','w').write(json.dumps(r,indent=2))
