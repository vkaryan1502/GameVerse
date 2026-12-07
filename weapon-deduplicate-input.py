import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
p='/Game/Blueprints/Characters/BP_Player.BP_Player';g=unreal.load_object(None,p+':EventGraph');r={}
for name in ['IA_FirePistol','IA_ReloadPistol']:
 ns=[n for n in BT.find_nodes(g) if name in BT._get_node_info(n).type_id];removed=[]
 for n in ns[1:]:
  i=BT._get_node_info(n)
  for pin in i.output_pins:
   if pin.type_id=='Exec':
    for target in list(pin.connected_pins):
     other=target.node
     if any(x in BT._get_node_info(other).type_id for x in ['FireEquippedPistol','ReloadEquippedPistol']):BT.delete_node(other)
  removed.append(n.get_path_name());BT.delete_node(n)
 r[name]={'before':len(ns),'removed':len(removed),'after':len([n for n in BT.find_nodes(g) if name in BT._get_node_info(n).type_id])}
BT.compile_blueprint(unreal.load_asset(p),True);r['saved']=unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);pathlib.Path('C:/Users/vk285/Documents/New folder/weapon-deduplicate-input-result.json').write_text(json.dumps(r,indent=2))
