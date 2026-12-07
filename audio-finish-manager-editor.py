import unreal,json,traceback
import toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets import blueprint_dsl
R='C:/Users/vk285/Documents/New folder/'
P='/Game/Blueprints/BP_ShadowEscapeGameInstance.BP_ShadowEscapeGameInstance'
def create(graph,type_id,pos):
 aliases={'AudioFadeOut':'/Script/Engine.AudioComponent:FadeOut','AudioFadeIn':'/Script/Engine.AudioComponent:FadeIn'}
 if type_id in aliases:
  n=unreal.BlueprintGraphEditor.get_graph_editor(graph).add_call_function_node(aliases[type_id]);n.set_node_pos(pos);return n
 return BT.create_node(graph,type_id,pos)
def write(name,code):
 graph=unreal.load_object(None,P+':'+name)
 with toolset_registry.tool_raising_exceptions():
  blueprint_dsl.Transpiler(graph,create,BT.connect_pins,BT._get_node_info,BT.set_pin_value,lambda g:BT.find_nodes(g),delete_node_fn=BT.delete_node,find_node_types_fn=lambda f:BT.find_node_types(graph,f)).transpile(code)
  BT.compile_blueprint(graph.get_outer())
out={}
try:
 write('StopMusic','''(fn StopMusic () (Utilities|IsValid (Variables|Default|GetMusicComponent) (:"Is Valid" (AudioFadeOut :self (Variables|Default|GetMusicComponent) :FadeOutDuration 0.5 :FadeVolumeLevel 0.0))))''')
 for mode in ['Menu','Gameplay']:
  write('Start'+mode+'Music','''(fn StartMODEMusic ()
 (CallFunction|ApplyAudioSettings)
 (if (!= (Variables|Default|GetMusicMode) "MODE")
 (CallFunction|StopMusic)
 (Variables|Default|SetMusicMode "MODE")
 (bind music (Audio|SpawnSound2D :Sound (Variables|Default|GetMODEMusic) :VolumeMultiplier 0.0 :bPersistAcrossLevelTransition true :bAutoDestroy true))
 (Variables|Default|SetMusicComponent music)
 (AudioFadeIn :self music :FadeInDuration 1.0 :FadeVolumeLevel 1.0)))'''.replace('MODE',mode))
 bp=unreal.load_asset(P);cdo=unreal.get_default_object(bp.generated_class())
 for key,value in {'MasterVolume':1.0,'MusicVolume':0.35,'SFXVolume':0.8}.items():cdo.set_editor_property(key,value)
 for key in ['MenuMusic','GameplayMusic']:cdo.set_editor_property(key,unreal.load_asset('/Game/Audio/Music/DeepHumidity'))
 unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
 out={'status':str(bp.get_editor_property('status'))}
except Exception:out={'error':traceback.format_exc()}
open(R+'audio-finish-manager-result.json','w').write(json.dumps(out,indent=2))

