import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'converted':[]}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors()
 for a in aa:
  n=a.get_actor_label()
  if not isinstance(a,unreal.PointLight) or not n.startswith('Light_') or not str(a.get_folder_path()).startswith('Underground_City/Interior_Lighting'):continue
  old=a.point_light_component;b=s.spawn_actor_from_class(unreal.SpotLight,a.get_actor_location(),unreal.MathLibrary.make_rot_from_x(unreal.Vector(0,0,-1)));b.set_actor_label(n);b.set_folder_path(a.get_folder_path());c=b.spot_light_component;c.set_mobility(unreal.ComponentMobility.MOVABLE);c.set_intensity(old.intensity*1.5);c.set_light_color(old.get_light_color());c.set_attenuation_radius(max(800,old.attenuation_radius));c.set_outer_cone_angle(75);c.set_inner_cone_angle(45);c.set_cast_shadows(old.cast_shadows);c.set_source_radius(18);c.set_editor_property('max_draw_distance',3500.0);c.set_editor_property('max_distance_fade_range',500.0);r['converted'].append({'label':n,'old_path':a.get_path_name(),'new_path':b.get_path_name()});s.destroy_actor(a)
 for a in s.get_all_level_actors():
  if isinstance(a,unreal.PointLight) and a.get_actor_label().startswith('R01_'):
   c=a.point_light_component;c.set_editor_property('max_draw_distance',4500.0)
   if 'Task_Light' in a.get_actor_label():c.set_attenuation_radius(650)
 f=unreal.load_asset('/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedNormal');r['normal_defaults']={}
 for e in unreal.MaterialEditingLibrary.get_material_function_expressions(f):
  if isinstance(e,unreal.MaterialExpressionFunctionInput) and str(e.get_editor_property('input_name')) in ['WorldSpace','Use High Quality Normals']:
   p=e.get_editor_property('preview_value');r['normal_defaults'][str(e.get_editor_property('input_name'))]=[p.x,p.y,p.z,p.w]
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-directional-practicals.json','w').write(json.dumps(r,indent=2))
