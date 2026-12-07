import unreal,json,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
r={}
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();p=unreal.GameplayStatics.get_player_character(w,0)
 i=p.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'))
 i.call_method('SetInventoryTestFixture',args=(0,0,0,0,40.0,35.0))
 a=p.call_method('SpawnInventoryTestActor',args=(0,))
 camera=p.get_component_by_class(unreal.CameraComponent)
 distance=json.loads(OT.get_properties(p,['InteractionDistance']))['InteractionDistance']
 position=camera.get_world_location()+camera.get_forward_vector()*float(distance*.65)
 a.set_actor_location(position,False,True)
 meshes=a.get_components_by_class(unreal.StaticMeshComponent)
 r={'ready':True,'actor':a.get_path_name(),'position':str(position),'range':distance,'meshes':[str(m.get_editor_property('StaticMesh')) for m in meshes],'inventory':i.get_path_name()}
except Exception:r={'error':traceback.format_exc()}
open('C:/Users/vk285/Documents/New folder/inventory-input-check.json','w').write(json.dumps(r,indent=2))
