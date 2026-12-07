import unreal,json
out={}
for name in ['WidgetBlueprintFactory','WidgetTree','WidgetBlueprint','WidgetBlueprintEditorLibrary']:
 cls=getattr(unreal,name,None);out[name]=[n for n in dir(cls) if any(s in n for s in ['root','widget','construct','create'])] if cls else None
f=unreal.WidgetBlueprintFactory();f.set_editor_property('parent_class',unreal.UserWidget)
path='/Game/UI/WBP_MainMenu'
if not unreal.EditorAssetLibrary.does_asset_exist(path):bp=unreal.AssetToolsHelpers.get_asset_tools().create_asset('WBP_MainMenu','/Game/UI',unreal.WidgetBlueprint,f)
else:bp=unreal.load_asset(path)
tree=unreal.find_object(bp,'WidgetTree');out['tree']=str(tree)
out['tree_methods']=[n for n in dir(tree) if any(s in n for s in ['root','widget','construct'])]
open('C:/Users/vk285/Documents/New folder/menu-api.json','w').write(json.dumps(out,indent=2))
