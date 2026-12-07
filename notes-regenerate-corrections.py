import json,pathlib
R=pathlib.Path('.');d=json.loads((R/'notes-graphs.json').read_text());p='/Game/UI/WBP_NoteReader.WBP_NoteReader:RefreshJournal';d[p]=d[p].replace(':Outer self',':self self');(R/'notes-graphs.json').write_text(json.dumps(d,indent=2));out='import json\ndef run():\n out={}\n'
for p in ['/Game/UI/WBP_NoteReader.WBP_NoteReader:DisplayNote','/Game/UI/WBP_NoteReader.WBP_NoteReader:RefreshJournal','/Game/Blueprints/Characters/BP_Player.BP_Player:OpenNote','/Game/Blueprints/Items/BP_InteractableNote.BP_InteractableNote:UserConstructionScript']:
 out+=' out['+repr(p)+']=execute_tool("editor_toolset.toolsets.blueprint.BlueprintTools.write_graph_dsl",'+repr(json.dumps({'graph':{'refPath':p},'code':d[p]}))+')\n'
out+=' return out\n';(R/'notes-correct-functions.py').write_text(out)
