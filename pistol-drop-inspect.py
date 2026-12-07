import unreal as u,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r={}
for p,names in [('/Game/Blueprints/Weapons/BP_Pistol',['StopFiring','CompleteReload','EventGraph','EnableWorldPistolPhysics']),('/Game/Blueprints/Characters/BP_Player',['EventGraph','ReloadEquippedPistol','FireEquippedPistol'])]:
 for n in names:
  g=u.load_object(None,p+'.'+p.split('/')[-1]+':'+n)
  if g:r[p+':'+n]=str(B.read_graph_dsl(g))
g=u.load_object(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol:EventGraph')
for q in ['DetachFromActor','ClearandInvalidateTimer','AddImpulse','GetActorForwardVector']:r[q]=str(B.find_node_types(g,q,[]))
ctx=u.load_asset('/Game/Input/IMC_Default');r['keys']=[str(m.key.get_editor_property('key_name'))+':'+str(m.action) for m in ctx.get_editor_property('default_key_mappings').get_editor_property('mappings')]
open('C:/Users/vk285/Documents/New folder/pistol-drop-inspect.json','w').write(json.dumps(r,indent=2))
