import unreal,json
r={'maps':[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()],'content':[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()]};json.dump(r,open('C:/Users/vk285/Documents/New folder/storage-dirty-packages.json','w'),indent=2)
