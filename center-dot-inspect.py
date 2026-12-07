import unreal as u,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
p='/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD';r={}
for n in ['BuildHUD','EventGraph']:
 g=u.load_object(None,p+':'+n);r[n]=str(B.read_graph_dsl(g))
open('C:/Users/vk285/Documents/New folder/center-dot-inspect.json','w').write(json.dumps(r,indent=2))
