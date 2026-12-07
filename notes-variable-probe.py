import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
b=unreal.load_asset('/Game/UI/WBP_NoteReader');tree=unreal.find_object(None,'/Game/UI/WBP_NoteReader.WBP_NoteReader:WidgetTree');r={}
for o in unreal.ObjectIterator(unreal.Widget):
 if o.get_outer()==tree and o.get_name() in ['CanvasPanel_52','NoteTitleText']:
  try:o.set_editor_property('bIsVariable',True);r[o.get_name()]='set'
  except Exception as e:r[o.get_name()]=str(e)
BT.compile_blueprint(b);g=unreal.load_object(None,'/Game/UI/WBP_NoteReader.WBP_NoteReader:UpdatePrompt');r['lookups']={n:BT.find_node_types(g,n,[]) for n in ['CanvasPanel_52','NoteTitleText']};pathlib.Path('C:/Users/vk285/Documents/New folder/notes-variable-probe.json').write_text(json.dumps(r,indent=2,default=str))
