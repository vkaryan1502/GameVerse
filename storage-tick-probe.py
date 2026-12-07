import unreal,json
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];cls=unreal.load_class(None,'/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage_C');a=unreal.GameplayStatics.get_all_actors_of_class(w,cls)[0];p=unreal.GameplayStatics.get_player_character(w,0)
if not a.get_editor_property('bIsOpen'):a.call_method('Interact',args=(p,))
r={'tick':str(a.get_editor_property('primary_actor_tick')),'tick_enabled':a.is_actor_tick_enabled(),'goal':a.get_editor_property('StorageGoal'),'alpha_before':a.get_editor_property('StorageAlpha')};a.call_method('UpdateStorageMotion',args=(.2,));r['alpha_after_manual_tick']=a.get_editor_property('StorageAlpha');json.dump(r,open('C:/Users/vk285/Documents/New folder/storage-tick-probe.json','w'),indent=2)
