import unreal,json
from editor_toolset.toolsets.object import ObjectTools as OT
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();p=unreal.GameplayStatics.get_player_character(w,0)
i=p.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'))
p.call_method('SetHUDTestVitals',args=(40.0,100.0));i.call_method('ResetHUDTestInventory')
a=p.call_method('SpawnHUDTestActor',args=(0,));d=json.loads(OT.get_properties(a,['ItemData']))['ItemData'];d['quantity']=2;OT.set_properties(a,json.dumps({'ItemData':d}));a.call_method('Interact',args=(p,))
p.call_method('ToggleInventory');widget=p.get_editor_property('InventoryWidget');widget.call_method('SelectItem',args=(0,));widget.call_method('DropSelectedItem')
