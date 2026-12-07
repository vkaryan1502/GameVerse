import unreal as u,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol';g=u.load_object(None,p+':FireFromPlayer');r={'fire':str(B.read_graph_dsl(g))}
open('C:/Users/vk285/Documents/New folder/aim-dot-inspect.json','w').write(json.dumps(r,indent=2))
