import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 path='/Game/Maps/Underground_City_Geometry/SM_Equipment_Bevel_Box';mesh=unreal.load_asset(path)
 if not mesh:
  dm=unreal.DynamicMesh();opts=unreal.GeometryScriptPrimitiveOptions();unreal.GeometryScript_Primitives.append_box(dm,opts,unreal.Transform(),100,100,100,origin=unreal.GeometryScriptPrimitiveOriginMode.CENTER);b=unreal.GeometryScriptMeshBevelOptions();b.set_editor_property('bevel_distance',1.4);b.set_editor_property('subdivisions',2);unreal.GeometryScript_MeshModeling.apply_mesh_polygroup_bevel(dm,b);o=unreal.GeometryScriptCreateNewStaticMeshAssetOptions();o.set_editor_property('enable_collision',True);o.set_editor_property('collision_mode',unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE);result=unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(dm,path,o);mesh=result[0];assert mesh;unreal.EditorAssetLibrary.save_loaded_asset(mesh)
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);r['replaced']=[];r['removed_wear']=[]
 for a in s.get_all_level_actors():
  n=a.get_actor_label()
  if n.startswith('P9_Wear_'):r['removed_wear'].append(n);s.destroy_actor(a);continue
  if isinstance(a,unreal.StaticMeshActor) and n.startswith('R') and a.static_mesh_component.static_mesh and a.static_mesh_component.static_mesh.get_name()=='SM_Playable_Modeling_Box' and any(k in n for k in ['Body','Base','Pedestal','Cabinet','Housing','Bench','Locker','Monitor','Motor','Worktop','Plinth','Panel','Drawer','Top']):
   sc=a.get_actor_scale3d()
   if min(sc.x,sc.y,sc.z)>.07:a.static_mesh_component.set_static_mesh(mesh);r['replaced'].append(n)
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-bevel-rework.json','w').write(json.dumps(r,indent=2))
