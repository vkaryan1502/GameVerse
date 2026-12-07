import unreal,json
r={'bevel':unreal.GeometryScript_MeshModeling.apply_mesh_bevel.__doc__ if hasattr(unreal.GeometryScript_MeshModeling,'apply_mesh_bevel') else [n for n in dir(unreal.GeometryScript_MeshModeling) if 'bevel' in n],'box':unreal.GeometryScript_Primitives.append_box.__doc__,'options':unreal.GeometryScriptCreateNewStaticMeshAssetOptions.__doc__,'bevel_options':unreal.GeometryScriptMeshBevelOptions.__doc__}
open('C:/Users/vk285/Documents/New folder/reference-bevel-api.json','w').write(json.dumps(r,indent=2))
