import unreal,json,traceback
r={}
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();p=unreal.GameplayStatics.get_player_character(w,0)
 i=p.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'))
 i.call_method('SetInventoryTestFixture',args=(3,2,1,1,40.0,35.0))
 p.call_method('ToggleInventory')
 p.get_editor_property('InventoryWidget').call_method('SelectItem',args=(0,))
 r={'preview':True,'widget':p.get_editor_property('InventoryWidget').get_path_name()}
except Exception:r={'error':traceback.format_exc()}
open('C:/Users/vk285/Documents/New folder/inventory-preview-result.json','w').write(json.dumps(r))
