import bpy
from pathlib import Path
from mathutils import Vector
root=Path('C:/Users/vk285/Documents/New folder/BiogenSource')
for key in ['industrial_portal','reception_counter','desktop_monitor','wall_display']:
 bpy.ops.wm.read_factory_settings(use_empty=True)
 bpy.ops.import_scene.gltf(filepath=str(root/key/(key+'_assembled.glb')))
 bpy.context.view_layer.update()
 deps=bpy.context.evaluated_depsgraph_get()
 if key=='industrial_portal':
  for x in [-0.56,0,0.56]:
   for z in [0.18,0.9,1.55]:
    hit=bpy.context.scene.ray_cast(deps,Vector((x,-4,z)),Vector((0,1,0)),distance=8)
    print('AUDIT portal',x,z,hit[0],list(hit[1]))
 if key=='reception_counter':
  for x in [-.92,-.42,0,.37,.72,.92]:
   for y in [-.33,-.2,0,.22,.33]:
    hit=bpy.context.scene.ray_cast(deps,Vector((x,y,3)),Vector((0,0,-1)),distance=3)
    print('AUDIT counter',x,y,round(hit[1].z,3) if hit[0] else 'none')
 if key in ['desktop_monitor','wall_display']:
  mesh=next(o for o in bpy.context.scene.objects if o.type=='MESH')
  for mat in mesh.data.materials:
   if 'screen' in mat.name.lower() or 'display glass' in mat.name.lower():
    index=list(mesh.data.materials).index(mat)
    for face in list(p for p in mesh.data.polygons if p.material_index==index)[:3]:
     print('AUDIT screen',key,list(face.normal))
