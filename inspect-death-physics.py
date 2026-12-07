import unreal,json
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();p=unreal.GameplayStatics.get_player_character(w,0);m=p.get_component_by_class(unreal.SkeletalMeshComponent)
r={'physics_asset':str(m.get_editor_property('skeletal_mesh_asset').get_editor_property('physics_asset')),'simulate_physics':m.is_simulating_physics(),'collision_profile':str(m.get_collision_profile_name())}
r['functions']={n:str(getattr(m,n).__doc__) for n in ['set_simulate_physics','set_all_bodies_simulate_physics','set_all_bodies_physics_blend_weight','put_all_rigid_bodies_to_sleep'] if hasattr(m,n)}
open('C:/Users/vk285/Documents/New folder/death-physics-inspection.json','w').write(json.dumps(r,indent=2))

