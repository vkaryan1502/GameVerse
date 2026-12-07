import bpy,bmesh
from pathlib import Path

root=Path('C:/Users/vk285/Documents/New folder/BiogenSource')
names=['industrial_portal']
for name in names:
    src=root/name
    files=sorted(p for p in src.glob('*') if p.suffix in ('.glb','.gltf','.fbx') and p.stem==name)
    if not files:
        print('MISSING',name)
        continue
    bpy.ops.wm.read_factory_settings(use_empty=True)
    path=str(files[0])
    if path.endswith('.fbx'):
        bpy.ops.import_scene.fbx(filepath=path)
    else:
        bpy.ops.import_scene.gltf(filepath=path)
    bpy.ops.object.select_all(action='DESELECT')
    meshes=[obj for obj in bpy.context.scene.objects if obj.type=='MESH']
    if name=='industrial_portal':
        skip=('Floor covering','Interior lining','Roof','Seat moquette','grab poles')
        meshes=[obj for obj in meshes if not any(token.lower() in obj.name.lower() for token in skip)]
        for part in list(meshes):
            world=part.matrix_world.copy()
            bm=bmesh.new()
            bm.from_mesh(part.data)
            closed_side=[v for v in bm.verts if (world@v.co).y>.74]
            bmesh.ops.delete(bm,geom=closed_side,context='VERTS')
            bm.to_mesh(part.data)
            bm.free()
            if not len(part.data.polygons):
                meshes.remove(part)
    for mesh in meshes:
        mesh.select_set(True)
    bpy.context.view_layer.objects.active=meshes[0]
    if len(meshes)>1:
        bpy.ops.object.join()
    asset=bpy.context.object
    asset.name=name
    print('MODEL',name,len(meshes),list(asset.dimensions),list(asset.location))
    bpy.ops.export_scene.gltf(filepath=str(src/(name+'_open_side.glb')),export_format='GLB',
                              use_selection=True,export_animations=False)


