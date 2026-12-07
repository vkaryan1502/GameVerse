import unreal,json,pathlib,shutil
R=pathlib.Path('C:/Users/vk285/Documents/New folder')
project=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape')
backup=R/'Audio_Combat_Backup_20261030'
for rel in ['Blueprints/Characters/BP_Player.uasset','Blueprints/Interactables/BP_InteractiveStorage.uasset','Blueprints/Doors/BP_Door.uasset','Blueprints/AI/AI_Character/BP_Guard.uasset']:
 src=project/'Content'/rel; dst=backup/rel
 if src.exists() and not dst.exists():dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
names={'impact':['footstep_concrete_000','footstep_concrete_001','footstep_wood_000','footstep_grass_000','impactMetal_light_000','impactMetal_medium_000','impactSoft_heavy_000','impactPunch_medium_000'],'interface':['confirmation_001','open_001','close_001','click_001','error_001','drop_001']}
rows=[]
for pack,selected in names.items():
 for name in selected:
  files=list((R/'Audio_Source'/pack).rglob(name+'.ogg'))
  if not files:continue
  dest='/Game/Audio/Kenney/'+name
  if not unreal.EditorAssetLibrary.does_asset_exist(dest):
   task=unreal.AssetImportTask();task.filename=str(files[0]);task.destination_path='/Game/Audio/Kenney';task.automated=True;task.save=True;task.replace_existing=False
   unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
  obj=unreal.load_asset(dest)
  rows.append({'name':name,'source':'https://kenney.nl/assets/'+('impact-sounds' if pack=='impact' else 'interface-sounds'),'creator':'Kenney','license':'CC0 1.0','attribution':'Optional','download_date':'2026-10-30','asset':dest,'imported':obj is not None})
(R/'audio-import-result.json').write_text(json.dumps(rows,indent=2))
