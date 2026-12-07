import unreal,json
registry=unreal.AssetRegistryHelpers.get_asset_registry();assets=registry.get_assets_by_path('/Water',True)
r={'count':len(assets),'materials':[{'path':str(a.package_name),'class':str(a.asset_class_path)} for a in assets if 'Material' in str(a.asset_class_path)],'meshes':[str(a.package_name) for a in assets if 'StaticMesh' in str(a.asset_class_path)]}
open('C:/Users/vk285/Documents/New folder/phase1-water-plugin-inventory.json','w').write(json.dumps(r,indent=2))
orig=json.load(open('C:/Users/vk285/Documents/New folder/underground-facility-phase1-inspection.json'))['editor_camera']
unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(*orig[0]),unreal.Rotator(pitch=orig[1][0],yaw=orig[1][1],roll=orig[1][2]))
