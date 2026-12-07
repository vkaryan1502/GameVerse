import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets.object import ObjectTools as OT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');r={}
for path in ['/Game/Animations/ABP_Player.ABP_Player:AnimGraph','/Game/Animations/ABP_Guard.ABP_Guard:AnimGraph','/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard:PumpStealthAI']:
 g=unreal.load_object(None,path);ns=[]
 for n in BT.find_nodes(g):
  i=BT._get_node_info(n);ns.append({'path':n.get_path_name(),'class':n.get_class().get_name(),'type':i.type_id,'properties':OT.get_properties(n,[]),'pins':[{'name':p.name,'type':p.type_id,'links':[{'node':q.node.get_path_name(),'index':q.index_id} for q in p.connected_pins]} for p in list(i.input_pins)+list(i.output_pins)]})
 r[path]=ns
for path in ['/Game/SketchFab/9mm_pistol/StaticMeshes/9mm_pistol','/Game/SketchFab/9mm_ammo_box/StaticMeshes/9mm_ammo_box','/Game/Characters/Mannequins/Anims/Pistol/MM_Pistol_Fire','/Game/Characters/Mannequins/Anims/Pistol/MM_Pistol_Fire_Montage','/Game/Characters/Mannequins/Anims/Pistol/MF_Pistol_Idle_ADS']:
 a=unreal.load_asset(path);r[path]={'properties':OT.get_properties(a,[])}
 if isinstance(a,unreal.StaticMesh):r[path]['bounds']=str(a.get_bounds())
(R/'pistol-revision-live-inspection.json').write_text(json.dumps(r,indent=2))
