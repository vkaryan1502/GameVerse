import unreal,json
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
r={'world':w.get_path_name(),'actor_count':len(unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()),'dirty_map_packages':[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]}
open('C:/Users/vk285/Documents/New folder/underground-facility-phase1-final-state.json','w').write(json.dumps(r,indent=2))
