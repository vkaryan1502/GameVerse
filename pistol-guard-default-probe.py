import unreal,json,pathlib
p='/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C';c=unreal.load_class(None,p);r={}
for o in [unreal.get_default_object(c)]+[a for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors() if a.get_class()==c]:
 r[o.get_path_name()]={k:str(o.get_editor_property(k)) for k in ['UsePistol','GuardHealth','GuardMaxHealth','GuardIsDead','RangedAttackRange']}
pathlib.Path('C:/Users/vk285/Documents/New folder/pistol-guard-default-probe.json').write_text(json.dumps(r,indent=2))
