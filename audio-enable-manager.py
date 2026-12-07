import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder')
settings=unreal.load_object(None,'/Script/EngineSettings.Default__GameMapsSettings')
result=unreal.ToolsetLibrary.set_object_properties(settings,json.dumps({'GameInstanceClass':'/Game/Blueprints/BP_ShadowEscapeGameInstance.BP_ShadowEscapeGameInstance_C'}))
for p in ['/Game/Blueprints/BP_ShadowEscapeGameInstance','/Game/Blueprints/Characters/BP_Player']:
 unreal.EditorAssetLibrary.save_asset(p,False)
(R/'audio-enable-manager-result.json').write_text(json.dumps({'configured_in_editor':result}))
