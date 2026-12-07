import unreal as u,json,shutil,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as B
R=pathlib.Path('C:/Users/vk285/Documents/New folder');P='/Game/Blueprints/Weapons/BP_Pistol';U='/Game/Blueprints/Characters/BP_Player';bps={p:u.load_asset(p) for p in [P,U]}
for p,b in bps.items():
 u.EditorAssetLibrary.save_loaded_asset(b,False);shutil.copy2('C:/Users/vk285/Documents/Shadow_Escape/Content/'+p[6:]+'.uasset',R/(p.split('/')[-1]+'_before_drop.uasset'))
def graph(p,n):return u.load_object(None,p+'.'+p.split('/')[-1]+':'+n)
def fn(p,n,dsl):
 g=graph(p,n) or B.add_function_graph(bps[p],n);B.write_graph_dsl(g,dsl);return g
fn(P,'DropFromPlayer','''(fn DropFromPlayer ()
 (bind player (Utilities|Casting|CastToBP_Player (Variables|Default|GetWeaponOwner))
 (:then
  (CallFunction|StopFiring)
  (Utilities|Time|ClearTimerbyFunctionName :Object self :FunctionName "CompleteReload")
  (Variables|Default|SetIsReloading false)
  (Transformation|DetachFromActor :LocationRule "KeepWorld" :RotationRule "KeepWorld" :ScaleRule "KeepWorld")
  (Rendering|SetActorHiddenInGame :bNewHidden false)
  (Transformation|SetActorLocation :NewLocation (+ (+ (Transformation|GetActorLocation :self player) (* (Transformation|GetActorForwardVector :self player) 100.0)) (Math|Vector|MakeVector 0.0 0.0 35.0)) :bSweep false :bTeleport true)
  (Variables|Default|SetIsEquipped false)
  (Variables|Default|SetIsCollected false)
  (Class|BPPlayer|SetIsPistolAiming :self player :IsPistolAiming false)
  (Class|BPPlayer|SetEquippedPistol :self player)
  (Actor|SetOwner :NewOwner "")
  (Variables|Default|SetWeaponOwner)
  (CallFunction|EnableWorldPistolPhysics)
  (CallFunction|RefreshWeaponHUD)) (:CastFailed)))''')
B.compile_blueprint(bps[P],True)
fn(U,'DropOwnedPistol','''(fn DropOwnedPistol ()
 (if (not (Class|BPPlayer|CanPerformGameplay :self self)) (return))
 (if (or (Variables|Default|GetIsInventoryOpen) (Variables|Default|GetIsReadingNote)) (return))
 (bind pistol (Variables|Default|GetEquippedPistol))
 (Utilities|IsValid pistol (:"Is Valid" (Class|BPPistol|DropFromPlayer :self pistol)) (:"Is Not Valid")))''')
B.compile_blueprint(bps[U],True)
g=graph(U,'EventGraph');event=next((n for n in B.find_nodes(g) if B._get_node_info(n).type_id=='Input|KeyboardEvents|G'),None) or B.create_node(g,'Input|KeyboardEvents|G',u.IntPoint(0,6500))
def pin(n,d,name):return next(p for p in (B._get_node_info(n).input_pins if d=='in' else B._get_node_info(n).output_pins) if p.name==name)
ep=pin(event,'out','Pressed')
if not ep.connected_pins:
 call=u.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node(U+'.BP_Player_C:DropOwnedPistol');call.set_node_pos(u.IntPoint(300,6500));B.connect_pins(ep.pin_id,pin(call,'in','execute').pin_id)
r={}
for p,b in bps.items():B.compile_blueprint(b,True);r[p]={'status':str(b.get_editor_property('status')),'saved':u.EditorAssetLibrary.save_loaded_asset(b,False)}
r['drop_graph']=str(B.read_graph_dsl(graph(P,'DropFromPlayer')));r['player_graph']=str(B.read_graph_dsl(graph(U,'DropOwnedPistol')))
(R/'pistol-drop-result.json').write_text(json.dumps(r,indent=2))
