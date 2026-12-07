import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
W='/Game/UI/WBP_NoteReader.WBP_NoteReader';E='/Game/UI/WBP_NoteJournalEntry.WBP_NoteJournalEntry';r={};g=unreal.load_object(None,W+':OnPreviewKeyDown')
for n in BT.find_nodes(g):
 i=BT._get_node_info(n)
 if 'Equal(Key)' in i.type_id:
  p=next(p for p in i.input_pins if p.name=='B');BT.set_pin_value(p.pin_id,'Escape');r['escape_pin']=BT.get_pin_value(p.pin_id)
for path in [W,E]:
 tree=unreal.find_object(None,path+':WidgetTree')
 for t in unreal.ObjectIterator(unreal.TextBlock):
  if t.get_outer()!=tree:continue
  font=t.get_editor_property('font');font.set_editor_property('typeface_font_name','Bold' if t.get_name() in ['NR_Title','NR_PreviewTitle'] else 'Regular');t.set_font(font)
  if 'Label' in t.get_name():t.set_auto_wrap_text(False)
 BT.compile_blueprint(unreal.load_asset(path),True)
pathlib.Path('C:/Users/vk285/Documents/New folder/notes-focus-fix.json').write_text(json.dumps(r,indent=2))
