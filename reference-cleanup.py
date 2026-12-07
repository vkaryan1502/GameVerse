import unreal,json
R='C:/Users/vk285/Documents/New folder/';r={};settings=json.load(open(R+'reference-temporary-profile-settings.json'))
if 'old_background_throttle' in settings:
 cls=unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings');p=unreal.get_default_object(cls);p.set_editor_property('bThrottleCPUWhenNotForeground',settings['old_background_throttle']);r['background_throttle_restored']=p.get_editor_property('bThrottleCPUWhenNotForeground')==settings['old_background_throttle']
r['dirty_maps']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()];r['dirty_content']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()];r['can_clean_relaunch']=not r['dirty_maps'] and not r['dirty_content'];open(R+'reference-cleanup-state.json','w').write(json.dumps(r,indent=2))
