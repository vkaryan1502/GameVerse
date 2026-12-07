import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);r=p.get_editor_property('NoteReader');out={'player_active':str(p.get_editor_property('ActiveNote')),'reader_current':str(r.get_editor_property('CurrentNote')),'reader_player':str(r.get_editor_property('PlayerReference')),'graphs':{},'orphans':[]}
paths=json.loads(pathlib.Path('C:/Users/vk285/Documents/New folder/notes-graphs.json').read_text()).keys()
for path in paths:
 g=unreal.load_object(None,path)
 for n in BT.find_nodes(g):
  i=BT._get_node_info(n);ep=[q for q in i.input_pins if q.type_id=='Exec'];vals=[q for q in i.output_pins if q.type_id!='Exec' and q.connected_pins]
  if ep and not ep[0].connected_pins and vals:out['orphans'].append({'graph':path,'node':n.get_path_name(),'type':i.type_id})
 if path.endswith(':OpenNote') or path.endswith(':DisplayNote') or path.endswith(':RefreshJournal'):out['graphs'][path]=BT.read_graph_dsl(g)
pathlib.Path('C:/Users/vk285/Documents/New folder/notes-runtime-probe.json').write_text(json.dumps(out,indent=2))
