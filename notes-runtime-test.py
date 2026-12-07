import unreal,json,pathlib,time,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');s={'phase':'waiting','at':time.monotonic(),'tests':[]};N=unreal.load_class(None,'/Game/Blueprints/Items/BP_InteractableNote.BP_InteractableNote_C');W=unreal.load_class(None,'/Game/UI/WBP_NoteReader.WBP_NoteReader_C')
def chk(n,a,e=True):s['tests'].append({'name':n,'actual':a,'expected':e,'passed':a==e})
def save():(R/'notes-runtime-test.json').write_text(json.dumps({k:v for k,v in s.items() if k not in ['w','p','notes','reader']},indent=2,default=str))
def finish(err=None):
 if err:s['error']=err
 s['complete']=True;s['passed']=not err and all(t['passed'] for t in s['tests']);save();unreal.unregister_slate_post_tick_callback(h)
def widgets():return unreal.WidgetLibrary.get_all_widgets_of_class(s['w'],W,False)
def tick(dt):
 try:
  now=time.monotonic();phase=s['phase']
  if phase=='waiting':
   ws=unreal.EditorLevelLibrary.get_pie_worlds(False)
   if not ws:return
   w=ws[0];p=unreal.GameplayStatics.get_player_character(w,0)
   if not p or unreal.GameplayStatics.get_time_seconds(w)<.8:return
   notes=list(unreal.GameplayStatics.get_all_actors_of_class(w,N));notes.sort(key=lambda n:str(n.get_editor_property('NoteID')));n=next(n for n in notes if str(n.get_editor_property('NoteID'))=='Z13_DIRECTIVE_04');s.update(w=w,p=p,notes=notes);chk('Three example notes present',len(notes),3);chk('Notes initially undiscovered',all(not n.get_editor_property('bIsDiscovered') for n in notes));chk('Journal initially empty',len(p.get_editor_property('DiscoveredNotes')),0)
   # Freeze combat in PIE only while the menu is inspected; no persistent AI changes.
   for g in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C')):
    unreal.SystemLibrary.clear_timer(g,'PumpStealthAI');unreal.SystemLibrary.clear_timer(g,'UpdateDetection');g.get_controller().stop_movement();brain=g.get_controller().get_component_by_class(unreal.BrainComponent)
    if brain:brain.stop_logic('Notes UI validation fixture')
   p.set_actor_location(n.get_actor_location()+unreal.Vector(-80,0,95),False,True);p.call_method('RefreshNearbyItemPrompt',args=());s['prompt_target']=str(p.get_editor_property('NearbyPromptItem'));p.call_method('Interact',args=(p,));chk('Existing E interaction starts reading',p.get_editor_property('IsReadingNote'));reader=p.get_editor_property('NoteReader');s['reader']=reader
   if not reader:finish('Reader was not created');return
   chk('Correct title passed to reader',str(reader.get_editor_property('ReaderTitle').get_text()),str(n.get_editor_property('NoteTitle')));chk('Full long content passed to reader',str(reader.get_editor_property('ReaderBody').get_text()),str(n.get_editor_property('NoteContent')));chk('Note marked discovered',n.get_editor_property('bIsDiscovered'));chk('Note remains in level',unreal.SystemLibrary.is_valid(n));chk('Exactly one reader widget',len(widgets()),1);chk('Movement input blocked',p.get_controller().is_move_input_ignored());chk('Camera input blocked',p.get_controller().is_look_input_ignored());chk('Game continues while reading',unreal.GameplayStatics.is_game_paused(w),False)
   p.call_method('OpenNote',args=(n,False));chk('Repeated open keeps same reader',p.get_editor_property('NoteReader')==reader);chk('Repeated discovery does not duplicate journal',len(p.get_editor_property('DiscoveredNotes')),1);s.update(phase='scroll',at=now);save();return
  if phase=='scroll' and now-s['at']>.5:
   r=s['reader'];scroll=r.get_editor_property('BodyScroll');end=scroll.get_scroll_offset_of_end();s['scroll_extent']=end;chk('Long content has a scrollable extent',end>100);scroll.set_scroll_offset(min(400,end));r.call_method('RefreshJournal',args=());chk('Journal shows one discovered note',r.get_editor_property('JournalList').get_children_count(),1);r.call_method('CloseReader',args=());p=s['p'];chk('Close button logic exits reading',p.get_editor_property('IsReadingNote'),False);chk('Movement restored',p.get_controller().is_move_input_ignored(),False);chk('Camera restored',p.get_controller().is_look_input_ignored(),False);chk('Reader removed from viewport',r.is_in_viewport(),False);chk('Cursor restored',p.get_controller().get_editor_property('bShowMouseCursor'),False)
   # Reread a discovered note through journal, beyond world interaction range.
   p.set_actor_location(unreal.Vector(1200,2500,114.5),False,True);p.call_method('OpenNotesJournal',args=());chk('Journal opens reader',p.get_editor_property('IsReadingNote'));chk('Journal list visible',r.get_editor_property('JournalVisible'));entrysize=r.get_editor_property('JournalList').get_child_at(0);entry=entrysize.get_child_at(0);entry.call_method('SelectNote',args=());chk('Discovered note rereads from journal',str(r.get_editor_property('ReaderTitle').get_text()),'Containment Protocol');p.call_method('CloseNoteReader',args=());unread=next(n for n in s['notes'] if str(n.get_editor_property('NoteID'))=='Z13_LOWER_GATE_ROUTE');p.call_method('OpenNote',args=(unread,True));chk('Undiscovered journal entry cannot be opened',p.get_editor_property('IsReadingNote'),False)
   # Optional image and second document content.
   p.set_actor_location(unread.get_actor_location()+unreal.Vector(0,0,95),False,True);p.call_method('OpenNote',args=(unread,False));chk('Second note title correct',str(r.get_editor_property('ReaderTitle').get_text()),str(unread.get_editor_property('NoteTitle')));chk('Optional image assigned',r.get_editor_property('DocumentImage').get_editor_property('brush').get_editor_property('resource_object')==unread.get_editor_property('NoteImage'));chk('Journal still excludes unread note',len(p.get_editor_property('DiscoveredNotes')),2);s.update(phase='finish',at=now);save();return
  if phase=='finish' and now-s['at']>.4:
   p=s['p'];p.call_method('CloseNoteReader',args=());chk('Repeated sessions leave movement restored',p.get_controller().is_move_input_ignored(),False);chk('Repeated sessions leave camera restored',p.get_controller().is_look_input_ignored(),False);finish()
 except Exception:finish(traceback.format_exc())
h=unreal.register_slate_post_tick_callback(tick);save()

