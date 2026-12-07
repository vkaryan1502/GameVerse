import unreal,json
R='C:/Users/vk285/Documents/New folder/'
assert json.load(open(R+'prop-repair-persistence.json'))['passed']
assert json.load(open(R+'prop-repair-preservation.json'))['passed']
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()
o=unreal.get_default_object(unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings'));o.set_editor_property('bThrottleCPUWhenNotForeground',json.load(open(R+'storage-cpu.json'))['old']);unreal.EditorLevelLibrary.editor_set_game_view(False)
cls=getattr(unreal,'EditorPythonScripting',None) or getattr(unreal,'EditorPythonScriptingLibrary',None);cls.set_keep_python_script_alive(False)
json.dump({'saved_clean':True,'persistence_passed':True,'preferences_restored':True},open(R+'prop-repair-final.json','w'),indent=2)
