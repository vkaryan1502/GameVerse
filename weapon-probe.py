import unreal,json,pathlib
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);g=p.get_editor_property('EquippedPistol')
r={'time':unreal.GameplayStatics.get_time_seconds(w),'paused':unreal.GameplayStatics.is_game_paused(w),'gun':{x:str(g.get_editor_property(x)) for x in ['IsReloading','CurrentMagazineAmmo','WeaponOwner']},'spawn':{x:[a for a in dir(getattr(unreal,x)) if 'spawn' in a.lower()] for x in ['GameplayStatics','Actor','World','EditorLevelLibrary']}}
pathlib.Path('C:/Users/vk285/Documents/New folder/weapon-probe.json').write_text(json.dumps(r,indent=2))
