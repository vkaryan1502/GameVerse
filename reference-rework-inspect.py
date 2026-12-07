import unreal,json,traceback,collections
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();aa=s.get_all_level_actors();assert w.get_name()=='Underground_city_lvl';r['before']=[{'path':a.get_path_name(),'label':a.get_actor_label(),'folder':str(a.get_folder_path()),'location':a.get_actor_location().to_tuple(),'rotation':[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll],'scale':a.get_actor_scale3d().to_tuple()} for a in aa];r['architecture_shadow']=[{'label':a.get_actor_label(),'shadow':a.static_mesh_component.cast_shadow,'visible':a.static_mesh_component.visible,'collision':str(a.static_mesh_component.get_collision_enabled())} for a in aa if isinstance(a,unreal.StaticMeshActor) and a.get_actor_label().startswith(('Floor_','Ceiling_','Wall_'))];r['functions']={}
 for path in ['/Engine/Functions/Engine_MaterialFunctions02/WorldAlignedTexture','/Engine/Functions/Engine_MaterialFunctions02/WorldAlignedNormal']:
  f=unreal.load_asset(path);r['functions'][path]=str(f)
  if f:
   m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Facility_Wall_WorldScale');c=unreal.MaterialEditingLibrary.create_material_expression(m,unreal.MaterialExpressionMaterialFunctionCall,0,0);c.set_material_function(f);r['functions'][path]={'asset':f.get_path_name(),'inputs':list(unreal.MaterialEditingLibrary.get_material_expression_input_names(c))};unreal.MaterialEditingLibrary.delete_material_expression(m,c)
 r['material_api']=[n for n in dir(unreal.MaterialEditingLibrary) if 'function' in n or 'input' in n];r['geometry_api']=[n for n in dir(unreal.GeometryScriptLibrary_MeshModelingFunctions) if 'bevel' in n or 'boolean' in n] if hasattr(unreal,'GeometryScriptLibrary_MeshModelingFunctions') else []
except Exception:r['error']=traceback.format_exc()
open(R+'reference-rework-inspection.json','w').write(json.dumps(r,indent=2))
