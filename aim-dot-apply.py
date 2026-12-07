import unreal as u,json,pathlib,shutil
from editor_toolset.toolsets.blueprint import BlueprintTools as B
R=pathlib.Path('C:/Users/vk285/Documents/New folder');P='/Game/Blueprints/Weapons/BP_Pistol';H='/Game/UI/WBP_GameplayHUD';bps={p:u.load_asset(p) for p in [P,H]}
for p,b in bps.items():u.EditorAssetLibrary.save_loaded_asset(b,False);shutil.copy2('C:/Users/vk285/Documents/Shadow_Escape/Content/'+p[6:]+'.uasset',R/(p.split('/')[-1]+'_before_aim_dot.uasset'))
def graph(p,n):return u.load_object(None,p+'.'+p.split('/')[-1]+':'+n)
def fn(p,n,dsl):
 g=graph(p,n) or B.add_function_graph(bps[p],n);B.write_graph_dsl(g,dsl);return g
fn(P,'GetPlayerShotOrigin','''(fn GetPlayerShotOrigin () (return (Camera|GetCameraLocation :self (Game|GetPlayerCameraManager :PlayerIndex 0))))''')
fn(P,'GetPlayerShotDirection','''(fn GetPlayerShotDirection () (return (Math|Vector|GetForwardVector (Camera|GetCameraRotation :self (Game|GetPlayerCameraManager :PlayerIndex 0)))))''')
B.compile_blueprint(bps[P],True)
fn(P,'FireFromPlayer','''(fn FireFromPlayer ()
 (bind player (Utilities|Casting|CastToBP_Player (Variables|Default|GetWeaponOwner)) (:then
 (return (CallFunction|TryFire :AimOrigin (CallFunction|GetPlayerShotOrigin) :AimDirection (CallFunction|GetPlayerShotDirection)))) (:CastFailed (return false))))''')
fn(P,'GetPlayerShotTarget','''(fn GetPlayerShotTarget ()
 (bind origin (CallFunction|GetPlayerShotOrigin))
 (bind direction (CallFunction|GetPlayerShotDirection))
 (bind ignored (Utilities|Array|MakeArray (Variables|Default|GetWeaponOwner)))
 (bind end (+ origin (* direction (Variables|Default|GetMaximumRange))))
 (bind (cameraHit cameraBlocked) (Collision|LineTraceByChannel :Start origin :End end :TraceChannel "TraceTypeQuery1" :bTraceComplex true :ActorsToIgnore ignored :DrawDebugType "None" :bIgnoreSelf true))
 (bind (b0 b1 t d l aimPoint n inorm pm target comp bone hb item elem face ts te) (Collision|BreakHitResult cameraHit))
 (bind aim (select cameraBlocked aimPoint end))
 (bind muzzle (Math|Transform|TransformLocation :T (Transformation|GetActorTransform) :Location (Variables|Default|GetMuzzleOffset)))
 (bind (hit blocked) (Collision|LineTraceByChannel :Start muzzle :End (+ aim (* direction 5.0)) :TraceChannel "TraceTypeQuery1" :bTraceComplex true :ActorsToIgnore ignored :DrawDebugType "None" :bIgnoreSelf true))
 (bind (mb0 mb1 mt md ml mi mn minorm mpm hitActor mc mb mhb mitem melem mface mts mte) (Collision|BreakHitResult hit))
 (return (select blocked mi aim)))''')
B.compile_blueprint(bps[P],True)
for n in ['AimDotSlot','AimDotOutlineSlot']:
 if n not in [str(x) for x in B.list_variables(bps[H])]:B.add_object_variable(bps[H],n,u.CanvasPanelSlot)
B.compile_blueprint(bps[H],True)
g=graph(H,'BuildCenterDot')
def info(n):return B._get_node_info(n)
def pin(n,d,name=None):
 ps=info(n).input_pins if d=='in' else info(n).output_pins
 return next(p for p in ps if p.name==name) if name else next(p for p in ps if p.type_id=='Exec')
# Retain the two existing widgets and store their Canvas slots for runtime projection.
for n in list(B.find_nodes(g)):
 if info(n).type_id.endswith('|SetZOrder'):
  z=pin(n,'in','InZOrder');val=B.get_pin_value(z.pin_id);name='AimDotOutlineSlot' if str(val)=='40' else 'AimDotSlot'
  setter=B.create_node(g,'Variables|Default|Set'+name,u.IntPoint(info(n).position.x+200,info(n).position.y));B.connect_pins(pin(n,'in','self').connected_pins[0],pin(setter,'in',name).pin_id)
  ep=pin(n,'out');old=list(ep.connected_pins)
  for q in old:B.break_pins(ep.pin_id,q);B.connect_pins(pin(setter,'out').pin_id,q)
  B.connect_pins(ep.pin_id,pin(setter,'in').pin_id)
B.compile_blueprint(bps[H],True)
fn(H,'UpdateAimDot','''(fn UpdateAimDot ()
 (bind player (Variables|Default|GetPlayerReference))
 (Utilities|IsValid player (:"Is Valid"
 (bind pistol (Class|BPPlayer|GetEquippedPistol :self player))
 (Utilities|IsValid pistol (:"Is Valid"
 (if (not (Class|BPPistol|GetIsEquipped :self pistol)) (return))
 (bind point (Class|BPPistol|GetPlayerShotTarget :self pistol))
 (bind (screen projected) (Viewport|ProjectWorldLocationtoWidgetPosition :PlayerController (Game|GetPlayerController :PlayerIndex 0) :WorldLocation point :bPlayerViewportRelative true))
 (if projected
 (Layout|CanvasSlot|SetAnchors :self (Variables|Default|GetAimDotSlot) :InAnchors (Utilities|Struct|MakeAnchors (Math|Vector2D|MakeVector2D 0.0 0.0) (Math|Vector2D|MakeVector2D 0.0 0.0)))
 (Layout|CanvasSlot|SetAnchors :self (Variables|Default|GetAimDotOutlineSlot) :InAnchors (Utilities|Struct|MakeAnchors (Math|Vector2D|MakeVector2D 0.0 0.0) (Math|Vector2D|MakeVector2D 0.0 0.0)))
 (Layout|CanvasSlot|SetPosition :self (Variables|Default|GetAimDotSlot) :InPosition screen)
 (Layout|CanvasSlot|SetPosition :self (Variables|Default|GetAimDotOutlineSlot) :InPosition screen))) (:"Is Not Valid"))) (:"Is Not Valid")))''')
B.compile_blueprint(bps[H],True)
g=graph(H,'EventGraph');tick=next(n for n in B.find_nodes(g) if info(n).type_id.endswith('|EventTick'));ep=pin(tick,'out');old=list(ep.connected_pins);call=B.create_node(g,'CallFunction|UpdateAimDot',u.IntPoint(info(tick).position.x+250,info(tick).position.y-150))
for q in old:B.break_pins(ep.pin_id,q);B.connect_pins(pin(call,'out').pin_id,q)
B.connect_pins(ep.pin_id,pin(call,'in').pin_id)
r={}
for p,b in bps.items():B.compile_blueprint(b,True);r[p]={'saved':u.EditorAssetLibrary.save_loaded_asset(b,False),'status':str(b.get_editor_property('status'))}
for p,n in [(P,'GetPlayerShotDirection'),(P,'GetPlayerShotTarget'),(H,'UpdateAimDot')]:r[n]=str(B.read_graph_dsl(graph(p,n)))
(R/'aim-dot-result.json').write_text(json.dumps(r,indent=2));u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_begin_play()
