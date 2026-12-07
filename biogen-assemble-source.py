import bpy
from pathlib import Path

root=Path('C:/Users/vk285/Documents/New folder/BiogenSource')
names=['desktop_monitor','reception_counter','turnstile','keyboard','mouse','card_reader',
       'office_chair','phone','dome_camera','wall_display','access_gate','server_rack',
       'drawer_cabinet','wall_clock','calathea_orbifolia_01']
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
    if name=='calathea_orbifolia_01':
        meshes=[min(meshes,key=lambda o:o.name)]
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
