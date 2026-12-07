import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');r={}
for path in ['/Game/UI/WBP_NoteReader.WBP_NoteReader','/Game/UI/WBP_NoteJournalEntry.WBP_NoteJournalEntry']:
 b=unreal.load_asset(path);tree=unreal.find_object(None,path+':WidgetTree');root=next(o for o in unreal.ObjectIterator(unreal.CanvasPanel) if o.get_outer()==tree and o.get_name()=='CanvasPanel_52');root.set_visibility(unreal.SlateVisibility.SELF_HIT_TEST_INVISIBLE);c=unreal.get_default_object(b.generated_class());c.set_visibility(unreal.SlateVisibility.SELF_HIT_TEST_INVISIBLE);BT.compile_blueprint(b,True);r[path]=str(b.get_editor_property('status'))
g=unreal.load_object(None,'/Game/UI/WBP_NoteReader.WBP_NoteReader:ApplyNoteImage');r['size_types']={k:str(BT.find_node_types(g,k,[])) for k in ['GetSizeX','GetSizeY','GetSlot']};(R/'notes-hit-test-fix.json').write_text(json.dumps(r,indent=2))
