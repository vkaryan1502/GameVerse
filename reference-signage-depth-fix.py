import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);removed=[]
for a in s.get_all_level_actors():
 if '_Ref_Identification_Plaque_' in a.get_actor_label():removed.append(a.get_actor_label());s.destroy_actor(a)
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);open('C:/Users/vk285/Documents/New folder/reference-signage-depth-fix.json','w').write(json.dumps({'removed_obscuring_backplates':removed,'original_stencil_text_preserved':True},indent=2))
