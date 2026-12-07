import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={}
for path in ['/Game/UI/WBP_NoteReader.WBP_NoteReader:BindReaderUI','/Game/UI/WBP_NoteJournalEntry.WBP_NoteJournalEntry:InitializeEntry','/Game/Blueprints/Characters/BP_Player.BP_Player:PresentNoteReader']:
 g=unreal.load_object(None,path);r[path]={'code':BT.read_graph_dsl(g),'self_types':[BT._get_node_info(n).type_id for n in BT.find_nodes(g) if n.get_class().get_name()=='K2Node_Self'],'delegates':[]}
 for n in BT.find_nodes(g):
  if n.get_class().get_name()=='K2Node_CreateDelegate':r[path]['delegates'].append(str(unreal.BlueprintEditorLibrary.get_create_delegate_function(n)))
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);r['bound']=p.get_editor_property('NoteReader').get_editor_property('ButtonsBound');pathlib.Path('C:/Users/vk285/Documents/New folder/notes-button-binding-probe.json').write_text(json.dumps(r,indent=2))
