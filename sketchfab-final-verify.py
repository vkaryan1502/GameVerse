import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');by={a.get_actor_label():a for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()};report={'targets':[],'unrelated_equipment':[]}
rows=json.loads((R/'replace-remaining-result.json').read_text())['replaced']
for row in rows:
 a=by[row['actor']];meshes=[c.static_mesh.get_path_name() for c in a.get_components_by_class(unreal.StaticMeshComponent) if c.static_mesh]
 report['targets'].append({'actor':row['actor'],'class':a.get_class().get_path_name(),'meshes':meshes,'collision':all(c.get_collision_enabled()!=unreal.CollisionEnabled.NO_COLLISION for c in a.get_components_by_class(unreal.StaticMeshComponent) if c.get_name() in ['DoorFrame','DoorMesh'])})
for name in ['R06_Server_Rack_A_Body_Interactive','R06_Server_Rack_B_Body_Interactive','R08_Specimen_Refrigerator_Body_Interactive']:
 a=by[name];report['unrelated_equipment'].append({'actor':name,'restored':all('/Art/PolyHaven/' in c.static_mesh.get_path_name() for c in a.get_components_by_class(unreal.StaticMeshComponent) if c.static_mesh and c.get_name() in ['DoorFrame','DoorMesh'])})
for row in json.loads((R/'sketchfab-monitor-result.json').read_text())['replaced']:
 old=by.get(row['actor'].replace('_Monitor_','_Screen_'))
 if old and old.get_name()!=by[row['actor']].get_name():old.modify();old.set_actor_hidden_in_game(True);old.set_is_temporarily_hidden_in_editor(True);old.set_actor_enable_collision(False)
report['monitor_count']=len(json.loads((R/'sketchfab-monitor-result.json').read_text())['replaced'])
report['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_outermost()],False)
(R/'sketchfab-final-verification.json').write_text(json.dumps(report,indent=2))

