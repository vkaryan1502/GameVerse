import unreal,json
r={}
for cls,method in [('GeometryScript_Primitives','append_box'),('GeometryScript_NewAssetUtils','create_new_static_mesh_asset_from_mesh'),('EditorActorSubsystem','spawn_actor_from_class')]:
 c=getattr(unreal,cls,None);r[cls+'.'+method]=bool(c and hasattr(c,method))
open('C:/Users/vk285/Documents/New folder/phase1-supported-modeling-api.json','w').write(json.dumps(r,indent=2))
