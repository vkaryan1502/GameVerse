import unreal,json,pathlib,math
R=pathlib.Path('C:/Users/vk285/Documents/New folder');w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl');s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);out={'disabled_old_components':[],'navigation_debug_disabled':[]}
for a in s.get_all_level_actors():
 n=a.get_actor_label()
 if n=='R01_Research_Dais' or n.startswith(('R01_Dais_','R01_Ref_Central_Grille_','R01_Ref_Floor_Lamp_')):
  for c in a.get_components_by_class(unreal.SceneComponent):c.set_visibility(False,True);c.set_hidden_in_game(True,True)
  a.set_actor_hidden_in_game(True);a.set_actor_enable_collision(False);out['disabled_old_components'].append(n)
 if isinstance(a,unreal.RecastNavMesh):
  try:a.set_editor_property('enable_drawing',False);out['navigation_debug_disabled'].append(n)
  except:pass
# Audit original supported routes and architecture; perform no geometry changes outside Room01.
before=json.loads((R/'r01-new-reference-build-result.json').read_text())['protected'];by={a.get_name():a for a in s.get_all_level_actors()};changed=[]
for old in before:
 a=by.get(old['name'])
 if not a or (a.get_actor_location()-unreal.Vector(*old['p'])).length()>.1:changed.append(old['label'])
out['protected_actor_location_changes']=changed
out['new_actor_count']=sum(a.get_actor_label().startswith('R01_RefMatch_') for a in s.get_all_level_actors())
out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
(R/'r01-new-reference-polish-result.json').write_text(json.dumps(out,indent=2))
