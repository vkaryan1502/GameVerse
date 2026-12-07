import unreal as u,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'
out={}
for name in ['PlayPistolShotFeedback','PlayPistolReloadFeedback','ConsumeGuardRound','Reload']:
 g=u.load_object(None,p+':'+name)
 out[name]=[]
 for n in B.find_nodes(g):
  i=B._get_node_info(n)
  if any(s in i.type_id for s in ['PlaySound','SpawnEmitter','SetTimer','ReturnNode']):
   out[name].append([i.type_id,[(x.name,B.get_pin_value(x.pin_id),len(x.connected_pins)) for x in i.input_pins]])
(r/'pistol-feedback-pins.json').write_text(json.dumps(out,indent=2))
