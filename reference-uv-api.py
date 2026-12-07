import unreal,json
r={'uv_methods':[n for n in dir(unreal.GeometryScript_UVs) if 'uv' in n],'copy':unreal.GeometryScript_AssetUtils.copy_mesh_from_static_mesh.__doc__,'queries':[n for n in dir(unreal) if 'GeometryScript' in n and 'Query' in n]}
open('C:/Users/vk285/Documents/New folder/reference-uv-api.json','w').write(json.dumps(r,indent=2))
