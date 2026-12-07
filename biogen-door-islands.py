import bpy
from pathlib import Path
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(Path('BiogenSource/industrial_portal/industrial_portal.glb').resolve()))
for o in bpy.context.scene.objects:
 if o.type!='MESH':continue
 verts=o.data.vertices; parents=list(range(len(verts)))
 def find(a):
  while a!=parents[a]:
   parents[a]=parents[parents[a]];a=parents[a]
  return a
 for e in o.data.edges:
  a,b=e.vertices;parents[find(a)]=find(b)
 islands={}
 for v in verts:islands.setdefault(find(v.index),[]).append(o.matrix_world@v.co)
 print(o.name)
 for vs in islands.values():
  if len(vs)<4:continue
  lo=[round(min(v[i] for v in vs),3) for i in range(3)]
  hi=[round(max(v[i] for v in vs),3) for i in range(3)]
  if hi[2]-lo[2]>.25 or (lo[0]<0 and hi[0]>0):print(len(vs),lo,hi)
