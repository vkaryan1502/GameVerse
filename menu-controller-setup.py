import unreal,json,traceback,pathlib
import toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={}
try:
 for name,base in [('BP_MainMenuController',unreal.PlayerController),('BP_MainMenuGameMode',unreal.GameModeBase)]:
  path='/Game/Blueprints/'+name
  if not unreal.EditorAssetLibrary.does_asset_exist(path):
   f=unreal.BlueprintFactory();f.set_editor_property('parent_class',base);unreal.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/Blueprints',unreal.Blueprint,f)
 bp=unreal.load_asset('/Game/Blueprints/BP_MainMenuController')
 graph=unreal.load_object(None,bp.get_path_name()+':EventGraph')
 with toolset_registry.tool_raising_exceptions():
  BT.write_graph_dsl(graph,'''(event EventBeginPlay
  (bind menu (UserInterface|CreateWidget :Class "/Game/UI/WBP_MainMenu.WBP_MainMenu_C" :OwningPlayer self))
  (UserInterface|Viewport|AddToViewport :self menu :ZOrder 100)
  (Variables|MouseInterface|SetShowMouseCursor :bShowMouseCursor true)
  (Input|SetInputModeUIOnly :PlayerController self :InWidgetToFocus menu :InMouseLockMode "DoNotLock"))''')
 unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
 gm=unreal.load_asset('/Game/Blueprints/BP_MainMenuGameMode');cdo=unreal.get_default_object(gm.generated_class());cdo.set_editor_property('player_controller_class',bp.generated_class());cdo.set_editor_property('default_pawn_class',None);cdo.set_editor_property('hud_class',None);unreal.EditorAssetLibrary.save_loaded_asset(gm,False)
 # Preserve current edits before creating the separate lightweight menu level.
 unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True)
 if not unreal.EditorAssetLibrary.does_asset_exist('/Game/Maps/LVL_MainMenu'):
  world=unreal.EditorLoadingAndSavingUtils.new_blank_map(False);world.get_world_settings().set_editor_property('default_game_mode',gm.generated_class());unreal.EditorLoadingAndSavingUtils.save_map(world,'/Game/Maps/LVL_MainMenu')
  unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl')
 out={'controller_status':str(bp.get_editor_property('status')),'menu_level':unreal.EditorAssetLibrary.does_asset_exist('/Game/Maps/LVL_MainMenu')}
except Exception:out={'error':traceback.format_exc()}
(R/'menu-controller-result.json').write_text(json.dumps(out,indent=2))


