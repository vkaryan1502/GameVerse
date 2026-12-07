import unreal,json,time
R='C:/Users/vk285/Documents/New folder/';w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];cls=unreal.load_class(None,'/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage_C');a=unreal.GameplayStatics.get_all_actors_of_class(w,cls)[0];p=unreal.GameplayStatics.get_player_character(w,0)
if not a.get_editor_property('bIsOpen'):a.call_method('Interact',args=(p,))
r={'time_before':unreal.GameplayStatics.get_time_seconds(w),'alpha_before':a.get_editor_property('StorageAlpha'),'timer_methods':[n for n in dir(unreal.SystemLibrary) if 'timer' in n]};a.call_method('StepStorageAnimation',args=());r['alpha_after_step']=a.get_editor_property('StorageAlpha');a.call_method('UpdateStorageMotion',args=(.2,));r['alpha_after_direct']=a.get_editor_property('StorageAlpha');t=time.monotonic()
def check(dt):
 if time.monotonic()-t<1:return
 r['time_after']=unreal.GameplayStatics.get_time_seconds(w);r['alpha_after_wait']=a.get_editor_property('StorageAlpha');json.dump(r,open(R+'storage-timer-probe.json','w'),indent=2);unreal.unregister_slate_post_tick_callback(handle)
handle=unreal.register_slate_post_tick_callback(check)
