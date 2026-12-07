import unreal as u, pathlib, json, traceback, shutil
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
content=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content')
backup=r/'PistolSelection_Backup'
backup.mkdir(exist_ok=True)
player='Blueprints/Characters/BP_Player'
pistol='Blueprints/Weapons/BP_Pistol'
anim='Animations/ABP_Player'
context='Input/IMC_Default'
out={}
def path(p):
 return '/Game/'+p+'.'+p.split('/')[-1]
def graph(p,n):
 return u.load_object(None,path(p)+':'+n)
def pin(node,name,output=False):
 i=B._get_node_info(node)
 return next(p for p in (i.output_pins if output else i.input_pins) if p.name==name)
def link(a,b):
 B.connect_pins(a.pin_id,b.pin_id)

try:
 for p in [player,pistol,anim,context]:
  dest=backup/(p.replace('/','_')+'.uasset')
  if not dest.exists():shutil.copy2(content/(p+'.uasset'),dest)
 bp={p:u.load_asset(path(p)) for p in [player,pistol,anim,context]}
 toggle=graph(pistol,'TogglePlayerPistol') or B.add_function_graph(bp[pistol],'TogglePlayerPistol')
 B.write_graph_dsl(toggle,'''(fn TogglePlayerPistol ()
  (bind player (Utilities|Casting|CastToBP_Player (Variables|Default|GetWeaponOwner))
   (:then
    (if (not (Class|BPPlayer|CanPerformGameplay :self player)) (return))
    (if (Class|BPPlayer|GetIsInventoryOpen :self player) (return))
    (if (or (Variables|Default|GetIsReloading) (Variables|Default|GetIsFiring)) (return))
    (if (Variables|Default|GetIsEquipped)
     (Variables|Default|SetIsEquipped false)
     (Rendering|SetActorHiddenInGame :bNewHidden true)
     (else
      (Variables|Default|SetIsEquipped true)
      (Rendering|SetActorHiddenInGame :bNewHidden false)))
    (CallFunction|RefreshWeaponHUD))
   (:CastFailed)))''')
 B.compile_blueprint(bp[pistol],True)
 select=graph(player,'ToggleOwnedPistol') or B.add_function_graph(bp[player],'ToggleOwnedPistol')
 B.write_graph_dsl(select,'''(fn ToggleOwnedPistol ()
  (bind pistol (Variables|Default|GetEquippedPistol))
  (Utilities|IsValid pistol (:"Is Valid" (Class|BPPistol|TogglePlayerPistol :self pistol)) (:"Is Not Valid")))''')
 pose=graph(anim,'UpdatePistolPose')
 pawn=next(t for t in B.find_node_types(pose,'TryGetPawnOwner',[]) if t.endswith('|TryGetPawnOwner'))
 B.write_graph_dsl(pose,'''(fn UpdatePistolPose ()
  (Variables|Default|SetPistolPoseAlpha 0.0)
  (bind owner ('''+pawn+'''))
  (bind player (Utilities|Casting|CastToBP_Player owner)
   (:then
    (if (Class|BPPlayer|GetIsDead :self player) (return))
    (bind pistol (Class|BPPlayer|GetEquippedPistol :self player))
    (Utilities|IsValid pistol (:"Is Valid"
     (if (Class|BPPistol|GetIsEquipped :self pistol) (Variables|Default|SetPistolPoseAlpha 1.0)))
     (:"Is Not Valid")))
   (:CastFailed)))''')
 B.compile_blueprint(bp[anim],True)
 imc=bp[context]
 data=imc.get_editor_property('default_key_mappings')
 mappings=list(data.get_editor_property('mappings'))
 action_path='/Game/Input/Actions/IA_SelectPistol'
 action=u.load_asset(action_path) if u.EditorAssetLibrary.does_asset_exist(action_path) else None
 if not action:
  factory=u.DataAssetFactory()
  factory.set_editor_property('data_asset_class',u.InputAction)
  action=u.AssetToolsHelpers.get_asset_tools().create_asset('IA_SelectPistol','/Game/Input/Actions',u.InputAction,factory)
 action.set_editor_property('value_type',u.InputActionValueType.BOOLEAN)
 assert not any(str(m.key.get_editor_property('key_name'))=='One' and m.action!=action for m in mappings)
 if not any(m.action==action and str(m.key.get_editor_property('key_name'))=='One' for m in mappings):
  key=u.Key()
  key.set_editor_property('key_name','One')
  mapping=u.EnhancedActionKeyMapping()
  mapping.set_editor_property('action',action)
  mapping.set_editor_property('key',key)
  data.set_editor_property('mappings',mappings+[mapping])
  imc.set_editor_property('default_key_mappings',data)
 B.compile_blueprint(bp[player],True)
 event_graph=graph(player,'EventGraph')
 action_type='Input|EnhancedActionEvents|IA_SelectPistol'
 event=next((n for n in B.find_nodes(event_graph) if B._get_node_info(n).type_id==action_type),None)
 if not event:
  event=B.create_node(event_graph,action_type,u.IntPoint(0,4950))
 started=pin(event,'Started',True)
 if not started.connected_pins:
  call=u.BlueprintGraphEditor.get_graph_editor(event_graph).add_call_function_node(path(player)+'_C:ToggleOwnedPistol')
  call.set_node_pos(u.IntPoint(380,4950))
  link(started,pin(call,'execute'))
  assert pin(call,'execute').connected_pins
 B.compile_blueprint(bp[player],True)
 out['status']={p:str(bp[p].get_editor_property('status')) for p in [player,pistol,anim]}
 for a in [action,imc,bp[pistol],bp[player],bp[anim]]:
  assert u.EditorAssetLibrary.save_loaded_asset(a,False),a.get_path_name()
 out['saved']=True
except:out['error']=traceback.format_exc()
(r/'pistol-selection-result.json').write_text(json.dumps(out,indent=2))




