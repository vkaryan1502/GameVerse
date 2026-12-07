import unreal,json,traceback
ROOT='C:/Users/vk285/Documents/New folder/'
r={}
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert w.get_name()=='Underground_city_lvl'
 r['before']=[{'path':a.get_path_name(),'label':a.get_actor_label(),'class':a.get_class().get_path_name(),'folder':str(a.get_folder_path()),'location':a.get_actor_location().to_tuple(),'rotation':[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll],'scale':a.get_actor_scale3d().to_tuple()} for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()]
 r['dirty_maps']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
 r['material_api']={n:str(getattr(unreal.MaterialEditingLibrary,n).__doc__) for n in ['get_scalar_parameter_names','get_scalar_parameter_default_value','get_texture_parameter_names','get_texture_parameter_default_value','create_material_expression','connect_material_property','connect_material_expressions','recompile_material','set_material_instance_scalar_parameter_value','set_material_instance_texture_parameter_value'] if hasattr(unreal.MaterialEditingLibrary,n)}
 r['materials']={}
 for name in ['M_Concrete_Poured','M_Concrete_Panels','M_Concrete_Tiles','M_Metal_Steel','M_Metal_Rust']:
  m=unreal.load_asset('/Game/StarterContent/Materials/'+name);r['materials'][name]={'scalars':{str(p):unreal.MaterialEditingLibrary.get_scalar_parameter_default_value(m,p) for p in unreal.MaterialEditingLibrary.get_scalar_parameter_names(m)},'textures':{str(p):str(unreal.MaterialEditingLibrary.get_texture_parameter_default_value(m,p)) for p in unreal.MaterialEditingLibrary.get_texture_parameter_names(m)}}
 r['brush_api']={'CubeBuilder':hasattr(unreal,'CubeBuilder'),'builder_build':hasattr(unreal.CubeBuilder,'build') if hasattr(unreal,'CubeBuilder') else False,'factory_box_volume':hasattr(unreal,'ActorFactoryBoxVolume')}
 if r['brush_api']['builder_build']:r['brush_build_doc']=unreal.CubeBuilder.build.__doc__
 r['spawn_doc']=unreal.EditorActorSubsystem.spawn_actor_from_class.__doc__
except Exception:r['error']=traceback.format_exc()
open(ROOT+'facility-phase2-preparation.json','w').write(json.dumps(r,indent=2))
