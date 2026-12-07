import unreal,json
path='/Game/Blueprints/Components/BPC_GameplayAudio'
if not unreal.EditorAssetLibrary.does_asset_exist(path):
 f=unreal.BlueprintFactory();f.set_editor_property('parent_class',unreal.ActorComponent)
 bp=unreal.AssetToolsHelpers.get_asset_tools().create_asset('BPC_GameplayAudio','/Game/Blueprints/Components',unreal.Blueprint,f)
 unreal.EditorAssetLibrary.save_loaded_asset(bp)
open('C:/Users/vk285/Documents/New folder/audio-component-created.json','w').write(json.dumps({'created':unreal.EditorAssetLibrary.does_asset_exist(path)}))
