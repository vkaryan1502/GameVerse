import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
b=unreal.load_asset('/Game/UI/WBP_NoteReader');g=unreal.load_object(None,'/Game/UI/WBP_NoteReader.WBP_NoteReader:CloseReader');r={}
for q in ['Equal','GetKey','SetInputModeUIOnly','SetKeyboardFocus','SetBrushfromTexture','SetShowMouseCursor','NoteTitle','PlayerCanRead']:
 ts=BT.find_node_types(g,q,[]);ts=json.loads(ts) if isinstance(ts,str) else ts;r[q]=[t for t in ts if q!='Equal' or 'Key' in t]
for t in ['Input|SetInputModeUIOnly','Input|SetInputModeGameOnly','Input|Key|Equal(Key)','Widget|SetKeyboardFocus']:
 try:r[t]=str(BT.get_node_type_pins(g,t))
 except Exception as e:r[t]=str(e)
pathlib.Path('C:/Users/vk285/Documents/New folder/notes-node-schema.json').write_text(json.dumps(r,indent=2,default=str))
