import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
W='/Game/UI/WBP_NoteReader.WBP_NoteReader';E='/Game/UI/WBP_NoteJournalEntry.WBP_NoteJournalEntry';r={}
def info(n):return BT._get_node_info(n)
def pin(n,d,name=None):
 ps=info(n).input_pins if d=='in' else info(n).output_pins;return next(p for p in ps if p.name==name) if name else next(p for p in ps if p.type_id=='Exec')
def wire(a,b):BT.connect_pins(a.pin_id,b.pin_id)
def binding(g,source,variable,handler,y):
 button=BT.create_node(g,'Variables|Default|Get'+variable,unreal.IntPoint(0,y+200));bind=BT.create_node(g,'Button|Event|BindEventtoOnClicked',unreal.IntPoint(400,y));delegate=BT.create_node(g,'EventDispatchers|CreateEvent',unreal.IntPoint(0,y+350));selfref=BT.create_node(g,'Variables|Getareferencetoself',unreal.IntPoint(-200,y+350));wire(source,pin(bind,'in'));wire(pin(button,'out',variable),pin(bind,'in','self'));wire(next(p for p in info(selfref).output_pins if p.type_id!='Exec'),pin(delegate,'in','self'));wire(next(p for p in info(delegate).output_pins if p.type_id!='Exec'),pin(bind,'in','Delegate'));unreal.BlueprintEditorLibrary.set_create_delegate_function(delegate,handler);return pin(bind,'out')
g=unreal.load_object(None,W+':BindReaderUI');entry=next(n for n in BT.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry')
for n in list(BT.find_nodes(g)):
 if n!=entry:BT.delete_node(n)
getter=BT.create_node(g,'Variables|Default|GetButtonsBound',unreal.IntPoint(-600,-250));branch=BT.create_node(g,'Utilities|FlowControl|Branch',unreal.IntPoint(-400,0));ret=BT.create_node(g,'|AddReturnNode...',unreal.IntPoint(-100,-300));wire(pin(entry,'out'),pin(branch,'in'));wire(pin(getter,'out','ButtonsBound'),pin(branch,'in','Condition'));wire(pin(branch,'out','then'),pin(ret,'in'));tail=binding(g,pin(branch,'out','else'),'CloseButton','CloseReader',0);tail=binding(g,tail,'JournalButton','ToggleJournal',700);setter=BT.create_node(g,'Variables|Default|SetButtonsBound',unreal.IntPoint(700,1200));BT.set_pin_value(pin(setter,'in','ButtonsBound').pin_id,'true');wire(tail,pin(setter,'in'))
g=unreal.load_object(None,E+':InitializeEntry');last=next(n for n in BT.find_nodes(g) if info(n).type_id.endswith('|SetText(Text)'));binding(g,pin(last,'out'),'EntryButton','SelectNote',500)
for p in [W,E]:BT.compile_blueprint(unreal.load_asset(p),True);r[p]=str(unreal.load_asset(p).get_editor_property('status'))
pathlib.Path('C:/Users/vk285/Documents/New folder/notes-buttons-fixed.json').write_text(json.dumps(r,indent=2))


