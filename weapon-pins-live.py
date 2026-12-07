import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={}
for name in ['CanWeaponAct','GetReserveAmmo','TryFire']:
 g=unreal.load_object(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol:'+name);r[name]=[]
 for n in BT.find_nodes(g):
  i=BT._get_node_info(n);r[name].append({'type':i.type_id,'pins':[{'name':p.name,'type':p.type_id,'links':[str(q) for q in p.connected_pins],'id':str(p.pin_id)} for p in list(i.input_pins)+list(i.output_pins)]})
pathlib.Path('C:/Users/vk285/Documents/New folder/weapon-pins-live.json').write_text(json.dumps(r,indent=2))
