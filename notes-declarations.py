import unreal,json,pathlib,shutil
from editor_toolset.toolsets.blueprint import BlueprintTools as BT, ContainerType
R=pathlib.Path('C:/Users/vk285/Documents/New folder');back=R/'Notes_Backup_20261103';back.mkdir(exist_ok=True);src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content')
for p in ['Blueprints/Characters/BP_Player','Blueprints/Items/BP_ItemBase','Input/IMC_Default','Maps/LVL_Facility']:
 ext='.umap' if p.startswith('Maps/') else '.uasset';d=back/(p.replace('/','_')+ext)
 if not d.exists():shutil.copy2(src/(p+ext),d)
P='/Game/Blueprints/Characters/BP_Player.BP_Player';N='/Game/Blueprints/Items/BP_InteractableNote.BP_InteractableNote';W='/Game/UI/WBP_NoteReader.WBP_NoteReader';E='/Game/UI/WBP_NoteJournalEntry.WBP_NoteJournalEntry'
bp=unreal.load_asset(W);BT.compile_blueprint(bp)
# Clone only the existing empty/root widget scaffold; the reader gets its own UI.
if not unreal.load_asset(E):unreal.EditorAssetLibrary.duplicate_asset('/Game/UI/WBP_NoteReader','/Game/UI/WBP_NoteJournalEntry')
if not unreal.load_asset(N):
 n=BT.create('/Game/Blueprints/Items','BP_InteractableNote',unreal.Actor.static_class());BT.set_parent(n,unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C'));BT.compile_blueprint(n)
def var(path,name,t,cl=None,array=False):
 b=unreal.load_asset(path)
 if name not in BT.list_variables(b):
  kw={'container_type':ContainerType.ARRAY} if array else {}
  if cl:BT.add_object_variable(b,name,unreal.load_class(None,cl),**kw)
  else:BT.add_variable(b,name,t,**kw)
def func(path,name,params=[]):
 b=unreal.load_asset(path);old=next((g for g in BT.list_graphs(b) if g.get_name()==name),None)
 if old:return old
 g=BT.add_function_graph(b,name)
 for pn,pt,cl,inp in params:
  if cl:BT.add_object_function_param(g,pn,unreal.load_class(None,cl),inp)
  else:BT.add_function_param(g,pn,pt,inp)
 return g
for n,t in [('NoteID','name'),('NoteTitle','text'),('NoteContent','text'),('NoteCategory','name'),('bPlayerCanRead','bool'),('bIsDiscovered','bool'),('NoteInteractionRange','float')]:var(N,n,t);BT.set_variable_instance_editable(unreal.load_asset(N),n,True)
var(N,'NoteImage',None,'/Script/Engine.Texture2D');var(N,'NoteMesh',None,'/Script/Engine.StaticMesh');BT.set_variable_instance_editable(unreal.load_asset(N),'NoteImage',True);BT.set_variable_instance_editable(unreal.load_asset(N),'NoteMesh',True)
for n in ['IsReadingNote','ReaderPreviousCursor']:var(P,n,'bool')
var(P,'NoteReader',None,W+'_C');var(P,'ActiveNote',None,N+'_C');var(P,'DiscoveredNotes',None,N+'_C',True)
for path in [W,E]:
 b=unreal.load_asset(path)
 for g in list(BT.list_graphs(b)):
  if g.get_name()=='UpdatePrompt' or (path==E and g.get_name()=='OnPreviewKeyDown'):BT.remove_function_graph(b,g.get_name())
 var(path,'PlayerReference',None,P+'_C')
for name,cl in [('ReaderTitle','TextBlock'),('ReaderBody','TextBlock'),('ReaderCategory','TextBlock'),('PreviewTitle','TextBlock'),('PreviewBody','TextBlock'),('PreviewCategory','TextBlock'),('DocumentImage','Image'),('BodyScroll','ScrollBox'),('CloseButton','Button'),('JournalButton','Button'),('JournalScroll','ScrollBox'),('JournalList','VerticalBox'),('EmptyJournalText','TextBlock'),('PaperPanel','Border')]:var(W,name,None,'/Script/UMG.'+cl)
var(W,'CurrentNote',None,N+'_C');var(W,'JournalVisible','bool');var(W,'ButtonsBound','bool')
var(E,'NoteReference',None,N+'_C');var(E,'ReaderReference',None,W+'_C');var(E,'EntryButton',None,'/Script/UMG.Button');var(E,'EntryText',None,'/Script/UMG.TextBlock')
for path,names in [(P,['OpenNotesJournal','CloseNoteReader','RefreshNotePrompt']),(W,['BindReaderUI','CloseReader','RefreshJournal','ToggleJournal']),(E,['SelectNote'])]:
 for name in names:func(path,name)
func(P,'OpenNote',[('Note','object',N+'_C',True),('FromJournal','bool',None,True)]);func(P,'RegisterDiscoveredNote',[('Note','object',N+'_C',True)])
func(W,'DisplayNote',[('Note','object',N+'_C',True)]);func(W,'InitializeReader',[('Player','object',P+'_C',True)])
func(E,'InitializeEntry',[('Note','object',N+'_C',True),('Reader','object',W+'_C',True)])
for path in [N,P,W,E]:BT.compile_blueprint(unreal.load_asset(path))
(R/'notes-declarations-result.json').write_text(json.dumps({'assets':[N,W,E],'player':P,'status':'declared'},indent=2))


