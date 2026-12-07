import unreal,json
R='C:/Users/vk285/Documents/New folder/'
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()
assert not unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()
w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl')
by={a.get_actor_label():a for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()};r=[]
for b in json.load(open(R+'wall-gap-applied.json'))['changed']:
 a=by[b['label']];o,e=a.get_actor_bounds(False);lo=(o-e).to_tuple();hi=(o+e).to_tuple();r.append({'label':b['label'],'persisted':all(abs(lo[i]-b['min'][i])<.01 and abs(hi[i]-b['max'][i])<.01 for i in range(3))})
o=unreal.get_default_object(unreal.load_class(None,'/Script/UnrealEd.EditorPerformanceSettings'));o.set_editor_property('bThrottleCPUWhenNotForeground',json.load(open(R+'wall-gap-cpu.json'))['old']);cls=getattr(unreal,'EditorPythonScripting',None) or getattr(unreal,'EditorPythonScriptingLibrary',None);cls.set_keep_python_script_alive(False)
json.dump({'checks':r,'passed':all(t['persisted'] for t in r),'saved_clean':True},open(R+'wall-gap-final.json','w'),indent=2)
