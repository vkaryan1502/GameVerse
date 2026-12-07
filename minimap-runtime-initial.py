import unreal,json,time,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);h=unreal.GameplayStatics.get_game_mode(w).get_editor_property('GameplayHUD')
 r['initialized']=h.get_editor_property('HUDInitialized');r['constructed']=h.get_editor_property('FacilityMapConstructed');r['initial_visible']=h.get_editor_property('FacilityMapVisible');p.call_method('ToggleLevelMap',args=());r['after_toggle']=h.get_editor_property('FacilityMapVisible');r['root_visibility']=str(h.get_editor_property('FacilityMapRoot').get_visibility());r['marker']=list(h.get_editor_property('FacilityPlayerMarkerSlot').get_position().to_tuple());r['player']=list(p.get_actor_location().to_tuple());r['hud_status']=str(unreal.load_asset('/Game/UI/WBP_GameplayHUD').get_editor_property('status'));r['player_status']=str(unreal.load_asset('/Game/Blueprints/Characters/BP_Player').get_editor_property('status'))
 json.dump(r,open(R+'minimap-runtime-initial.json','w'),indent=2)
except Exception:json.dump({'error':traceback.format_exc(),'results':r},open(R+'minimap-runtime-initial.json','w'),indent=2)

