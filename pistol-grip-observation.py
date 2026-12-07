import unreal,json,pathlib
from editor_toolset.toolsets.object import ObjectTools as OT
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);g=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C'))[0];OT.set_properties(g,json.dumps({'UsePistol':True}));unreal.SystemLibrary.clear_timer(g,'PumpStealthAI');unreal.SystemLibrary.clear_timer(g,'UpdateDetection');g.get_controller().stop_movement();brain=g.get_controller().get_component_by_class(unreal.BrainComponent)
if brain:brain.stop_logic('Visual weapon grip check only')
g.set_actor_location(p.get_actor_location()+unreal.Vector(0,130,0),False,True);g.set_actor_rotation(unreal.Rotator(yaw=0),True);p.get_controller().set_control_rotation(unreal.Rotator(yaw=90));p.get_component_by_class(unreal.SpringArmComponent).set_editor_property('target_arm_length',220.0)
r={}
for label,a in [('player',p),('guard',g)]:
 gun=a.get_editor_property('EquippedPistol' if label=='player' else 'RangedPistol');r[label]={'hand':str(a.get_component_by_class(unreal.SkeletalMeshComponent).get_socket_transform('WeaponSocket')),'weapon':str(gun.get_actor_transform()),'mesh':str(gun.get_editor_property('ItemMesh').get_world_transform())}
pathlib.Path('C:/Users/vk285/Documents/New folder/pistol-grip-observation.json').write_text(json.dumps(r,indent=2))
