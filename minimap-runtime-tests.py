import unreal,json,time,traceback
R='C:/Users/vk285/Documents/New folder/';w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);h=unreal.GameplayStatics.get_game_mode(w).get_editor_property('GameplayHUD');origin=p.get_actor_transform();tests=[];began=time.monotonic()
p.set_actor_location(unreal.Vector(1785,6950,92),False,True)
def tick(dt):
 if time.monotonic()-began<1:return
 try:
  pos=h.get_editor_property('FacilityPlayerMarkerSlot').get_position();actual=[pos.x,pos.y];expected=[90+(1785+3600)*.058,104+(6950+7500)*.058];tests.append({'name':'marker_follows_player','passed':all(abs(a-b)<.1 for a,b in zip(actual,expected)),'actual':actual,'expected':expected})
  p.call_method('ToggleLevelMap',args=());tests.append({'name':'second_toggle_closes','passed':not h.get_editor_property('FacilityMapVisible') and str(h.get_editor_property('FacilityMapRoot').get_visibility()).find('COLLAPSED')>=0})
  for i in range(4):p.call_method('ToggleLevelMap',args=())
  tests.append({'name':'repeat_toggle_stable','passed':not h.get_editor_property('FacilityMapVisible')})
  root=h.get_editor_property('FacilityMapRoot');tests.append({'name':'one_map_overlay','passed':sum(c==root for c in h.get_editor_property('CanvasPanel_2').get_all_children())==1})
  json.dump({'tests':tests,'passed':all(t['passed'] for t in tests)},open(R+'minimap-runtime-tests.json','w'),indent=2)
 except Exception:json.dump({'error':traceback.format_exc(),'tests':tests},open(R+'minimap-runtime-tests.json','w'),indent=2)
 p.set_actor_transform(origin,False,True);unreal.unregister_slate_post_tick_callback(handle)
handle=unreal.register_slate_post_tick_callback(tick)
