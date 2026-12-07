import unreal,json,pathlib,shutil
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets.object import ObjectTools as OT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');backup=R/'PistolRevision_Backup';backup.mkdir(exist_ok=True);root=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content');out={}
for p in ['Blueprints/AI/AI_Character/BP_Guard','Blueprints/Weapons/BP_Pistol','Blueprints/Weapons/BP_GuardPistol','Blueprints/Items/BP_ItemBase','Animations/ABP_Player','Animations/ABP_Guard','Characters/Mannequins/Anims/Pistol/MM_Pistol_Fire_Montage']:
 dest=backup/(p.replace('/','_')+'.uasset')
 if not dest.exists():shutil.copy2(root/(p+'.uasset'),dest)
def info(n):return BT._get_node_info(n)
def pin(n,d,name=None):
 ps=info(n).input_pins if d=='in' else info(n).output_pins
 return next(p for p in ps if p.name==name) if name else next(p for p in ps if p.type_id=='Exec')
g=unreal.load_object(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard:PumpStealthAI');ns=BT.find_nodes(g);setter=next(n for n in ns if 'SetLastAIUpdateTime' in info(n).type_id);update=next(n for n in ns if info(n).type_id.endswith('|UpdateStealthAI'));incoming=list(pin(setter,'in').connected_pins)
if pin(update,'in').connected_pins[0].node==setter:
 BT.break_pins(pin(setter,'out').pin_id,pin(update,'in').pin_id)
 for p in incoming:BT.break_pins(p,pin(setter,'in').pin_id);BT.connect_pins(p,pin(update,'in').pin_id)
 BT.connect_pins(pin(update,'out').pin_id,pin(setter,'in').pin_id)
out['guard_timing']='UpdateStealthAI executes before recording LastAIUpdateTime'
guard=unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C'));OT.set_properties(guard,json.dumps({'UsePistol':True}));out['guard_default_pistol']=True
for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
 if a.get_class()==guard.get_class():OT.set_properties(a,json.dumps({'UsePistol':True}))
g=unreal.load_object(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol:UserConstructionScript')
for n in BT.find_nodes(g):
 i=info(n)
 if i.type_id.endswith('|SetStaticMesh'):BT.set_pin_value(pin(n,'in','NewMesh').pin_id,'/Game/SketchFab/9mm_pistol/StaticMeshes/9mm_pistol.9mm_pistol')
 if i.type_id.endswith('|SetRelativeScale3D'):
  v=pin(n,'in','NewScale3D').connected_pins[0].node
  for p in info(v).input_pins:BT.set_pin_value(p.pin_id,'0.09')
out['pistol_mesh']='9mm_pistol, scale 0.09 (21.6 cm long)'
g=unreal.load_object(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase:ConfigureWorldDrop')
for n in BT.find_nodes(g):
 if info(n).type_id.endswith('|SetStaticMesh'):
  p=pin(n,'in','NewMesh')
  if '/Engine/BasicShapes/Cube' in BT.get_pin_value(p.pin_id):
   BT.set_pin_value(p.pin_id,'/Game/SketchFab/9mm_ammo_box/StaticMeshes/9mm_ammo_box.9mm_ammo_box');scale=pin(n,'out').connected_pins[0].node;v=pin(scale,'in','NewScale3D').connected_pins[0].node
   for q in info(v).input_pins:BT.set_pin_value(q.pin_id,'1.0')
   out['ammo_mesh']='9mm_ammo_box, original 20 x 11.2 x 5.6 cm'
for p in ['/Game/Blueprints/Items/BP_ItemBase','/Game/Blueprints/Items/BP_Ammo','/Game/Blueprints/Weapons/BP_Pistol','/Game/Blueprints/Weapons/BP_GuardPistol','/Game/Blueprints/AI/AI_Character/BP_Guard']:BT.compile_blueprint(unreal.load_asset(p))
out['saved']=unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);(R/'pistol-revision-base-result.json').write_text(json.dumps(out,indent=2))

