import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={}
for p in ['/Game/UI/WBP_Interaction','/Game/UI/WBP_Inventory']:
 b=unreal.load_asset(p);r[p]={'vars':BT.list_variables(b),'graphs':[g.get_path_name() for g in BT.list_graphs(b)]}
for fn in ['add_function_override','set_create_delegate_function','add_event_override']:
 r[fn]=getattr(unreal.BlueprintEditorLibrary,fn).__doc__
r['widgettree_objects']=[str(unreal.find_object(None,p)) for p in ['/Game/UI/WBP_Interaction.WBP_Interaction:WidgetTree','/Game/UI/WBP_Inventory.WBP_Inventory:WidgetTree']]
r['save_assets']=[str(a.package_name) for a in unreal.AssetRegistryHelpers.get_asset_registry().get_assets_by_class(unreal.TopLevelAssetPath('/Script/Engine','Blueprint')) if 'save' in str(a.asset_name).lower() or 'instance' in str(a.asset_name).lower()]
pathlib.Path('C:/Users/vk285/Documents/New folder/notes-api-inspection.json').write_text(json.dumps(r,indent=2,default=str))
