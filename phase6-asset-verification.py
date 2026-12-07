import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 assets=unreal.AssetRegistryHelpers.get_asset_registry().get_assets_by_path('/Game',True);r['conditional_fixture_assets']=[{'name':str(a.asset_name),'path':str(a.package_name)} for a in assets if any(k in str(a.asset_name).lower() for k in ['toilet','urinal','latrine','mattress','bunkbed','bunk_bed'])]
 r['new_materials']={name:unreal.EditorAssetLibrary.does_asset_exist('/Game/Maps/Underground_City_Geometry/'+name) for name in ['M_Staff_Bedding','M_Staff_Wet_Tile']}
except Exception:r['error']=traceback.format_exc()
open(R+'phase6-asset-verification.json','w').write(json.dumps(r,indent=2))
