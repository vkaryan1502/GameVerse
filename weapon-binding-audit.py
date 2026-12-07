import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r={'input_nodes':[]};g=unreal.load_object(None,'/Game/Blueprints/Characters/BP_Player.BP_Player:EventGraph')
for n in BT.find_nodes(g):
 i=BT._get_node_info(n)
 if 'IA_FirePistol' in i.type_id or 'IA_ReloadPistol' in i.type_id:r['input_nodes'].append({'type':i.type_id,'outputs':{p.name:len(p.connected_pins) for p in i.output_pins}})
c=unreal.load_asset('/Game/Input/IMC_Default');r['mappings']=[{'action':str(m.get_editor_property('action').get_path_name()),'key':str(m.get_editor_property('key'))} for m in c.get_editor_property('default_key_mappings').get_editor_property('mappings')];pathlib.Path('C:/Users/vk285/Documents/New folder/weapon-binding-audit.json').write_text(json.dumps(r,indent=2))
