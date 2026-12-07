import unreal,json,time
R='C:/Users/vk285/Documents/New folder/';w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];a=next(a for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage_C')) if a.get_actor_label()=='R01_Storage_1_Interactive');rows=[];state={'started':False};unreal.SystemLibrary.execute_console_command(w,'t.MaxFPS 60')
def tick(dt):
 if not state['started']:
  a.call_method('Interact',args=(unreal.GameplayStatics.get_player_character(w,0),));state['started']=True;state['t']=unreal.GameplayStatics.get_time_seconds(w)
 rows.append({'dt':dt,'time':unreal.GameplayStatics.get_time_seconds(w)-state['t'],'alpha':a.get_editor_property('StorageAlpha')})
 if len(rows)>=12:
  json.dump(rows,open(R+'storage-animation-probe.json','w'),indent=2);unreal.unregister_slate_post_tick_callback(h)
h=unreal.register_slate_post_tick_callback(tick)
