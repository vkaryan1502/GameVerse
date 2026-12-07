import unreal,json
out={}
for n in dir(unreal):
 if n.startswith('GeometryScript'):
  for m in dir(getattr(unreal,n)):
   if any(s in m for s in ['copy_mesh_from_static_mesh','create_new_static_mesh_asset_from_mesh']):out[n+'.'+m]=str(getattr(getattr(unreal,n),m).__doc__)
open('C:/Users/vk285/Documents/New folder/sketchfab-split-api.json','w').write(json.dumps(out,indent=2))
