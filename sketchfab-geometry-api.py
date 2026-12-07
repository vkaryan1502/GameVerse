import unreal,json
out={}
for n in dir(unreal):
 if n.startswith('GeometryScript') and any(x in n for x in ['Material','MeshAsset','Selection','MeshBasic','MeshTransform']):
  cls=getattr(unreal,n);methods=[m for m in dir(cls) if any(k in m for k in ['material','static_mesh','selection','copy_mesh','translate','transform'])];out[n]={m:str(getattr(cls,m).__doc__) for m in methods}
open('C:/Users/vk285/Documents/New folder/sketchfab-geometry-api.json','w').write(json.dumps(out,indent=2))
