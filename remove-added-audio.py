import unreal,json,pathlib,traceback,shutil
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');report={'cleared_graphs':[],'removed_notify_tracks':[],'cleared_sound_references':[],'compiled':[]}
try:
 backup=R/'Remove_Added_Audio_Backup';backup.mkdir(exist_ok=True)
 targets={
 '/Game/Blueprints/Components/BPC_GameplayAudio':['PlayHeal','PlayDamage','PlayDeath','PlayOpen','PlayClose','PlayInventory','PlayLand','PlayJump','PlayFootstep'],
 '/Game/Blueprints/BP_ShadowEscapeGameInstance':['StartMenuMusic','StartGameplayMusic','StopMusic','ApplyAudioSettings'],
 '/Game/Blueprints/Characters/BP_Player':['StartGameplayAudio','PlayJumpFeedback','PlayLandFeedback']}
 for path,names in targets.items():
  bp=unreal.load_asset(path)
  if not bp:continue
  src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content')/(path.removeprefix('/Game/')+'.uasset');dest=backup/(path.removeprefix('/Game/')+'.uasset');dest.parent.mkdir(parents=True,exist_ok=True)
  if src.exists() and not dest.exists():shutil.copy2(src,dest)
  for name in names:
   g=unreal.load_object(None,bp.get_path_name()+':'+name)
   if not g:continue
   params='Sprinting Crouching' if name=='PlayFootstep' else ''
   BT.write_graph_dsl(g,'(fn '+name+' ('+params+'))');report['cleared_graphs'].append(path+':'+name)
  cdo=unreal.get_default_object(bp.generated_class())
  refs=['HealSound','DamageSound','DeathSound','OpenSound','CloseSound','InventorySound','WalkSound','RunSound','SprintSound','CrouchSound','LandSound','JumpSound'] if 'BPC_GameplayAudio' in path else ['MenuMusic','GameplayMusic','MusicComponent'] if 'GameInstance' in path else []
  for key in refs:
   cdo.set_editor_property(key,None);report['cleared_sound_references'].append(path+':'+key)
  unreal.BlueprintEditorLibrary.compile_blueprint(bp);report['compiled'].append({'asset':path,'status':str(bp.get_editor_property('status'))});unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
 for row in json.loads((R/'audio-contact-notifies-result.json').read_text()):
  a=unreal.load_asset(row['animation'])
  if 'GameplayFootContacts' in [str(t) for t in unreal.AnimationLibrary.get_animation_notify_track_names(a)]:
   unreal.AnimationLibrary.remove_animation_notify_track(a,'GameplayFootContacts');unreal.EditorAssetLibrary.save_loaded_asset(a,False);report['removed_notify_tracks'].append(row['animation'])
 cls=unreal.load_class(None,'/Game/Blueprints/Components/BPC_GameplayAudio.BPC_GameplayAudio_C')
 for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
  comp=a.get_component_by_class(cls)
  if comp:
   comp.modify()
   for key in ['HealSound','DamageSound','DeathSound','OpenSound','CloseSound','InventorySound','WalkSound','RunSound','SprintSound','CrouchSound','LandSound','JumpSound']:comp.set_editor_property(key,None)
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();report['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False)
except Exception:report['error']=traceback.format_exc()
(R/'remove-added-audio-result.json').write_text(json.dumps(report,indent=2))
