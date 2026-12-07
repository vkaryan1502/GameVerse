import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={};g=unreal.load_object(None,'/Game/Animations/ABP_Player.ABP_Player:AnimGraph')
for q in ['Layeredblendperbone','SequencePlayer','Slot','Pistol_Idle_ADS']:
 try:r[q]=str(BT.find_node_types(g,q,[]))
 except Exception as e:r[q]=str(e)
for n in [n for n in BT.find_nodes(g) if n.get_class().get_name()=='AnimGraphNode_Slot']:
 try:r['slotnode']=str(n.get_editor_property('node'))
 except Exception as e:r['sloterror']=str(e)
pathlib.Path('C:/Users/vk285/Documents/New folder/pistol-anim-node-types.json').write_text(json.dumps(r,indent=2))
