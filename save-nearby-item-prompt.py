import unreal,json,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={'compiled':{},'saved':{}}
try:
 for path in ['/Game/Blueprints/Items/BP_ItemBase','/Game/Blueprints/Characters/BP_Player']:
  bp=unreal.load_asset(path);BT.compile_blueprint(bp);r['compiled'][path]=str(bp.get_editor_property('status'))
  if bp.get_editor_property('status')!=unreal.BlueprintStatus.BS_UP_TO_DATE:raise RuntimeError('Compile failed '+path)
  r['saved'][path]=unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['map']=w.get_path_name();r['saved']['/Game/Maps/LVL_Facility']=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
 r['new_gameplay_assets_created']=False
except Exception:r['error']=traceback.format_exc()
open('C:/Users/vk285/Documents/New folder/nearby-item-prompt-save.json','w').write(json.dumps(r,indent=2))
