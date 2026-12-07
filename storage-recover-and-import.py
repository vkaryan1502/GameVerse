import unreal,json
p='/Game/Blueprints/Interactables/BP_InteractiveStorage';bp=unreal.load_asset(p)
if not bp:bp=unreal.EditorAssetLibrary.duplicate_asset('/Game/Blueprints/Doors/BP_Door',p)
assert bp;unreal.EditorAssetLibrary.save_loaded_asset(bp);json.dump({'path':bp.get_path_name(),'independent':True},open('C:/Users/vk285/Documents/New folder/storage-independent-base.json','w'))
exec(compile(open('C:/Users/vk285/Documents/New folder/import-free-models-resume.py').read(),'import-free-models-resume.py','exec'))
