import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');d=json.loads((R/'notes-graphs.json').read_text());r={}
for name in ['DisplayNote','RefreshJournal']:
 p='/Game/UI/WBP_NoteReader.WBP_NoteReader:'+name;g=unreal.load_object(None,p);BT.write_graph_dsl(g,d[p]);r[name]={'before':BT.read_graph_dsl(g),'nodes':len(BT.find_nodes(g))}
BT.compile_blueprint(unreal.load_asset('/Game/UI/WBP_NoteReader'))
for name in ['DisplayNote','RefreshJournal']:r[name]['after']=BT.read_graph_dsl(unreal.load_object(None,'/Game/UI/WBP_NoteReader.WBP_NoteReader:'+name))
(R/'notes-display-repair-result.json').write_text(json.dumps(r,indent=2))
