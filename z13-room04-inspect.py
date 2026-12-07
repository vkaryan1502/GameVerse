import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder')
w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall');s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
out={'map':w.get_path_name(),'existing_room04':[],'blueprints':{},'assets':[]}
for a in s.get_all_level_actors():
 if a.get_actor_label().startswith(('R04','R03_Z13_End_Wall')):
  out['existing_room04'].append({'label':a.get_actor_label(),'location':list(a.get_actor_location().to_tuple())})
reg=unreal.AssetRegistryHelpers.get_asset_registry()
for a in reg.get_assets_by_path('/Game',recursive=True):
 n=str(a.asset_name).lower()
 if any(t in n for t in ['metal_tool','wrench','screwdriver','keycard_blue','bp_interactivestorage','storage_room','small_storage']):out['assets'].append({'path':str(a.package_name),'class':str(a.asset_class_path.asset_name)})
for name,path in [('keycard','/Game/Blueprints/Items/BP_Keycard_Blue'),('storage','/Game/Blueprints/Interactables/BP_InteractiveStorage')]:
 cls=unreal.EditorAssetLibrary.load_blueprint_class(path)
 if not cls:continue
 obj=unreal.get_default_object(cls);d={}
 for p in ['StorageMotion','StorageAngle','StorageTravel','StorageName','DisplayName','ItemID','KeycardType','ItemName']:
  try:d[p]=str(obj.get_editor_property(p))
  except:pass
 out['blueprints'][name]={'class':cls.get_path_name(),'defaults':d,'components':[]}
 for c in obj.get_components_by_class(unreal.SceneComponent):
  out['blueprints'][name]['components'].append({'name':c.get_name(),'class':c.get_class().get_name()})
(R/'z13-room04-inspection.json').write_text(json.dumps(out,indent=2))
