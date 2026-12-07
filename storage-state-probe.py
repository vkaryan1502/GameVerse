import unreal,json
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];cls=unreal.load_class(None,'/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage_C');a=unreal.GameplayStatics.get_all_actors_of_class(w,cls)[0];p=unreal.GameplayStatics.get_player_character(w,0)
r=[]
for i in range(3):
 r.append({n:str(a.get_editor_property(n)) for n in ['bIsOpen','bIsLocked','StorageGoal','StorageAlpha','StorageAngle']});a.call_method('Interact',args=(p,))
json.dump(r,open('C:/Users/vk285/Documents/New folder/storage-state-probe.json','w'),indent=2)
