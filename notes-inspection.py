import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');r={'world':str(unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()),'graphs':{},'ui':{},'api':{}}
for path,names in [('/Game/Blueprints/Characters/BP_Player.BP_Player',['CanPerformGameplay','ToggleInventory','CloseInventory','ToggleLevelMap','QuickHeal','RefreshNearbyItemPrompt','TryInteractNearbyItem','Interact']),('/Game/UI/WBP_Inventory.WBP_Inventory',['BuildInventoryUI','CloseInventory']),('/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase',['ConfigureNearbyPickup']),('/Game/Blueprints/BP_ShadowEscapeGameInstance.BP_ShadowEscapeGameInstance',[])]:
 b=unreal.load_asset(path)
 if not b:continue
 for n in names:
  try:r['graphs'][path+':'+n]=BT.read_graph_dsl(unreal.load_object(None,path+':'+n))
  except Exception as e:r['graphs'][n]=str(e)
for p in ['/Game/UI/WBP_Inventory','/Game/UI/WBP_Interaction']:
 b=unreal.load_asset(p);r['ui'][p]={}
 for n in ['widget_tree','WidgetTree']:
  try:r['ui'][p][n]=str(b.get_editor_property(n))
  except Exception as e:r['ui'][p][n]=str(e)
for n in ['WidgetBlueprintEditorLibrary','WidgetBlueprintFactory','WidgetTree','WidgetBlueprint','WidgetBlueprintLibrary','BlueprintEditorLibrary']:
 c=getattr(unreal,n,None);r['api'][n]=[x for x in dir(c) if any(y in x.lower() for y in ['widget','root','override','function','tree'])] if c else None
(R/'notes-inspection.json').write_text(json.dumps(r,indent=2))
