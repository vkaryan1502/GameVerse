import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in s.get_all_level_actors():
 if isinstance(a,unreal.DecalActor) and a.get_actor_label().startswith('P9_Wear_'):a.set_actor_rotation(unreal.Rotator(pitch=90) if a.get_actor_label().endswith('_Floor') else unreal.Rotator(),False)
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
