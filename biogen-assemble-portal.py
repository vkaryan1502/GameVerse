import bpy
from pathlib import Path

root=Path('C:/Users/vk285/Documents/New folder/BiogenSource')
names=['industrial_portal','ventilation']
for name in names:
    src=root/name
    files=sorted(p for p in src.glob('*') if p.suffix in ('.glb','.gltf','.fbx') and not p.stem.endswith('_assembled'))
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
        for part in meshes: print('PORTAL',part.name,list(part.dimensions))
    for mesh in meshes:
        mesh.select_set(True)
    bpy.context.view_layer.objects.active=meshes[0]
    if len(meshes)>1:
        bpy.ops.object.join()
    asset=bpy.context.object
    asset.name=name
    print('MODEL',name,len(meshes),list(asset.dimensions),list(asset.location))
    bpy.ops.export_scene.gltf(filepath=str(src/(name+'_assembled.glb')),export_format='GLB',
                              use_selection=True,export_animations=False)

