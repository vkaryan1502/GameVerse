import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={'compiled':{},'pickups':[]};s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in s.get_all_level_actors():
 if a.get_actor_label() in ['WeaponSystem_Pistol_Pickup','WeaponSystem_Ammo_Pickup']:
  mesh=a.get_editor_property('ItemMesh');o,e,_=unreal.SystemLibrary.get_component_bounds(mesh);a.set_actor_location(a.get_actor_location()+unreal.Vector(0,0,19.8001-(o.z-e.z)),False,True);r['pickups'].append({'label':a.get_actor_label(),'mesh':mesh.get_editor_property('static_mesh').get_path_name(),'scale':str(mesh.get_editor_property('relative_scale3d')),'location':str(a.get_actor_location())})
for p in ['/Game/Blueprints/AI/AI_Character/BP_Guard','/Game/Blueprints/Weapons/BP_Pistol','/Game/Blueprints/Weapons/BP_GuardPistol','/Game/Blueprints/Items/BP_ItemBase','/Game/Blueprints/Items/BP_Ammo','/Game/Animations/ABP_Player','/Game/Animations/ABP_Guard']:
 b=unreal.load_asset(p);BT.compile_blueprint(b,True);r['compiled'][p]=str(b.get_editor_property('status'))
r['saved']=unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);pathlib.Path('C:/Users/vk285/Documents/New folder/pistol-revision-final-save.json').write_text(json.dumps(r,indent=2))

