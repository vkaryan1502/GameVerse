import unreal,json,pathlib,re
R=pathlib.Path('C:/Users/vk285/Documents/New folder');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();out={'removed_legacy_panels':[],'aligned_panels':[]}
for a in sub.get_all_level_actors():
 label=a.get_actor_label()
 if re.match(r'^R03_Ref_(West|East)_Observation_Window_\d+$',label):
  a.modify();a.set_actor_hidden_in_game(True);a.set_is_temporarily_hidden_in_editor(True);a.set_actor_enable_collision(False);out['removed_legacy_panels'].append(label)
 if label.startswith('R03_Z13_') and ('_Glass_Inspection_Face' in label or '_End_Glass' in label):
  o,e=a.get_actor_bounds(False);out['aligned_panels'].append({'label':label,'origin':list(o.to_tuple()),'extent':list(e.to_tuple()),'collision_enabled':a.get_actor_enable_collision()})
sub.clear_actor_selection_set();out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False)
(R/'room03-glass-fix-result.json').write_text(json.dumps(out,indent=2))
