import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={'blueprints':[],'actors':[],'animation_notifies':[]}
paths=['/Game/Blueprints/Components/BPC_GameplayAudio','/Game/Blueprints/Characters/BP_Player','/Game/Blueprints/AI/AI_Character/BP_Guard','/Game/Blueprints/Doors/BP_Door','/Game/Blueprints/Interactables/BP_InteractiveStorage','/Game/Animations/Notifies/BP_AN_FootstepContact']
cls=unreal.load_class(None,paths[0]+'.BPC_GameplayAudio_C')
for p in paths:
 b=unreal.load_asset(p);unreal.BlueprintEditorLibrary.compile_blueprint(b)
 out['blueprints'].append({'path':p,'status':str(b.get_editor_property('status')),'saved':unreal.EditorAssetLibrary.save_loaded_asset(b,False)})
for row in json.loads((R/'audio-contact-notifies-result.json').read_text()):
 a=unreal.load_asset(row['animation']);out['animation_notifies'].append({'path':row['animation'],'count':len(unreal.AnimationLibrary.get_animation_notify_events(a)),'saved':unreal.EditorAssetLibrary.save_loaded_asset(a,False)})
unreal.EditorAssetLibrary.save_asset('/Game/Audio/SA_Gameplay',False)
for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
 comp=a.get_component_by_class(cls)
 if comp and len(out['actors'])<8:out['actors'].append({'actor':a.get_actor_label(),'sound':str(comp.get_editor_property('OpenSound'))})
(R/'audio-verify-save-result.json').write_text(json.dumps(out,indent=2))
