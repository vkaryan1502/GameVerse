import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
g=unreal.load_object(None,'/Game/UI/WBP_NoteReader.WBP_NoteReader:DisplayNote');r={q:BT.find_node_types(g,q,[]) for q in ['ScrollToStart','HeightOverride','AddChildtoVerticalBox','BindEventtoOnClicked']};r['node_counts']={p:len(BT.find_nodes(unreal.load_object(None,p))) for p in json.loads(pathlib.Path('C:/Users/vk285/Documents/New folder/notes-graphs.json').read_text())};pathlib.Path('C:/Users/vk285/Documents/New folder/notes-missing-types.json').write_text(json.dumps(r,indent=2,default=str))

