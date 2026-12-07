import unreal as u,pathlib,json,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
o={}
ar=u.AssetRegistryHelpers.get_asset_registry()
for a in ar.get_assets_by_path('/Game/Animations/Animations/Interactions/Takedowns',False):
 if 'AnimMontage' not in str(a.asset_class_path) or 'stand_B_' not in str(a.asset_name):continue
 obj=a.get_asset()
 try:
  m=obj.get_editor_property('data_model') if isinstance(obj,u.AnimSequence) else None
  tracks=m.get_bone_track_names() if hasattr(m,'get_bone_track_names') else []
  o[obj.get_name()]={'skeleton':str(obj.get_editor_property('skeleton')),'duration':obj.get_play_length(),'slots':str(obj.get_editor_property('slot_anim_tracks')) if isinstance(obj,u.AnimMontage) else '', 'tracks':len(tracks),'first':list(map(str,tracks[:8]))}
 except:o[obj.get_name()]={'error':traceback.format_exc()}
g=u.load_object(None,'/Game/Blueprints/Characters/BP_Player.BP_Player:FireEquippedPistol')
o['fire']=[(n.get_name(),B._get_node_info(n).type_id) for n in B.find_nodes(g)]
(r/'player-takedown-assets.json').write_text(json.dumps(o,indent=2))


