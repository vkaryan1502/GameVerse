import unreal,json,pathlib,shutil
R=pathlib.Path('C:/Users/vk285/Documents/New folder');w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert 'Underground_city_lvl' in w.get_path_name();backup=R/'Room03_Reference_Backup_20261101.umap'
if not backup.exists():shutil.copy2('C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap',backup)
out=[]
for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
 label=a.get_actor_label();p=a.get_actor_location()
 if label.startswith('R03') or ('Floor_' in label and -3200<p.x<-100 and -3500<p.y<0):
  o,e=a.get_actor_bounds(False);out.append({'name':a.get_name(),'label':label,'location':list(p.to_tuple()),'origin':list(o.to_tuple()),'extent':list(e.to_tuple()),'class':a.get_class().get_path_name()})
(R/'room03-inspection.json').write_text(json.dumps(out,indent=2))
