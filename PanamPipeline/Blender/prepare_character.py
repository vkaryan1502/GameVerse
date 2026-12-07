import bpy, json, pathlib
from mathutils import Vector
BASE=pathlib.Path(__file__).resolve().parents[1]
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=str(BASE/'Input/panam.glb'))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
report={'blender':bpy.app.version_string,'meshes':[]}
for o in meshes:
    pts=[o.matrix_world@v.co for v in o.data.vertices]
    lo=[min(p[i] for p in pts) for i in range(3)]; hi=[max(p[i] for p in pts) for i in range(3)]
    report['meshes'].append({'name':o.name,'vertices':len(pts),'bounds':[lo,hi],'uv_layers':len(o.data.uv_layers),'materials':[m.name for m in o.data.materials]})
print(json.dumps(report,indent=2)); (BASE/'Output/inspection.json').write_text(json.dumps(report,indent=2))
bpy.ops.wm.save_as_mainfile(filepath=str(BASE/'Output/prepared.blend'))
pts=[o.matrix_world@v.co for o in meshes for v in o.data.vertices]
lo=Vector([min(p[i] for p in pts) for i in range(3)]); hi=Vector([max(p[i] for p in pts) for i in range(3)])
center=(lo+hi)/2; size=max(hi-lo)
def preview(name,direction):
    bpy.ops.object.camera_add(location=center+Vector(direction)*size*2)
    cam=bpy.context.object; cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=size*1.15
    scene=bpy.context.scene;scene.camera=cam;scene.render.engine='BLENDER_WORKBENCH';scene.display.shading.light='STUDIO';scene.display.shading.color_type='MATERIAL'
    scene.render.resolution_x=1100;scene.render.resolution_y=1100;scene.render.resolution_percentage=100;scene.render.filepath=str(BASE/('Output/'+name+'.png'));bpy.ops.render.render(write_still=True)
preview('front',(0,-1,0));preview('side',(1,0,0))
