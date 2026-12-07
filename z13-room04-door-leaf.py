import unreal,pathlib,json
R=pathlib.Path('C:/Users/vk285/Documents/New folder');G='/Game/Maps/Underground_City_Geometry/';path=G+'SM_R04_Reinforced_Storage_Leaf'
mesh=unreal.load_asset(path)
if not mesh:
 dm=unreal.DynamicMesh()
 for pos,size in [((0,0,0),(140,16,250)),((0,-10,-75),(126,5,12)),((0,-10,75),(126,5,12)),((-50,-12,-5),(12,10,30)),((-50,-21,-5),(5,5,25)),((65,-10,-85),(8,10,28)),((65,-10,85),(8,10,28))]:
  t=unreal.Transform(location=unreal.Vector(*pos));unreal.GeometryScript_Primitives.append_box(dm,unreal.GeometryScriptPrimitiveOptions(),t,*size,origin=unreal.GeometryScriptPrimitiveOriginMode.CENTER)
 opts=unreal.GeometryScriptCreateNewStaticMeshAssetOptions();opts.enable_collision=True;opts.collision_mode=unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE
 mesh,status=unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(dm,path,opts);assert mesh,str(status)
 mesh.set_material(0,unreal.load_asset(G+'M_Lab_Equipment_Charcoal'));unreal.EditorAssetLibrary.save_loaded_asset(mesh,False)
w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall');s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in list(s.get_all_level_actors()):
 if a.get_actor_label() in ['R04_Z13_Lock_Block','R04_Z13_Handle','R04_Z13_Door_Reinforcement','R04_Z13_Door_Hinge']:s.destroy_actor(a)
out={'mesh':path,'saved':unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)};(R/'z13-room04-unified-door.json').write_text(json.dumps(out,indent=2))
