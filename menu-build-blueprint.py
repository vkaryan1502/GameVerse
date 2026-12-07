import unreal,json,traceback
import toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets import blueprint_dsl
R='C:/Users/vk285/Documents/New folder/';P='/Game/UI/WBP_MainMenu.WBP_MainMenu';bp=unreal.load_asset(P);pending=[];out={}
def create(graph,kind,pos):
 if kind=='SliderBindValue':return BT.create_node(graph,'WidgetEvent|BindEventtoOnValueChanged',pos,unreal.Slider.static_class())
 if kind=='SliderSetValue':
  node=unreal.BlueprintGraphEditor.get_graph_editor(graph).add_call_function_node('/Script/UMG.Slider:SetValue');node.set_node_pos(pos);return node
 if kind.startswith('Handler|'):
  node=BT.create_node(graph,'EventDispatchers|CreateEvent',pos);pending.append((node,kind.split('|')[1]));return node
 return BT.create_node(graph,kind,pos)
def write(name,code):
 graph=unreal.load_object(None,P+':'+name)
 with toolset_registry.tool_raising_exceptions():
  blueprint_dsl.Transpiler(graph,create,BT.connect_pins,BT._get_node_info,BT.set_pin_value,lambda g:BT.find_nodes(g),delete_node_fn=BT.delete_node,find_node_types_fn=lambda f:BT.find_node_types(graph,f)).transpile(code)
  for node,function in pending:
   ni=BT._get_node_info(node);candidates=[]
   for other in BT.find_nodes(graph):
    if other.get_class().get_name()=='K2Node_AddDelegate':
     oi=BT._get_node_info(other);p=next((p for p in oi.input_pins if p.name=='Delegate' and not p.connected_pins),None)
     if p:candidates.append((abs(oi.position.x-ni.position.x)+abs(oi.position.y-ni.position.y)*100,p))
   p=min(candidates,key=lambda v:v[0])[1];BT.connect_pins(next(p.pin_id for p in ni.output_pins if p.name=='OutputDelegate'),p.pin_id);BT.set_create_event_function(node,function)
  pending.clear();BT.compile_blueprint(bp);out[name]='compiled'
def get(n):return '(Variables|Default|Get'+n+')'
def vis(n,state):return '(Widget|SetVisibility :self '+get(n)+' :InVisibility "'+state+'")'
try:
 existing_build=unreal.load_object(None,P+':BuildMenu')
 if existing_build:
  for node in BT.find_nodes(existing_build):
   if node.get_class().get_name() not in ['K2Node_FunctionEntry','K2Node_FunctionResult']:BT.delete_node(node)
 unreal.BlueprintEditorLibrary.compile_blueprint(bp)
 variables=BT.list_variables(bp)
 buttons={'PlayButton':'PlayRun','ResumeButton':'ResumeRun','RestartButton':'PlayRun','SettingsButton':'ShowSettings','CreditsButton':'ShowCredits','MainMenuButton':'ReturnMain','QuitButton':'QuitApplication','BackButton':'HideSettings'}
 for n in buttons:
  if n not in variables:BT.add_object_variable(bp,n,unreal.Button.static_class())
 for n,cls in [('SettingsPanel',unreal.VerticalBox),('DetailsText',unreal.TextBlock),('MasterSlider',unreal.Slider),('MusicSlider',unreal.Slider),('SFXSlider',unreal.Slider)]:
  if n not in variables:BT.add_object_variable(bp,n,cls.static_class())
 for n,t in [('MenuBuilt','bool'),('IsPauseMenu','bool'),('GameplayLevel','name'),('MenuLevel','name')]:
  if n not in variables:BT.add_variable(bp,n,t)
 names=list(set(buttons.values()))+['BuildMenu','ConfigureMenu','SetMasterVolume','SetMusicVolume','SetSFXVolume','CycleMasterVolume','CycleMusicVolume','CycleSFXVolume']
 for n in names:
  g=BT.add_function_graph(bp,n)
  if n.startswith('Set') and not BT.find_nodes(g,title='Value'): 
   # Created only on the initial build; graph parameter is stable across retries.
   entry=BT.read_graph_dsl(g)
   if '(Value)' not in entry:BT.add_function_param(g,'Value','float',True)
 BT.compile_blueprint(bp)
 base='(bind controller (Game|GetPlayerController 0)) (Game|SetGamePaused :bPaused false) (Class|PlayerController|SetShowMouseCursor :self controller :bShowMouseCursor false) (Input|SetInputModeGameOnly :PlayerController controller) (Widget|RemoveFromParent :self self)'
 write('PlayRun','(fn PlayRun () '+base+' (Game|OpenLevel(byName) :LevelName '+get('GameplayLevel')+'))')
 write('ResumeRun','(fn ResumeRun () '+base+')')
 write('ReturnMain','(fn ReturnMain () '+base+' (Game|OpenLevel(byName) :LevelName '+get('MenuLevel')+'))')
 write('QuitApplication','(fn QuitApplication () (Game|QuitGame :SpecificPlayer (Game|GetPlayerController 0) :QuitPreference "Quit" :bIgnorePlatformRestrictions false))')
 write('ShowSettings','(fn ShowSettings () '+vis('SettingsPanel','Visible')+vis('BackButton','Visible')+' (Widget|SetText(Text) :self '+get('DetailsText')+' :InText "AUDIO SETTINGS") )')
 write('HideSettings','(fn HideSettings () '+vis('SettingsPanel','Collapsed')+vis('BackButton','Collapsed')+' (Widget|SetText(Text) :self '+get('DetailsText')+' :InText ""))')
 write('ShowCredits','(fn ShowCredits () '+vis('SettingsPanel','Collapsed')+vis('BackButton','Visible')+' (Widget|SetText(Text) :self '+get('DetailsText')+' :InText "SHADOW ESCAPE\nSound effects: Kenney (CC0)\nDeep Humidity: TinyWorlds (CC0)\nEnvironment assets: Poly Haven (CC0)\nBuilt with Unreal Engine"))')
 for category in ['Master','Music','SFX']:
  write('Cycle'+category+'Volume','(fn Cycle'+category+'Volume () (bind manager (Utilities|Casting|CastToBP_ShadowEscapeGameInstance (Game|GetGameInstance))) (bind current (Class|BPShadowEscapeGameInstance|Get'+category+'Volume manager)) (Class|BPShadowEscapeGameInstance|Set'+category+'Volume :self manager :'+category+'Volume (select (>= current 0.99) 0.0 (+ current 0.25))) (Class|BPShadowEscapeGameInstance|ApplyAudioSettings :self manager) (CallFunction|ConfigureMenu))')
  write('Set'+category+'Volume','(fn Set'+category+'Volume (Value) (bind manager (Utilities|Casting|CastToBP_ShadowEscapeGameInstance (Game|GetGameInstance))) (Class|BPShadowEscapeGameInstance|Set'+category+'Volume :self manager :'+category+'Volume (Math|Float|Clamp(Float) Value 0.0 1.0)) (Class|BPShadowEscapeGameInstance|ApplyAudioSettings :self manager))')
 write('ConfigureMenu','''(fn ConfigureMenu ()
 (bind manager (Utilities|Casting|CastToBP_ShadowEscapeGameInstance (Game|GetGameInstance)))
 (SliderSetValue :self (Variables|Default|GetMasterSlider) :InValue (Class|BPShadowEscapeGameInstance|GetMasterVolume manager))
 (SliderSetValue :self (Variables|Default|GetMusicSlider) :InValue (Class|BPShadowEscapeGameInstance|GetMusicVolume manager))
 (SliderSetValue :self (Variables|Default|GetSFXSlider) :InValue (Class|BPShadowEscapeGameInstance|GetSFXVolume manager))
 (if (Variables|Default|GetIsPauseMenu)
  (Widget|SetVisibility :self (Variables|Default|GetPlayButton) :InVisibility "Collapsed")
  (else
   (Widget|SetVisibility :self (Variables|Default|GetResumeButton) :InVisibility "Collapsed")
   (Widget|SetVisibility :self (Variables|Default|GetMainMenuButton) :InVisibility "Collapsed")
   (Class|BPShadowEscapeGameInstance|StartMenuMusic :self manager)))
 (CallFunction|HideSettings))''')
 code=['(fn BuildMenu () (if '+get('MenuBuilt')+' (return))','(bind root (Variables|WBP_MainMenu|GetCanvasPanel_2)) (Widget|Panel|ClearChildren :self root)',
 '(bind backdrop (Game|ConstructObjectfromClass :Class "/Script/UMG.Border" :self self)) (Appearance|SetBrushColor :self backdrop :InBrushColor (Utilities|Struct|MakeLinearColor :R 0.008 :G 0.012 :B 0.018 :A 0.98))',
 '(bind bslot (CanvasPanel|AddChildtoCanvas :self root :Content backdrop)) (Layout|CanvasSlot|SetAnchors :self bslot :InAnchors (Utilities|Struct|MakeAnchors :Minimum (Math|Vector2D|MakeVector2D 0 0) :Maximum (Math|Vector2D|MakeVector2D 1 1))) (Layout|CanvasSlot|SetOffsets :self bslot :InOffset (Utilities|Struct|MakeMargin 0 0 0 0))',
 '(bind canvas (Game|ConstructObjectfromClass :Class "/Script/UMG.CanvasPanel" :self self)) (bind panel (CanvasPanel|AddChildtoCanvas :self root :Content canvas)) (Layout|CanvasSlot|SetAnchors :self panel :InAnchors (Utilities|Struct|MakeAnchors :Minimum (Math|Vector2D|MakeVector2D 0.5 0.5) :Maximum (Math|Vector2D|MakeVector2D 0.5 0.5))) (Layout|CanvasSlot|SetAlignment :self panel :InAlignment (Math|Vector2D|MakeVector2D 0.5 0.5)) (Layout|CanvasSlot|SetSize :self panel :InSize (Math|Vector2D|MakeVector2D 940 680))']
 def place(var,x,y,w,h):return '(bind '+var+'Slot (CanvasPanel|AddChildtoCanvas :self canvas :Content '+var+')) (Layout|CanvasSlot|SetPosition :self '+var+'Slot :InPosition (Math|Vector2D|MakeVector2D '+str(x)+' '+str(y)+')) (Layout|CanvasSlot|SetSize :self '+var+'Slot :InSize (Math|Vector2D|MakeVector2D '+str(w)+' '+str(h)+'))'
 def label(var,text,size):return '(bind '+var+' (Game|ConstructObjectfromClass :Class "/Script/UMG.TextBlock" :self self)) (Widget|SetText(Text) :self '+var+' :InText '+json.dumps(text)+') (Appearance|SetFontSize :self '+var+' :DisplayFontSize '+str(size)+')'
 code +=[label('title','SHADOW ESCAPE',48),place('title',30,30,880,70),label('sub','UNDERGROUND RESEARCH FACILITY',18),place('sub',32,108,880,40)]
 for i,(name,handler) in enumerate(buttons.items()):
  text={'PlayButton':'PLAY','ResumeButton':'RESUME','RestartButton':'RESTART / NEW RUN','SettingsButton':'SETTINGS','CreditsButton':'CREDITS','MainMenuButton':'MAIN MENU','QuitButton':'QUIT','BackButton':'BACK'}[name]
  code +=['(bind '+name+' (Game|ConstructObjectfromClass :Class "/Script/UMG.Button" :self self)) (Variables|Default|Set'+name+' '+name+')',label(name+'Label',text,21),'(Widget|Panel|SetContent :self '+name+' :Content '+name+'Label)',place(name,30,170+i*55,340,46),'(Button|Event|BindEventtoOnClicked :self '+name+' :Delegate (Handler|'+handler+'))']
 code +=[label('details','',18),'(Variables|Default|SetDetailsText details)',place('details',425,170,480,190)]
 code +=['(bind settings (Game|ConstructObjectfromClass :Class "/Script/UMG.VerticalBox" :self self)) (Variables|Default|SetSettingsPanel settings)',place('settings',425,230,450,270)]
 for category in ['Master','Music','SFX']:
  code +=[label(category+'Label',category.upper()+' VOLUME',18),'(Widget|Panel|AddChild :self settings :Content '+category+'Label)', '(bind '+category+'Slider (Game|ConstructObjectfromClass :Class "/Script/UMG.Slider" :self self)) (Variables|Default|Set'+category+'Slider '+category+'Slider) (Widget|Panel|AddChild :self settings :Content '+category+'Slider) (bind '+category+'Adjust (Game|ConstructObjectfromClass :Class "/Script/UMG.Button" :self self)) (bind '+category+'AdjustLabel (Game|ConstructObjectfromClass :Class "/Script/UMG.TextBlock" :self self)) (Widget|SetText(Text) :self '+category+'AdjustLabel :InText "CHANGE VOLUME") (Widget|Panel|SetContent :self '+category+'Adjust :Content '+category+'AdjustLabel) (Widget|Panel|AddChild :self settings :Content '+category+'Adjust) (Button|Event|BindEventtoOnClicked :self '+category+'Adjust :Delegate (Handler|Cycle'+category+'Volume))']
 code+=['(Variables|Default|SetMenuBuilt true) (CallFunction|ConfigureMenu))']
 write('BuildMenu','\n'.join(code));write('EventGraph','(event EventConstruct (CallFunction|BuildMenu))')
 cdo=unreal.get_default_object(bp.generated_class());cdo.set_editor_property('GameplayLevel','Underground_city_lvl');cdo.set_editor_property('MenuLevel','LVL_MainMenu');unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
except Exception:out['error']=traceback.format_exc()
open(R+'menu-build-result.json','w').write(json.dumps(out,indent=2))




