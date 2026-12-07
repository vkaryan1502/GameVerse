import unreal,json,traceback
ROOT='C:/Users/vk285/Documents/New folder/'
r={}
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();guard=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'))[0];guard.call_method('PrepareGuardTeardownTest');weapon=guard.get_editor_property('CurrentWeapon');r['weapon_before']=unreal.SystemLibrary.is_valid(weapon);guard.destroy_actor();r['guard_after']=unreal.SystemLibrary.is_valid(guard);r['weapon_after']=unreal.SystemLibrary.is_valid(weapon);r['passed']=r['weapon_before'] and not r['guard_after'] and not r['weapon_after']
except Exception:r['error']=traceback.format_exc()
open(ROOT+'guard-teardown-test.json','w').write(json.dumps(r,indent=2))

