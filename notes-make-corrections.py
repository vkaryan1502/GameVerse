import json,pathlib
R=pathlib.Path('.');d=json.loads((R/'notes-graphs.json').read_text());P='/Game/Blueprints/Characters/BP_Player.BP_Player';W='/Game/UI/WBP_NoteReader.WBP_NoteReader';N='/Game/Blueprints/Items/BP_InteractableNote.BP_InteractableNote'
d[W+':DisplayNote']=d[W+':DisplayNote'].replace('Scroll|ScrollToStart','Widget|ScrolltoStart');d[W+':RefreshJournal']=d[W+':RefreshJournal'].replace('ChildLayout|SetHeightOverride','Layout|SizeBox|SetHeightOverride')
s=d[P+':OpenNote'];a=s.index(' (if FromJournal');b=s.index(' (CallFunction|RegisterDiscoveredNote',a);s=s[:a]+''' (if (and FromJournal (not (Class|BPInteractableNote|GetIsDiscovered :self Note))) (return))
 (if (and (not FromJournal) (> (Transformation|GetDistanceTo :OtherActor Note) (Class|BPInteractableNote|GetNoteInteractionRange :self Note))) (return))
'''+s[b:];d[P+':OpenNote']=s
s=d[N+':UserConstructionScript'].replace('/Game/StarterContent/Materials/M_Basic_Wall.M_Basic_Wall','/Game/Maps/Underground_City_Geometry/M_Lab_Document_Paper.M_Lab_Document_Paper');d[N+':UserConstructionScript']=s
(R/'notes-graphs.json').write_text(json.dumps(d,indent=2));out='import json\ndef run():\n out={}\n'
for p in [W+':DisplayNote',W+':RefreshJournal',P+':OpenNote',N+':UserConstructionScript']:
 out+=' out['+repr(p)+']=execute_tool("editor_toolset.toolsets.blueprint.BlueprintTools.write_graph_dsl",'+repr(json.dumps({'graph':{'refPath':p},'code':d[p]}))+')\n'
out+=' return out\n';(R/'notes-correct-functions.py').write_text(out)
