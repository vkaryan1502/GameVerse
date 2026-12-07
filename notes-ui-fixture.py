import unreal,json,pathlib,time
R=pathlib.Path('C:/Users/vk285/Documents/New folder')
def setup(dt):
 ws=unreal.EditorLevelLibrary.get_pie_worlds(False)
 if not ws:return
 w=ws[0];p=unreal.GameplayStatics.get_player_character(w,0)
 if not p or unreal.GameplayStatics.get_time_seconds(w)<.8:return
 for g in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C')):
  unreal.SystemLibrary.clear_timer(g,'PumpStealthAI');unreal.SystemLibrary.clear_timer(g,'UpdateDetection');g.get_controller().stop_movement();b=g.get_controller().get_component_by_class(unreal.BrainComponent)
  if b:b.stop_logic('Notes button verification fixture')
 n=next(n for n in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Items/BP_InteractableNote.BP_InteractableNote_C')) if str(n.get_editor_property('NoteID'))=='Z13_DIRECTIVE_04');p.set_actor_location(n.get_actor_location()+unreal.Vector(-80,0,95),False,True);p.get_controller().set_control_rotation(unreal.Rotator(yaw=0));p.call_method('Interact',args=(p,));r=p.get_editor_property('NoteReader');(R/'notes-ui-fixture.json').write_text(json.dumps({'reading':p.get_editor_property('IsReadingNote'),'buttons_bound':r.get_editor_property('ButtonsBound'),'title':str(r.get_editor_property('ReaderTitle').get_text())},indent=2));unreal.unregister_slate_post_tick_callback(h)
h=unreal.register_slate_post_tick_callback(setup)
