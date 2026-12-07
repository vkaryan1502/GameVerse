import unreal as u,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'
r={}
for name in ['EventGraph','TryEquip','EquipGuard','UserConstructionScript','TogglePlayerPistol']:
 g=u.load_object(None,p+':'+name)
 try:r[name]=str(B.read_graph_dsl(g))
 except Exception as e:r[name]=str(e)
cd=u.get_default_object(u.load_class(None,p+'_C'))
r['components']=[{'name':c.get_name(),'class':c.get_class().get_name(),'sim':c.is_simulating_physics(),'profile':str(c.get_collision_profile_name())} for c in cd.get_components_by_class(u.PrimitiveComponent)]
open('C:/Users/vk285/Documents/New folder/pistol-physics-inspect.json','w').write(json.dumps(r,indent=2))
