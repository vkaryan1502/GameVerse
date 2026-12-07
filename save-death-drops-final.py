import unreal,json,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
ROOT='C:/Users/vk285/Documents/New folder/'
r={'removed_helpers':[],'compiled':{},'saved':{},'defaults':{}}
try:
 for path,names in [('/Game/Blueprints/Characters/BP_Player',['ValidationSpawnActor','ValidationTracePickup']),('/Game/Blueprints/Components/BPC_Inventory',['ValidationClearInventory'])]:
  bp=unreal.load_asset(path)
  for name in names:
   if unreal.load_object(None,bp.get_path_name()+':'+name):BT.remove_function_graph(bp,name);r['removed_helpers'].append(path+':'+name)
 paths=['/Game/Blueprints/Characters/BP_Player','/Game/Blueprints/Components/BPC_Inventory','/Game/Blueprints/Items/BP_ItemBase','/Game/Blueprints/Items/BP_Ammo','/Game/Blueprints/Items/BP_Battery','/Game/Blueprints/Items/BP_Medkit','/Game/Blueprints/Items/BP_Keycard_Base','/Game/UI/WBP_Inventory','/Game/UI/WBP_GameplayHUD','/Game/Blueprints/BP_ShadowEscapeGameState']
 for path in paths:
  bp=unreal.load_asset(path);BT.compile_blueprint(bp);status=str(bp.get_editor_property('status'));r['compiled'][path]=status
  if bp.get_editor_property('status')!=unreal.BlueprintStatus.BS_UP_TO_DATE:raise RuntimeError('Compile failed: '+path+' '+status)
 for path in paths:r['saved'][path]=unreal.EditorAssetLibrary.save_loaded_asset(unreal.load_asset(path),False)
 r['saved']['/Game/Maps/LVL_Facility']=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
 p=unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Characters/BP_Player.BP_Player_C'))
 from editor_toolset.toolsets.object import ObjectTools as OT
 r['defaults']['player']=json.loads(OT.get_properties(p,['Health','IsDead','DeathPoseFinalized']))
 for kind in ['BP_Ammo','BP_Battery','BP_Medkit']:
  r['defaults'][kind]=json.loads(OT.get_properties(unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Items/'+kind+'.'+kind+'_C')),['ItemData']))
 r['temporary_functions_absent']=all(unreal.load_object(None,path+'.'+path.split('/')[-1]+':'+name) is None for path,names in [('/Game/Blueprints/Characters/BP_Player',['ValidationSpawnActor','ValidationTracePickup']),('/Game/Blueprints/Components/BPC_Inventory',['ValidationClearInventory'])] for name in names)
except Exception:r['error']=traceback.format_exc()
open(ROOT+'death-drops-final-save.json','w').write(json.dumps(r,indent=2))
