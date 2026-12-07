import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets.object import ObjectTools as OT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={}
for path in ['/Game/Blueprints/Characters/BP_Player.BP_Player','/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard']:
 g=unreal.load_object(None,path+':UserConstructionScript');entry=next(n for n in BT.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry');ei=BT._get_node_info(entry);ep=next(p for p in ei.output_pins if p.type_id=='Exec');old=list(ep.connected_pins)
 if old and 'SetCollisionResponseToChannel' in BT._get_node_info(old[0].node).type_id:continue
 getter=BT.create_node(g,'Variables|Character|GetCapsuleComponent',unreal.IntPoint(-400,-200));setter=BT.create_node(g,'Collision|SetCollisionResponseToChannel',unreal.IntPoint(-200,-100));gi=BT._get_node_info(getter);si=BT._get_node_info(setter)
 def inp(name):return next(p for p in si.input_pins if p.name==name)
 BT.connect_pins(next(p for p in gi.output_pins if p.type_id!='Exec').pin_id,inp('self').pin_id);BT.set_pin_value(inp('Channel').pin_id,'ECC_Visibility');BT.set_pin_value(inp('NewResponse').pin_id,'ECR_Block')
 for t in old:BT.break_pins(ep.pin_id,t)
 BT.connect_pins(ep.pin_id,next(p for p in si.input_pins if p.type_id=='Exec').pin_id)
 for t in old:BT.connect_pins(next(p for p in si.output_pins if p.type_id=='Exec').pin_id,t)
 bp=unreal.load_asset(path);BT.compile_blueprint(bp);out[path]=str(bp.get_editor_property('status'))
child=unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Weapons/BP_GuardPistol.BP_GuardPistol_C'))
for k,v in {'AttachmentSocket':'WeaponSocket','AttachmentLocation':'(X=0,Y=0,Z=0)','AttachmentRotation':'(Pitch=0,Yaw=0,Roll=0)','MuzzleOffset':'(X=15,Y=0,Z=3)'}.items():OT.set_properties(child,json.dumps({k:v}))
out['guard_pistol_defaults']=json.loads(OT.get_properties(child,['AttachmentSocket','MuzzleOffset','InfiniteAmmo']))
out['timer_api']=[n for n in dir(unreal.SystemLibrary) if 'timer' in n.lower()]
out['saved']=unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);(R/'weapon-final-collision-defaults.json').write_text(json.dumps(out,indent=2))
