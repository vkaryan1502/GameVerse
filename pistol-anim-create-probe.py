import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={};g=unreal.load_object(None,'/Game/Animations/ABP_Player.ABP_Player:AnimGraph')
for name,q in [('ads','Pistol_Idle_ADS'),('layer','Layeredblendperbone'),('arms','Slot')]:
 ts=BT.find_node_types(g,q,[])
 t=next(t for t in ts if ('Play' in t and 'additive' not in t)) if name=='ads' else ('Animation|Blends|Layeredblendperbone' if name=='layer' else next(t for t in ts if t.startswith('Animation|Montage|Slot')))
 n=BT.create_node(g,t,unreal.IntPoint(0,800));i=BT._get_node_info(n);r[name]={'path':n.get_path_name(),'type':i.type_id,'node':str(n.get_editor_property('node')),'pins':[{'name':p.name,'type':p.type_id} for p in list(i.input_pins)+list(i.output_pins)]}
for path in ['/Game/Animations/ABP_Player.ABP_Player:EventGraph','/Game/Animations/ABP_Guard.ABP_Guard:EventGraph']:
 r[path]=[{'path':n.get_path_name(),'type':BT._get_node_info(n).type_id} for n in BT.find_nodes(unreal.load_object(None,path)) if n.get_class().get_name()=='K2Node_Event']
pathlib.Path('C:/Users/vk285/Documents/New folder/pistol-anim-create-probe-result.json').write_text(json.dumps(r,indent=2))
