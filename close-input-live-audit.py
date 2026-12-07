import unreal as u,pathlib,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
o={}
for path in ['/Game/Blueprints/Characters/BP_Player.BP_Player','/Game/ThirdPerson/Blueprints/BP_ThirdPersonPlayerController.BP_ThirdPersonPlayerController']:
 g=u.load_object(None,path+':EventGraph')
 if not g:continue
 o[path]=[]
 for n in B.find_nodes(g):
  i=B._get_node_info(n)
  if any(s in i.type_id for s in ['IA_Interact','IA_FirePistol','Interact','FireEquippedPistol','MappingContext']):
   o[path].append([i.type_id,[(p.name,[B._get_node_info(q.node).type_id for q in p.connected_pins]) for p in i.output_pins]])
for path in ['/Game/Input/IMC_Default','/Game/Input/IMC_MouseLook']:
 a=u.load_asset(path)
 o[path]=[[m.action.get_name(),str(m.key.get_editor_property('key_name'))] for m in a.get_editor_property('default_key_mappings').get_editor_property('mappings')]
(r/'close-input-live-audit.json').write_text(json.dumps(o,indent=2))
