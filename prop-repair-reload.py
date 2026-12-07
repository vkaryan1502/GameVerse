import unreal,json
R='C:/Users/vk285/Documents/New folder/'
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()
w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl')
json.dump({'reloaded':bool(w)},open(R+'prop-repair-reload.json','w'))
