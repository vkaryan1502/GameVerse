import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert w.get_name()=='Underground_city_lvl'
 actors=s.get_all_level_actors();by={a.get_actor_label():a for a in actors}
 # Leave the south entrance landing unobstructed by using an L-shaped workshop boundary.
 a=by['Facility_Partition_Workshop_Exit_B'];a.set_actor_location(unreal.Vector(1110,7125,250),False,False);a.set_actor_scale3d(unreal.Vector(.24,1.5,5))
 mesh=unreal.load_asset('/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box');wall=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Facility_Wall_WorldScale')
 a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(465,7200,250));a.set_actor_label('Facility_Partition_Workshop_Exit_Return');a.set_folder_path('Underground_City/Architecture/Partitions');a.static_mesh_component.set_static_mesh(mesh);a.set_actor_scale3d(unreal.Vector(12.9,.24,5));a.static_mesh_component.set_material(0,wall)
 # Remove high-frequency grain that produced aliasing in the first visual inspection.
 for name in ['M_Facility_Floor_WorldScale','M_Facility_Wall_WorldScale']:
  m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/'+name)
  expressions=unreal.MaterialEditingLibrary.get_material_expressions(m) if hasattr(unreal.MaterialEditingLibrary,'get_material_expressions') else []
  # Material expressions are addressable by the generated custom-node name.
  if not expressions:
   c=unreal.find_object(m,'MaterialExpressionCustom_0');expressions=[c] if c else []
  r[name]={'expressions':len(expressions)}
  for c in expressions:
   if isinstance(c,unreal.MaterialExpressionCustom):
    code=c.get_editor_property('code');c.set_editor_property('code',code.replace('sin(P.x*0.31+sin(P.y*0.29)*3+P.z*0.27)','sin(P.x*0.007+sin(P.y*0.009)*3+P.z*0.011)'))
  r[name]['errors']=list(unreal.MaterialEditingLibrary.recompile_material(m));unreal.EditorAssetLibrary.save_loaded_asset(m)
 r['doors']=[]
 for a in s.get_all_level_actors():
  if a.get_actor_label().startswith('Facility_Door_'):
   r['doors'].append({'label':a.get_actor_label(),'locked':a.get_editor_property('bIsLocked'),'pivot':[str(c.get_editor_property('relative_rotation')) for c in a.get_components_by_class(unreal.SceneComponent) if c.get_name()=='DoorPivot']})
 unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation')
 unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-2200,1500,560),unreal.Rotator(pitch=0,yaw=0,roll=0))
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-refinement.json','w').write(json.dumps(r,indent=2))
