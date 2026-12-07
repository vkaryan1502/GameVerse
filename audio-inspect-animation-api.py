import unreal,json
R='C:/Users/vk285/Documents/New folder/'
out={}
for name in ['get_bone_pose_for_time','get_bone_poses_for_time','add_animation_notify_event','add_animation_notify_track','get_animation_notify_events','get_animation_notify_track_names']:
 f=getattr(unreal.AnimationLibrary,name,None);out[name]=str(f.__doc__) if f else None
player=unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Characters/BP_Player.BP_Player_C'))
out['mesh']=str(player.mesh.skeletal_mesh_asset);out['anim_class']=str(player.mesh.anim_class)
out['animations']=[str(x.package_name) for x in unreal.AssetRegistryHelpers.get_asset_registry().get_assets_by_class(unreal.TopLevelAssetPath('/Script/Engine','AnimSequence'),True) if any(s in str(x.package_name).lower() for s in ['walk','run','sprint','crouch'])]
open(R+'audio-animation-api.json','w').write(json.dumps(out,indent=2))
