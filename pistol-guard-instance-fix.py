import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets.object import ObjectTools as OT
b=unreal.load_asset('/Game/Blueprints/AI/AI_Character/BP_Guard');BT.compile_blueprint(b,True);c=unreal.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C');r=[]
for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
 if a.get_class()==c:OT.set_properties(a,json.dumps({'UsePistol':True,'GuardMaxHealth':100.0,'RangedAttackRange':1600.0}));r.append(a.get_path_name())
unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);pathlib.Path('C:/Users/vk285/Documents/New folder/pistol-guard-instance-fix.json').write_text(json.dumps({'fixed':r,'status':str(b.get_editor_property('status'))},indent=2))
