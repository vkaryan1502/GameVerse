import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
b=unreal.load_asset('/Game/UI/WBP_NoteReader');BT.compile_blueprint(b);g=unreal.load_object(None,'/Game/UI/WBP_NoteReader.WBP_NoteReader:UpdatePrompt');r={'nodes':BT.find_node_types(g,'CanvasPanel',[])};c=unreal.get_default_object(b.generated_class())
try:r['property']=str(c.get_editor_property('CanvasPanel_52'))
except Exception as e:r['property']=str(e)
pathlib.Path('C:/Users/vk285/Documents/New folder/notes-root-ready.json').write_text(json.dumps(r,default=str))
