import unreal as u,json,pathlib,traceback
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
out={}
level=u.get_editor_subsystem(u.LevelEditorSubsystem)
actor=u.get_editor_subsystem(u.EditorActorSubsystem)
paths=['/Game/Maps/'+n for n in ['LVL_Facility','Underground_city_lvl','LVL_ResearchFacility','LVL_LuxuryMansionEstate','LVL_Z13_ContainmentHall']]+['/Game/ResearchFacility/Maps/LVL_ResearchFacility','/Game/ThirdPerson/Lvl_ThirdPerson']
for path in paths:
 if not u.EditorAssetLibrary.does_asset_exist(path):continue
 try:
  assert level.load_level(path)
  w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
  ws=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,u.WorldSettings))
  gm=ws.get_editor_property('default_game_mode') or u.load_class(None,'/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode_C')
  cdo=u.get_default_object(gm)
  gc=u.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C')
  out[path]={'mode':gm.get_path_name(),'pawn':str(cdo.get_editor_property('default_pawn_class')),'controller':str(cdo.get_editor_property('player_controller_class')),'guards':len(u.GameplayStatics.get_all_actors_of_class(w,gc))}
 except:out[path]={'error':traceback.format_exc()}
 (r/'close-combat-map-audit.json').write_text(json.dumps(out,indent=2))
