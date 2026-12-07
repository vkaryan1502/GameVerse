import unreal,json
r={'buffers':unreal.GeometryScriptSimpleMeshBuffers.__doc__,'append':unreal.GeometryScript_MeshBasicEdit.append_mesh_buffers.__doc__,'normal_classes':[n for n in dir(unreal) if 'GeometryScript' in n and 'Normal' in n]}
open('C:/Users/vk285/Documents/New folder/reference-cloth-api.json','w').write(json.dumps(r,indent=2))
