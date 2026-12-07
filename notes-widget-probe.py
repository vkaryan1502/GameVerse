import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets.object import ObjectTools as OT
p='/Game/UI/WBP_NoteReader';bp=unreal.load_asset(p)
if not bp:bp=unreal.EditorAssetLibrary.duplicate_asset('/Game/UI/WBP_Interaction',p)
tree=unreal.find_object(None,p+'.WBP_NoteReader:WidgetTree');r={'tree':OT.get_properties(tree,['RootWidget']),'objects':[o.get_path_name() for o in unreal.get_objects_with_outer(tree)] if hasattr(unreal,'get_objects_with_outer') else []}
# Find the existing designer canvas, avoiding access to protected WidgetTree properties.
canvas=next((o for o in unreal.ObjectIterator(unreal.CanvasPanel) if o.get_outer()==tree),None) if hasattr(unreal,'ObjectIterator') else None
r['canvas']=str(canvas);r['tree_methods']=[n for n in dir(tree) if 'widget' in n.lower() or 'root' in n.lower()];r['new_widget_methods']=[n for n in dir(unreal.TextBlock) if 'variable' in n.lower()]
pathlib.Path('C:/Users/vk285/Documents/New folder/notes-widget-probe.json').write_text(json.dumps(r,indent=2))
