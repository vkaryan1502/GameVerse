import unreal as u,json,inspect
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r={};g=u.load_object(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol:EventGraph')
for q in ['SetSimulatePhysics','SetCollisionProfileName','SetEnableGravity','AttachToComponent','GetRootComponent','SetUseCCD','SetMassOverrideInKg','SetPhysicsLinearVelocity']:
 r[q]=B.find_node_types(g,q,[])
r['methods']=[x for x in dir(B) if 'node' in x or 'variable' in x]
open('C:/Users/vk285/Documents/New folder/pistol-physics-types.json','w').write(json.dumps(r,indent=2,default=str))
