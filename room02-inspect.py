import unreal,json,pathlib,shutil
R=pathlib.Path('C:/Users/vk285/Documents/New folder');unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl');out={'actors':[]}
src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap');backup=R/'Room02_Reference_Backup_20261101.umap'
if not backup.exists():shutil.copy2(src,backup)
for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
 p=a.get_actor_location();label=a.get_actor_label()
 if label.startswith('R02') or (200<p.x<2100 and -6800<p.y<-3500 and any(s in label.lower() for s in ['wall','floor','stair','door','roof'])):
  o,e=a.get_actor_bounds(False);out['actors'].append({'name':a.get_name(),'label':label,'class':a.get_class().get_path_name(),'location':list(p.to_tuple()),'origin':list(o.to_tuple()),'extent':list(e.to_tuple())})
(R/'room02-inspection.json').write_text(json.dumps(out,indent=2))
