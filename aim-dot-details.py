import unreal as u,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r={};p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol';H='/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD'
for n in ['TryFire','PlayPistolShotFeedback']:r[n]=str(B.read_graph_dsl(u.load_object(None,p+':'+n)))
g=u.load_object(None,H+':BuildCenterDot')
for q in ['ProjectWorldLocationtoWidgetPosition','GetPlayerCameraManager','GetCameraLocation','GetCameraRotation','ProjectWorldtoScreen','SetBrush']:
 r[q]=str(B.find_node_types(g,q,[]))
open('C:/Users/vk285/Documents/New folder/aim-dot-details.json','w').write(json.dumps(r,indent=2))
