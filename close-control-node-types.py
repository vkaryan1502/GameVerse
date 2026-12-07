import unreal as u,pathlib,json,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
p='/Game/Blueprints/Characters/BP_Player.BP_Player'
g=u.load_object(None,p+':TryCloseCombat')
o={k:list(B.find_node_types(g,k,[])) for k in ['GetControlRotation','GetForwardVector','SetActorRotation','GetHorizontalDotProductTo']}
(r/'close-control-node-types.json').write_text(json.dumps(o,indent=2))
