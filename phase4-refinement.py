import unreal,json,traceback,math
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['retuned_recess_lights']=[]
 for a in s.get_all_level_actors():
  if isinstance(a,unreal.PointLight) and str(a.get_folder_path()).startswith('Underground_City/Interior_Lighting/Rooms/Hall_'):
   c=a.point_light_component;c.set_intensity(500);c.set_light_color(unreal.LinearColor(.42,.62,.82,1));c.set_attenuation_radius(650);c.set_source_radius(35);r['retuned_recess_lights'].append(a.get_actor_label())
  if a.get_actor_label().startswith('R02_Research_Console_'):
   p=a.get_actor_location();dx=p.x-1510;dy=p.y+5220;a.set_actor_location(unreal.Vector(1510-dy,-5220+dx,p.z),False,False);rot=a.get_actor_rotation();rot.yaw+=90;a.set_actor_rotation(rot,False)
 path='/Game/Maps/Underground_City_Geometry/M_Lab_Cardboard_Brown';m=unreal.load_asset(path)
 if not m:
  m=unreal.EditorAssetLibrary.duplicate_asset('/Game/Maps/Underground_City_Geometry/M_Lab_Document_Paper',path)
  for e in unreal.MaterialEditingLibrary.get_material_expressions(m):
   if isinstance(e,unreal.MaterialExpressionConstant3Vector):e.set_editor_property('constant',unreal.LinearColor(.30,.18,.075,1))
  r['material_errors']=list(unreal.MaterialEditingLibrary.recompile_material(m));unreal.EditorAssetLibrary.save_loaded_asset(m)
 for a in s.get_all_level_actors():
  n=a.get_actor_label()
  if isinstance(a,unreal.StaticMeshActor) and (n.startswith('R04_Supply_Box_') or n in ['R04_Damaged_Packing_Case','R04_Broken_Case_Flap']):a.static_mesh_component.set_material(0,m)
 # Observation panes supplement the steel observation enclosures without altering walls.
 room='03';r['created']=[];exec(compile(open(R+'phase4-lib.py').read(),R+'phase4-lib.py','exec'))
 for side,x in [('West',-2420),('East',-640)]:box(side+'_Observation_Glass',(x,-2645,540),(470,3,200),glass,'Observation_Windows',collision=False)
 unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation')
except Exception:r['error']=traceback.format_exc()
open(R+'phase4-refinement.json','w').write(json.dumps(r,indent=2))
