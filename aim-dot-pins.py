import unreal as u,json,inspect
from editor_toolset.toolsets.blueprint import BlueprintTools as B
H=u.load_object(None,'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD:BuildCenterDot');r={}
for t in ['Viewport|ProjectWorldLocationtoWidgetPosition','Camera|GetCameraLocation','Camera|GetCameraRotation']:
 i=B.get_node_type_pins(H,t);r[t]={'in':[(p.name,p.type_id) for p in i.input_pins],'out':[(p.name,p.type_id) for p in i.output_pins]}
r['add_object_variable']=str(B.add_object_variable.__doc__)
open('C:/Users/vk285/Documents/New folder/aim-dot-pins.json','w').write(json.dumps(r,indent=2))
