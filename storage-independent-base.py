import unreal,json
R='C:/Users/vk285/Documents/New folder/';p='/Game/Blueprints/Interactables/BP_StorageContainer';assert not any(a.get_class().get_path_name().startswith(p) for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors())
# Replace only the unused prototype created during this task with an independent copy.
assert unreal.EditorAssetLibrary.delete_asset(p)
bp=unreal.EditorAssetLibrary.duplicate_asset('/Game/Blueprints/Doors/BP_Door',p);assert bp;unreal.EditorAssetLibrary.save_loaded_asset(bp);json.dump({'independent_storage_blueprint':bp.get_path_name()},open(R+'storage-independent-base.json','w'))
