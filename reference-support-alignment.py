import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors();mesh=unreal.load_asset('/Game/Maps/Underground_City_Geometry/SM_Equipment_Bevel_Box');mat=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Lab_Equipment_Charcoal');r={'support_alignment':[]}
for a in aa:
 n=a.get_actor_label()
 if n.startswith('R08_Ref_Island_Leg_'):
  p=a.get_actor_location();p.z=405;a.set_actor_location(p,False,False);sc=a.get_actor_scale3d();sc.z=.9;a.set_actor_scale3d(sc);r['support_alignment'].append(n)
 if '_Ref_Tray_Hanger_' in n:
  sc=a.get_actor_scale3d();sc.z=.58;a.set_actor_scale3d(sc)
 if n.startswith('R01_Ref_Service_') and n.endswith('_Body'):
  p=a.get_actor_location();p.z=730;sc=a.get_actor_scale3d();b=s.spawn_actor_from_class(unreal.StaticMeshActor,p);b.set_actor_label(n.replace('_Body','_Floor_Plinth'));b.set_folder_path(a.get_folder_path());b.static_mesh_component.set_static_mesh(mesh);b.static_mesh_component.set_material(0,mat);b.set_actor_scale3d(unreal.Vector(1.1,sc.y-.2,.2));b.set_actor_enable_collision(False);r['support_alignment'].append(n)
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);open('C:/Users/vk285/Documents/New folder/reference-support-alignment.json','w').write(json.dumps(r,indent=2))
