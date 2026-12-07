import unreal as u,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r={};P='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol';U='/Game/Blueprints/Characters/BP_Player.BP_Player'
for n in ['Reload','RefreshWeaponHUD']:
 r[n]=str(B.read_graph_dsl(u.load_object(None,P+':'+n)))
r['player_vars']=str(B.list_variables(u.load_asset(U)));r['pistol_vars']=str(B.list_variables(u.load_asset(P)))
g=u.load_object(None,U+':EventGraph')
for q in ['G','AimPistol','ClearTimerbyFunctionName']:
 if q!='G':r[q]=str(B.find_node_types(g,q,[]))
for t in ['Input|KeyboardEvents|G','Transformation|DetachFromActor']:
 try:r[t]=str(B.get_node_type_pins(g,t))
 except Exception as e:r[t]=str(e)
open('C:/Users/vk285/Documents/New folder/pistol-drop-details.json','w').write(json.dumps(r,indent=2))
