import unreal,json
registry=unreal.AssetRegistryHelpers.get_asset_registry();roots=[str(p) for p in registry.get_sub_paths('/',False)]
r={'content_roots':roots,'specialist_roots':[p for p in roots if any(x in p.lower() for x in ['fab','lab','hospital','industrial','bunker','water','geometry','modeling'])]}
open('C:/Users/vk285/Documents/New folder/phase1-plugin-content-roots.json','w').write(json.dumps(r,indent=2))
unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(x=850,y=300,z=340),unreal.Rotator(pitch=-2,yaw=35,roll=0))
