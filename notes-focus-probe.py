import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets.object import ObjectTools as OT
b=unreal.load_asset('/Game/UI/WBP_NoteReader');c=unreal.get_default_object(b.generated_class());r={}
for key in ['bIsFocusable','IsFocusable','bSupportsKeyboardFocus']:
 try:r[key]=str(c.get_editor_property(key))
 except Exception as e:r[key]=str(e)
g=unreal.load_object(None,'/Game/UI/WBP_NoteReader.WBP_NoteReader:OnPreviewKeyDown');r['keygraph']=BT.read_graph_dsl(g);r['setters']=BT.find_node_types(g,'Focusable',[]);pathlib.Path('C:/Users/vk285/Documents/New folder/notes-focus-probe.json').write_text(json.dumps(r,indent=2,default=str))
