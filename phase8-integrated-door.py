import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors();d=next(a for a in aa if a.get_actor_label()=='R17_NW_Isolation_Door');dc=next(c for c in d.get_components_by_class(unreal.StaticMeshComponent) if c.get_name()=='DoorMesh');sources=[]
 a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector());a.static_mesh_component.set_static_mesh(dc.static_mesh);a.set_actor_scale3d(unreal.Vector(1.5,2,1.4))
 for i in range(dc.get_num_materials()):a.static_mesh_component.set_material(i,dc.get_material(i))
 sources.append(a)
 parts=[((0,-90,92.5),(32,180,185)),((0,-90,262.5),(32,180,35)),((0,-150,215),(32,60,60)),((0,-30,215),(32,60,60))]
 for loc,size in parts:
  a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*loc));a.static_mesh_component.set_static_mesh(unreal.load_asset('/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box'));a.set_actor_scale3d(unreal.Vector(*(v/100 for v in size)));a.static_mesh_component.set_material(0,unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Lab_Brushed_Alloy'));sources.append(a)
 opts=unreal.MergeStaticMeshActorsOptions();opts.base_package_name='/Game/Maps/Underground_City_Geometry/SM_Isolation_Observation_Door';opts.destroy_source_actors=True;opts.spawn_merged_actor=True
 settings=opts.mesh_merging_settings;settings.merge_physics_data=True;opts.mesh_merging_settings=settings
 merged=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem).merge_static_mesh_actors(sources,opts);assert merged
 asset=merged.static_mesh_component.static_mesh;offset=merged.get_actor_location();r['asset']=asset.get_path_name();r['offset']=offset.to_tuple();unreal.EditorAssetLibrary.save_loaded_asset(asset)
 for d in aa:
  if d.get_actor_label().startswith('R17_') and d.get_name().startswith('BP_Door_C_'):
   c=next(c for c in d.get_components_by_class(unreal.StaticMeshComponent) if c.get_name()=='DoorMesh');c.modify();c.set_static_mesh(asset);c.set_relative_scale3d(unreal.Vector(1,1,1));c.set_relative_location(offset,False,False)
   c.set_editor_property('override_materials',[])
 for a in aa:
  if a.get_actor_label().startswith('R17_') and '_Armour_' in a.get_actor_label():s.destroy_actor(a)
 s.destroy_actor(merged);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'phase8-integrated-door.json','w').write(json.dumps(r,indent=2))
