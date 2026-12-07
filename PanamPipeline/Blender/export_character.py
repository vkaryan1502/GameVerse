import bpy, pathlib
BASE=pathlib.Path(__file__).resolve().parents[1]
out=BASE/'Output'
for im in bpy.data.images:
    if im.type=='IMAGE' and im.size[0]>0:
        im.filepath_raw=str(out/(im.name.split('.')[0]+'.png'));im.file_format='PNG';im.save()
bpy.ops.object.select_all(action='DESELECT')
for o in bpy.context.scene.objects:
    if o.type in {'MESH','ARMATURE'}:o.select_set(True)
bpy.context.view_layer.objects.active=bpy.data.objects['Panam_Rig']
bpy.ops.export_scene.fbx(filepath=str(out/'Panam_Rigged.fbx'),use_selection=True,object_types={'MESH','ARMATURE'},axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',add_leaf_bones=False,use_armature_deform_only=True,bake_anim=False,path_mode='COPY',embed_textures=True,mesh_smooth_type='FACE',use_mesh_modifiers=False)
