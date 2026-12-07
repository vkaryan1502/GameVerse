import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
P='/Game/Blueprints/BP_ShadowEscapeGameInstance.BP_ShadowEscapeGameInstance'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':P};out={}
 for name in ['ApplyAudioSettings','StartMenuMusic','StartGameplayMusic','StopMusic']:
  g=c('add_function_graph',{'blueprint':bp,'graph_name':name});out[name]=g
 c('compile_blueprint',{'blueprint':bp})
 c('write_graph_dsl',{'graph':out['ApplyAudioSettings'],'code':'''(fn ApplyAudioSettings ()
 (Audio|SetBaseSoundMix :InSoundMix "/Game/Audio/SM_GameVolumes.SM_GameVolumes")
 (Audio|SetSoundMixClassOverride :InSoundMixModifier "/Game/Audio/SM_GameVolumes.SM_GameVolumes" :InSoundClass "/Game/Audio/SC_Music.SC_Music" :Volume (* (Variables|Default|GetMasterVolume) (Variables|Default|GetMusicVolume)) :Pitch 1.0 :FadeInTime 0.2 :bApplyToChildren true)
 (Audio|SetSoundMixClassOverride :InSoundMixModifier "/Game/Audio/SM_GameVolumes.SM_GameVolumes" :InSoundClass "/Game/Audio/SC_SFX.SC_SFX" :Volume (* (Variables|Default|GetMasterVolume) (Variables|Default|GetSFXVolume)) :Pitch 1.0 :FadeInTime 0.2 :bApplyToChildren true))'''})
 c('write_graph_dsl',{'graph':out['StopMusic'],'code':'''(fn StopMusic () (Utilities|IsValid (Variables|Default|GetMusicComponent) (:"Is Valid" (Audio|Components|Audio|FadeOut :self (Variables|Default|GetMusicComponent) :FadeOutDuration 0.5 :FadeVolumeLevel 0.0))))'''})
 for mode in ['Menu','Gameplay']:
  name='Start'+mode+'Music'
  code='''(fn NAME ()
 (CallFunction|ApplyAudioSettings)
 (if (Math|Name|NotEqual(Name) (Variables|Default|GetMusicMode) "MODE")
 (CallFunction|StopMusic)
 (Variables|Default|SetMusicMode "MODE")
 (bind music (Audio|SpawnSound2D :Sound (Variables|Default|GetMODESound) :VolumeMultiplier 0.0 :bPersistAcrossLevelTransition true :bAutoDestroy true))
 (Variables|Default|SetMusicComponent music)
 (Audio|Components|Audio|FadeIn :self music :FadeInDuration 1.0 :FadeVolumeLevel 1.0)))'''.replace('NAME',name).replace('GetMODESound','Get'+mode+'Music').replace('MODE',mode)
  c('write_graph_dsl',{'graph':out[name],'code':code})
 return {'graphs':out}
