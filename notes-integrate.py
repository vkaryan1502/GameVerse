import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets.object import ObjectTools as OT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');P='/Game/Blueprints/Characters/BP_Player.BP_Player';N='/Game/Blueprints/Items/BP_InteractableNote.BP_InteractableNote';W='/Game/UI/WBP_NoteReader.WBP_NoteReader';E='/Game/UI/WBP_NoteJournalEntry.WBP_NoteJournalEntry';out={}
def info(n):return BT._get_node_info(n)
def pin(n,d,name=None):
 ps=info(n).input_pins if d=='in' else info(n).output_pins
 return next(p for p in ps if p.name==name) if name else next(p for p in ps if p.type_id=='Exec')
def wire(a,b):BT.connect_pins(a.pin_id,b.pin_id)
def nativecall(g,path):return unreal.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node(path)
# Child interface override delegates into the existing player interaction architecture.
BT.write_graph_dsl(unreal.load_object(None,N+':EventGraph'),'''(event EventInteract (Interactor) (bind player (Utilities|Casting|CastToBP_Player Interactor) (:then (Class|BPPlayer|OpenNote :self player :Note self :FromJournal false)) (:CastFailed)))''')
# Bind shared close and journal callbacks exactly once per reader instance.
code='''(fn BindReaderUI ()
 (if (Variables|Default|GetButtonsBound) (return))
 (Button|Event|BindEventtoOnClicked :self (Variables|Default|GetCloseButton) :Delegate (EventDispatchers|CreateEvent :Object self))
 (Button|Event|BindEventtoOnClicked :self (Variables|Default|GetJournalButton) :Delegate (EventDispatchers|CreateEvent :Object self))
 (Variables|Default|SetButtonsBound true))'''
g=unreal.load_object(None,W+':BindReaderUI');BT.write_graph_dsl(g,code)
for n in BT.find_nodes(g):
 if n.get_class().get_name()=='K2Node_CreateDelegate':
  outp=next(p for p in info(n).output_pins if p.connected_pins);bound=outp.connected_pins[0].node;target=pin(bound,'in','self').connected_pins[0].node;handler='CloseReader' if 'GetCloseButton' in info(target).type_id else 'ToggleJournal';unreal.BlueprintEditorLibrary.set_create_delegate_function(n,handler)
# Journal row callback.
g=unreal.load_object(None,E+':InitializeEntry');source=json.loads((R/'notes-graphs.json').read_text())[E+':InitializeEntry'];source=source[:-1]+'\n (Button|Event|BindEventtoOnClicked :self (Variables|Default|GetEntryButton) :Delegate (EventDispatchers|CreateEvent :Object self)))';BT.write_graph_dsl(g,source)
for n in BT.find_nodes(g):
 if n.get_class().get_name()=='K2Node_CreateDelegate':unreal.BlueprintEditorLibrary.set_create_delegate_function(n,'SelectNote')
# Escape is consumed at the reader root, including while a scroll child has focus.
g=unreal.load_object(None,W+':OnPreviewKeyDown');ns=BT.find_nodes(g);entry=next(n for n in ns if n.get_class().get_name()=='K2Node_FunctionEntry')
for n in list(ns):
 if n!=entry:BT.delete_node(n)
key=BT.create_node(g,'Input|KeyEvent|GetKey',unreal.IntPoint(0,0));equal=nativecall(g,'/Script/Engine.KismetInputLibrary:EqualEqual_KeyKey');branch=BT.create_node(g,'Utilities|FlowControl|Branch',unreal.IntPoint(300,0));close=nativecall(g,W+'_C:CloseReader');handled=BT.create_node(g,'Widget|EventReply|Handled',unreal.IntPoint(500,200));unhandled=BT.create_node(g,'Widget|EventReply|Unhandled',unreal.IntPoint(500,400));yes=BT.create_node(g,'|AddReturnNode...',unreal.IntPoint(750,100));no=BT.create_node(g,'|AddReturnNode...',unreal.IntPoint(750,400))
wire(pin(entry,'out','InKeyEvent'),pin(key,'in','Input'));wire(pin(key,'out','ReturnValue'),pin(equal,'in','A'));BT.set_pin_value(pin(equal,'in','B').pin_id,'(KeyName="Escape")');wire(pin(equal,'out','ReturnValue'),pin(branch,'in','Condition'));wire(pin(entry,'out'),pin(branch,'in'));wire(pin(branch,'out','then'),pin(close,'in'));wire(pin(close,'out'),pin(yes,'in'));wire(pin(branch,'out','else'),pin(no,'in'));wire(pin(handled,'out','ReturnValue'),pin(yes,'in','ReturnValue'));wire(pin(unhandled,'out','ReturnValue'),pin(no,'in','ReturnValue'))
# Extend the existing proximity prompt after its normal calculation, without replacing it.
g=unreal.load_object(None,P+':RefreshNearbyItemPrompt');entry=next(n for n in BT.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry');ep=pin(entry,'out');old=list(ep.connected_pins);seq=BT.create_node(g,'Utilities|FlowControl|Sequence',unreal.IntPoint(-500,-300));refresh=nativecall(g,P+'_C:RefreshNotePrompt')
for t in old:BT.break_pins(ep.pin_id,t)
wire(ep,pin(seq,'in'));outputs=[p for p in info(seq).output_pins if p.type_id=='Exec']
for t in old:BT.connect_pins(outputs[0].pin_id,t)
wire(outputs[1],pin(refresh,'in'))
# Prevent an E press or direct player action from reaching gameplay while reading.
for name in ['Interact','FireEquippedPistol','ReloadEquippedPistol','ToggleInventory','ToggleLevelMap']:
 g=unreal.load_object(None,P+':'+name);entry=next(n for n in BT.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry');ep=pin(entry,'out');old=list(ep.connected_pins);getter=BT.create_node(g,'Variables|Default|GetIsReadingNote',unreal.IntPoint(-600,-300));br=BT.create_node(g,'Utilities|FlowControl|Branch',unreal.IntPoint(-400,-300));ret=BT.create_node(g,'|AddReturnNode...',unreal.IntPoint(-200,-450));wire(pin(getter,'out','IsReadingNote'),pin(br,'in','Condition'));wire(pin(br,'out','then'),pin(ret,'in'))
 for t in old:BT.break_pins(ep.pin_id,t)
 wire(ep,pin(br,'in'))
 for t in old:BT.connect_pins(pin(br,'out','else').pin_id,t)
# Release reading input state before the existing game-over logic takes over.
g=unreal.load_object(None,P+':Die');entry=next(n for n in BT.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry');ep=pin(entry,'out');old=list(ep.connected_pins);close=nativecall(g,P+'_C:CloseNoteReader')
for t in old:BT.break_pins(ep.pin_id,t)
wire(ep,pin(close,'in'))
for t in old:BT.connect_pins(pin(close,'out').pin_id,t)
# Existing Enhanced Input context receives one J binding.
imc=unreal.load_asset('/Game/Input/IMC_Default');data=imc.get_editor_property('default_key_mappings');mappings=list(data.get_editor_property('mappings'));action=unreal.load_asset('/Game/Input/Actions/IA_NotesJournal')
if not action:
 factory=unreal.InputAction_Factory();action=unreal.AssetToolsHelpers.get_asset_tools().create_asset('IA_NotesJournal','/Game/Input/Actions',unreal.InputAction,factory)
action.set_editor_property('value_type',unreal.InputActionValueType.BOOLEAN)
if not any(m.action==action for m in mappings):
 assert not any(str(m.key.get_editor_property('key_name'))=='J' for m in mappings),'J already mapped';k=unreal.Key();k.set_editor_property('key_name','J');m=unreal.EnhancedActionKeyMapping();m.set_editor_property('action',action);m.set_editor_property('key',k);mappings.append(m);data.set_editor_property('mappings',mappings);imc.set_editor_property('default_key_mappings',data)
g=unreal.load_object(None,P+':EventGraph');event=BT.create_node(g,'Input|EnhancedActionEvents|IA_NotesJournal',unreal.IntPoint(0,5200));call=nativecall(g,P+'_C:OpenNotesJournal');wire(pin(event,'out','Started'),pin(call,'in'))
# Real-world paper dimensions; all per-note content and eligibility stay editable.
for path,values in [(N,{'bPlayerCanRead':True,'NoteInteractionRange':200.0,'NoteID':'Z13_SAMPLE','NoteTitle':'Research Directive','NoteContent':'Containment must remain sealed.','NoteCategory':'Research','NoteMesh':{'refPath':'/Engine/BasicShapes/Cube.Cube'}}),(W,{'bIsFocusable':True})]:
 cdo=unreal.get_default_object(unreal.load_asset(path).generated_class())
 for k,v in values.items():OT.set_properties(cdo,json.dumps({k:v}))
for p in [N,W,E,P]:
 b=unreal.load_asset(p);BT.compile_blueprint(b);out[p]=str(b.get_editor_property('status'))
(R/'notes-integration-result.json').write_text(json.dumps(out,indent=2))
