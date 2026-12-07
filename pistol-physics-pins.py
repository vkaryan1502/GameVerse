import unreal as u,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol';g=u.load_object(None,p+':EventGraph')
r={}
for q in ['AttachComponent','AttachTo','GetWorldLocation','IsSimulatingPhysics','SetActorLocation']:
 r[q]=str(B.find_node_types(g,q,[]))
for t in ['Physics|SetSimulatePhysics','Collision|SetCollisionProfileName','Physics|SetMassOverrideinKg','Physics|SetUseCCD']:
 r[t]=str(B.get_node_type_pins(g,t))
open('C:/Users/vk285/Documents/New folder/pistol-physics-pins.json','w').write(json.dumps(r,indent=2))
