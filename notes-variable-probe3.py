import unreal,json,pathlib
from editor_toolset.toolsets.object import ObjectTools as OT
b=unreal.load_asset('/Game/UI/WBP_NoteReader');tree=unreal.find_object(None,'/Game/UI/WBP_NoteReader.WBP_NoteReader:WidgetTree');r={}
for o in unreal.ObjectIterator(unreal.Widget):
 if o.get_outer()==tree and o.get_name() in ['CanvasPanel_52','NoteTitleText']:
  try:r[o.get_name()]=OT.set_properties(o,json.dumps({'bIsVariable':True}))
  except Exception as e:r[o.get_name()]=str(e)
unreal.get_editor_subsystem(unreal.AssetEditorSubsystem).open_editor_for_assets([b]);pathlib.Path('C:/Users/vk285/Documents/New folder/notes-variable-probe3.json').write_text(json.dumps(r,indent=2))
