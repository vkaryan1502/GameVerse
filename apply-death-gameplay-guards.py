import unreal,json,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
report={}
def guard(path,fn):
 g=unreal.load_object(None,path)
 if not g:return 'missing graph'
 entry=next((n for n in BT.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry'),None)
 if not entry:return 'not a function'
 info=BT._get_node_info(entry);out=next(p for p in info.output_pins if p.type_id=='Exec');targets=list(out.connected_pins)
 if not targets:return 'empty'
 first=BT._get_node_info(targets[0].node)
 if fn.split(':')[-1].lower() in first.type_id.lower():return 'already guarded'
 editor=unreal.BlueprintGraphEditor.get_graph_editor(g)
 node=editor.add_call_function_node(fn);node.set_node_pos(unreal.IntPoint(info.position.x+200,info.position.y-180))
 branch=BT.create_node(g,'Utilities|FlowControl|Branch',unreal.IntPoint(info.position.x+400,info.position.y))
 ni=BT._get_node_info(node);bi=BT._get_node_info(branch)
 ne=next(p for p in ni.input_pins if p.type_id=='Exec');no=next(p for p in ni.output_pins if p.type_id=='Exec');val=next(p for p in ni.output_pins if p.type_id!='Exec')
 be=next(p for p in bi.input_pins if p.type_id=='Exec');condition=next(p for p in bi.input_pins if p.name=='Condition');yes=next(p for p in bi.output_pins if p.name=='then')
 for t in targets:BT.break_pins(out.pin_id,t)
 BT.connect_pins(out.pin_id,ne.pin_id);BT.connect_pins(no.pin_id,be.pin_id);BT.connect_pins(val.pin_id,condition.pin_id)
 for t in targets:BT.connect_pins(yes.pin_id,t)
 return 'guarded existing entry; retained all original nodes'
try:
 p='/Game/Blueprints/Characters/BP_Player.BP_Player'
 i='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'
 for f in ['Move','Aim','StartSprint','StartCrouch','StopCrouch','Interact','UpdateInteractionPrompt','ToggleInventory','ShowInventory','ToggleFlashlight','RechargeFlashlight','Heal','ReportFootstepNoise','CompleteGameplay']:
  report[f]=guard(p+':'+f,p+'_C:CanPerformGameplay')
 for f in ['UseItem','CanUseItem','AddItemQuantity','AddKeycard']:
  report['inventory '+f]=guard(i+':'+f,i+'_C:CanOwnerAct')
 for bp in [p,i]:
  asset=unreal.load_asset(bp);BT.compile_blueprint(asset);report[bp]=str(asset.get_editor_property('status'))
 cdo=unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Items/BP_Ammo.BP_Ammo_C'))
 d=json.loads(OT.get_properties(cdo,['ItemData']))['ItemData'];report['previous_ammo_default']=d
 d['quantity']=5;d['canStack']=True;OT.set_properties(cdo,json.dumps({'ItemData':d}));report['ammo_default']=json.loads(OT.get_properties(cdo,['ItemData']))
except Exception:report['error']=traceback.format_exc()
open(ROOT+'death-gameplay-guards-result.json','w').write(json.dumps(report,indent=2))
