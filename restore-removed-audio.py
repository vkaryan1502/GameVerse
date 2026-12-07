import unreal,json,pathlib,re,toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
R=pathlib.Path('C:/Users/vk285/Documents/New folder')
read=lambda name:(R/name).read_text(encoding='utf-8-sig')
component='/Game/Blueprints/Components/BPC_GameplayAudio'
player='/Game/Blueprints/Characters/BP_Player'
manager='/Game/Blueprints/BP_ShadowEscapeGameInstance'
mapping=json.loads(read('audio-defaults-result.json'))['assigned']
sounds={key:unreal.load_asset('/Game/Audio/Kenney/'+value) for key,value in mapping.items()}
music=unreal.load_asset('/Game/Audio/Music/DeepHumidity')
notify=unreal.load_class(None,'/Game/Animations/Notifies/BP_AN_FootstepContact.BP_AN_FootstepContact_C')
assert music and notify and all(sounds.values())
report={}
def write(path,name,code):
 bp=unreal.load_asset(path)
 graph=unreal.load_object(None,bp.get_path_name()+':'+name)
 assert graph,name
 with toolset_registry.tool_raising_exceptions():
  BT.write_graph_dsl(graph,code)
 report[name]=True
for action in ['Heal','Damage','Death','Open','Close','Inventory','Land','Jump']:
 name='Play'+action
 write(component,name,f'(fn {name} () (Audio|PlaySoundatLocation :Sound (Variables|Default|Get{action}Sound) :Location (Transformation|GetActorLocation (Components|GetOwner)) :VolumeMultiplier 0.7 :AttenuationSettings (Variables|Default|GetSpatialAttenuation)))')
write(component,'PlayFootstep',re.search(r"'''(\(fn PlayFootstep.*?)'''",read('audio-build-footstep.py'),re.S)[1])
for action in ['Jump','Land']:
 name='Play'+action+'Feedback'
 write(player,name,f'(fn {name} () (bind allowed (CallFunction|CanPerformGameplay)) (if allowed (bind audio (Utilities|Casting|CastToBPC_GameplayAudio (Actor|GetComponentByClass self "/Game/Blueprints/Components/BPC_GameplayAudio.BPC_GameplayAudio_C"))) (Class|BPCGameplayAudio|Play{action} :self audio)))')
write(player,'StartGameplayAudio',re.search(r"'(\(fn StartGameplayAudio .*?)'",read('audio-connect-manager.py'))[1])
write(manager,'ApplyAudioSettings',re.search(r"'''(\(fn ApplyAudioSettings.*?)'''",read('audio-build-manager.py'),re.S)[1])
source=read('audio-finish-manager-editor.py').replace("out={}","out={}").replace("open(R+'audio-finish-manager-result.json','w').write(json.dumps(out,indent=2))","assert 'error' not in out,out")
exec(compile(source,'restore_music','exec'),{})
for path in [component,player,manager]:
 bp=unreal.load_asset(path)
 unreal.BlueprintEditorLibrary.compile_blueprint(bp)
 assert 'ERROR' not in str(bp.get_editor_property('status')),path
 if path==component:
  cdo=unreal.get_default_object(bp.generated_class())
  for key,sound in sounds.items():cdo.set_editor_property(key,sound)
 assert unreal.EditorAssetLibrary.save_loaded_asset(bp,False),path
cls=unreal.load_asset(component).generated_class()
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
actors=unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()
restored=0
for actor in actors:
 comp=actor.get_component_by_class(cls)
 if comp:
  comp.modify()
  for key,sound in sounds.items():
   if not comp.get_editor_property(key):comp.set_editor_property(key,sound)
  restored+=1
if restored:assert unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False)
report['level_components']=restored
report['world']=world.get_path_name()
report['animation_tracks']=0
for row in json.loads(read('audio-contact-notifies-result.json')):
 asset=unreal.load_asset(row['animation'])
 track='GameplayFootContacts'
 if track not in map(str,unreal.AnimationLibrary.get_animation_notify_track_names(asset)):
  unreal.AnimationLibrary.add_animation_notify_track(asset,track)
  for time,_ in row['contacts']:
   assert unreal.AnimationLibrary.add_animation_notify_event(asset,track,time,notify)
  assert unreal.EditorAssetLibrary.save_loaded_asset(asset,False)
 report['animation_tracks']+=1
(R/'restore-removed-audio-result.json').write_text(json.dumps(report,indent=2))
