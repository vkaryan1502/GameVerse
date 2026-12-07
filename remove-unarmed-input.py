import unreal as u,pathlib,json,traceback,shutil
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
p='/Game/Blueprints/Characters/BP_Player.BP_Player'
out={}
try:
 src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/Characters/BP_Player.uasset')
 dest=r/'BP_Player_before_unarmed_input_removal.uasset'
 if not dest.exists():shutil.copy2(src,dest)
 bp=u.load_asset(p)
 g=u.load_object(None,p+':FireEquippedPistol')
 removed=[]
 for n in list(B.find_nodes(g)):
  i=B._get_node_info(n)
  if i.type_id.endswith('|TryCloseCombat'):
   removed.append(n.get_name())
   B.delete_node(n)
 assert removed
 assert any(B._get_node_info(n).type_id.endswith('|FireFromPlayer') and any(x.connected_pins for x in B._get_node_info(n).input_pins if x.type_id=='Exec') for n in B.find_nodes(g))
 e=u.load_object(None,p+':Interact')
 assert any(B._get_node_info(n).type_id.endswith('|TryCloseCombat') for n in B.find_nodes(e))
 B.compile_blueprint(bp,True)
 assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
 out.update(saved=True,removed_calls=len(removed),pistol_and_takedown_paths_present=True)
except:out['error']=traceback.format_exc()
(r/'remove-unarmed-input-result.json').write_text(json.dumps(out,indent=2))
