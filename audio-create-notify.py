import unreal,json
R='C:/Users/vk285/Documents/New folder/'
path='/Game/Animations/Notifies/BP_AN_FootstepContact'
if not unreal.EditorAssetLibrary.does_asset_exist(path):
 f=unreal.BlueprintFactory();f.set_editor_property('parent_class',unreal.AnimNotify)
 b=unreal.AssetToolsHelpers.get_asset_tools().create_asset('BP_AN_FootstepContact','/Game/Animations/Notifies',unreal.Blueprint,f);unreal.EditorAssetLibrary.save_loaded_asset(b)
reg=unreal.AssetRegistryHelpers.get_asset_registry();opt=unreal.AssetRegistryDependencyOptions(True,True,False,False,False)
seen=set();todo=['/Game/Animations/ABP_Player','/Game/Animations/ABP_Guard'];anims=[]
while todo:
 p=todo.pop()
 if p in seen:continue
 seen.add(p)
 for a in reg.get_assets_by_package_name(p):
  if str(a.asset_class_path.asset_name)=='AnimSequence':anims.append(str(a.package_name))
 for d in reg.get_dependencies(p,opt):
  d=str(d)
  if d.startswith('/Game/') and d not in seen:todo.append(d)
open(R+'audio-active-animation-deps.json','w').write(json.dumps(sorted(anims),indent=2))
