import unreal,json,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
ROOT='C:/Users/vk285/Documents/New folder/'
r={'assets':{},'placed_ammo':[],'placed_invalid':[]}
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
 for a in unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C')):
  d=json.loads(OT.get_properties(a,['ItemData']))['ItemData']
  if a.get_class().get_name()=='BP_Ammo_C' and d['itemId']=='Ammo' and d['quantity']==1:
   d['quantity']=5;OT.set_properties(a,json.dumps({'ItemData':d}));r['placed_ammo'].append(a.get_path_name())
  if d['itemId'] in ['',None,'None']:
   default=json.loads(OT.get_properties(unreal.get_default_object(a.get_class()),['ItemData']))['ItemData']
   if default['itemId'] not in ['',None,'None']:
    OT.set_properties(a,json.dumps({'ItemData':default}));d=default;r['placed_invalid'].append(a.get_path_name())
  a.call_method('ConfigureWorldDrop',args=(a.get_editor_property('ItemData'),))
 for path in ['/Game/Blueprints/Characters/BP_Player','/Game/Blueprints/Components/BPC_Inventory','/Game/Blueprints/Items/BP_ItemBase','/Game/Blueprints/Items/BP_Ammo','/Game/Blueprints/Items/BP_Battery','/Game/Blueprints/Items/BP_Medkit','/Game/Blueprints/Items/BP_Keycard_Base','/Game/UI/WBP_Inventory','/Game/Blueprints/BP_ShadowEscapeGameState']:
  bp=unreal.load_asset(path);BT.compile_blueprint(bp);r['assets'][path]=str(bp.get_editor_property('status'))
except Exception:r['error']=traceback.format_exc()
open(ROOT+'death-drop-preflight.json','w').write(json.dumps(r,indent=2))
