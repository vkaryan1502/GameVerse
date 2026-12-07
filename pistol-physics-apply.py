import unreal as u,json,shutil,pathlib,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as B
R=pathlib.Path('C:/Users/vk285/Documents/New folder');P='/Game/Blueprints/Weapons/BP_Pistol';bp=u.load_asset(P)
u.EditorAssetLibrary.save_loaded_asset(bp,False)
shutil.copy2('C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/Weapons/BP_Pistol.uasset',R/'BP_Pistol_before_physics.uasset')
def graph(n):return u.load_object(None,P+'.BP_Pistol:'+n)
def info(n):return B._get_node_info(n)
def pin(n,d,name=None):
 ps=info(n).input_pins if d=='in' else info(n).output_pins
 return next(p for p in ps if p.name==name) if name else next(p for p in ps if p.type_id=='Exec')
def func(n,dsl):
 g=graph(n) or B.add_function_graph(bp,n);B.write_graph_dsl(g,dsl);return g
func('EnableWorldPistolPhysics','''(fn EnableWorldPistolPhysics ()
 (if (Variables|Default|GetIsCollected) (return))
 (bind mesh (Variables|Default|GetItemMesh))
 (Collision|SetActorEnableCollision true)
 (Collision|SetCollisionProfileName :self mesh :InCollisionProfileName "PhysicsActor")
 (Collision|SetCollisionResponseToChannel :self mesh :Channel "ECC_Pawn" :NewResponse "ECR_Ignore")
 (Collision|SetCollisionResponseToChannel :self mesh :Channel "ECC_Camera" :NewResponse "ECR_Ignore")
 (Physics|SetEnableGravity :self mesh :bGravityEnabled true)
 (Physics|SetUseCCD :self mesh :InUseCCD true)
 (Physics|SetMassOverrideinKg :self mesh :MassInKg 0.9 :bOverrideMass true)
 (Physics|SetSimulatePhysics :self mesh :bSimulate true))''')
func('PreparePistolForEquip','''(fn PreparePistolForEquip ()
 (bind mesh (Variables|Default|GetItemMesh))
 (Physics|SetSimulatePhysics :self mesh :bSimulate false)
 (Collision|SetCollisionEnabled :self mesh :NewType "NoCollision")
 (Transformation|AttachComponentToComponent :self mesh :Parent (Variables|Transformation|GetRootComponent) :LocationRule "KeepRelative" :RotationRule "KeepRelative" :ScaleRule "KeepWorld" :bWeldSimulatedBodies false)
 (Transformation|SetRelativeLocation :self mesh :NewLocation (Math|Vector|MakeVector 0.0) :bSweep false :bTeleport true)
 (Transformation|SetRelativeRotation :self mesh :NewRotation (Math|Rotator|MakeRotator 0.0) :bSweep false :bTeleport true))''')
func('SyncWorldPistolPhysics','''(fn SyncWorldPistolPhysics ()
 (if (Variables|Default|GetIsCollected) (return))
 (bind mesh (Variables|Default|GetItemMesh))
 (if (Physics|IsSimulatingPhysics :self mesh)
  (Transformation|SetActorLocation :NewLocation (Transformation|GetWorldLocation :self mesh) :bSweep false :bTeleport true)))''')
B.compile_blueprint(bp)
def insert_before(g,target,helper):
 ep=pin(target,'in');old=list(ep.connected_pins)
 call=B.create_node(g,'CallFunction|'+helper,u.IntPoint(info(target).position.x-300,info(target).position.y-200))
 for q in old:B.break_pins(q,ep.pin_id);B.connect_pins(q,pin(call,'in').pin_id)
 B.connect_pins(pin(call,'out').pin_id,ep.pin_id)
for name in ['TryEquip','EquipGuard']:
 g=graph(name)
 for n in list(B.find_nodes(g)):
  if info(n).type_id.endswith('|AttachActorToComponent'):insert_before(g,n,'PreparePistolForEquip')
g=graph('EventGraph')
for event,helper in [('EventBeginPlay','EnableWorldPistolPhysics'),('EventTick','SyncWorldPistolPhysics')]:
 n=next(n for n in B.find_nodes(g) if info(n).type_id.split('|')[-1]==event)
 ep=pin(n,'out');old=list(ep.connected_pins);call=B.create_node(g,'CallFunction|'+helper,u.IntPoint(info(n).position.x+300,info(n).position.y))
 for q in old:B.break_pins(ep.pin_id,q);B.connect_pins(pin(call,'out').pin_id,q)
 B.connect_pins(ep.pin_id,pin(call,'in').pin_id)
result={'compile':str(B.compile_blueprint(bp,True)),'saved':u.EditorAssetLibrary.save_loaded_asset(bp,False)}
for n in ['EnableWorldPistolPhysics','PreparePistolForEquip','SyncWorldPistolPhysics']:result[n]=str(B.read_graph_dsl(graph(n)))
(R/'pistol-physics-result.json').write_text(json.dumps(result,indent=2))
