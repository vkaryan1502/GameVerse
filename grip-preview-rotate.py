import unreal as u
w=u.EditorLevelLibrary.get_pie_worlds(False)[0]
p=u.GameplayStatics.get_player_character(w,0)
gun=p.get_editor_property('EquippedPistol')
gun.set_actor_relative_location(u.Vector(-120,0,155),False,True)
gun.set_actor_relative_rotation(u.Rotator(pitch=-25),False,True)



