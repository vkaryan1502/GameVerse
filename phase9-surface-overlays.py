import unreal,json
R='C:/Users/vk285/Documents/New folder/';s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors();m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Facility_Localized_Grime_Decal');m.set_editor_property('material_domain',unreal.MaterialDomain.MD_SURFACE);m.set_editor_property('two_sided',True);errors=list(unreal.MaterialEditingLibrary.recompile_material(m));assert not errors;unreal.EditorAssetLibrary.save_loaded_asset(m);plane=unreal.load_asset('/Engine/BasicShapes/Plane');r={'surface_overlays':[],'compile_errors':errors}
for d in aa:
 if not isinstance(d,unreal.DecalActor) or not d.get_actor_label().startswith('P9_Wear_'):continue
 n=d.get_actor_label();p=d.get_actor_location();sz=d.decal.decal_size
 if n.endswith('_Floor'):p.z-=4.65;rot=unreal.Rotator();scale=unreal.Vector(sz.y*2/100,sz.z*2/100,1)
 else:
  # Place just inside the known wall's inner surface (20 cm thickness), not in its centre.
  p.x+=16;rot=unreal.Rotator(pitch=-90);scale=unreal.Vector(sz.z*2/100,sz.y*2/100,1)
 a=s.spawn_actor_from_class(unreal.StaticMeshActor,p,rot);a.set_actor_label(n);a.set_folder_path(d.get_folder_path());c=a.static_mesh_component;c.set_static_mesh(plane);c.set_material(0,m);a.set_actor_scale3d(scale);a.set_actor_enable_collision(False);c.set_cast_shadow(False);c.set_cull_distance(1800);s.destroy_actor(d);r['surface_overlays'].append(n)
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);open(R+'phase9-surface-overlays.json','w').write(json.dumps(r,indent=2))
