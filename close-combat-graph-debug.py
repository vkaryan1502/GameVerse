import unreal as u,pathlib,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
p='/Game/Blueprints/Characters/BP_Player.BP_Player'
o={}
for n in ['TryCloseCombat','Interact','FireEquippedPistol']:
 g=u.load_object(None,p+':'+n)
 o[n]=[{'n':x.get_name(),'type':i.type_id,'pins':[(z.name,[(q.node.get_name(),q.index_id) for q in z.connected_pins],B.get_pin_value(z.pin_id)) for z in i.input_pins]} for x in B.find_nodes(g) for i in [B._get_node_info(x)]]
(r/'close-combat-graph-debug.json').write_text(json.dumps(o,indent=2))
