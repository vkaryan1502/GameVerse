import unreal
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);r=p.get_editor_property('NoteReader');r.get_editor_property('ReaderTitle').set_text('Select a document')
