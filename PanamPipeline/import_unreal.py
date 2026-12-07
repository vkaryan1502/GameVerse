import unreal, pathlib, json, traceback
BASE=pathlib.Path(__file__).resolve().parent
DEST='/Game/Characters/Panam_Rigged_20261026'
try:
    assert not unreal.EditorAssetLibrary.does_directory_exist(DEST),'Destination exists; refusing overwrite'
    unreal.SystemLibrary.execute_console_command(None,'Interchange.FeatureFlags.Import.FBX 0')
    ui=unreal.FbxImportUI()
    ui.set_editor_property('automated_import_should_detect_type',False)
    ui.set_editor_property('mesh_type_to_import',unreal.FBXImportType.FBXIT_SKELETAL_MESH)
    ui.set_editor_property('original_import_type',unreal.FBXImportType.FBXIT_SKELETAL_MESH)
    ui.set_editor_property('import_as_skeletal',True)
    ui.set_editor_property('import_mesh',True)
    ui.set_editor_property('skeleton',None)
    ui.set_editor_property('import_animations',False)
    ui.set_editor_property('import_materials',False)
    ui.set_editor_property('import_textures',False)
    ui.set_editor_property('create_physics_asset',True)
    data=ui.get_editor_property('skeletal_mesh_import_data')
    data.set_editor_property('import_uniform_scale',1.0)
    data.set_editor_property('convert_scene',True)
    data.set_editor_property('convert_scene_unit',True)
    data.set_editor_property('force_front_x_axis',False)
    data.set_editor_property('use_t0_as_ref_pose',False)
    data.set_editor_property('update_skeleton_reference_pose',False)
    data.set_editor_property('import_meshes_in_bone_hierarchy',True)
    data.set_editor_property('normal_import_method',unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS)
    t=unreal.AssetImportTask();t.filename=str(BASE/'Output/Panam_Rigged.fbx');t.destination_path=DEST;t.destination_name='SK_Panam';t.automated=True;t.replace_existing=False;t.save=True;t.options=ui
    tools=unreal.AssetToolsHelpers.get_asset_tools();tools.import_asset_tasks([t])
    objects=[unreal.load_asset(p) for p in t.imported_object_paths]
    sk=[o for o in objects if isinstance(o,unreal.SkeletalMesh)]
    assert sk,'No skeletal mesh imported: '+str(t.imported_object_paths)
    textures=[]
    for i,name in enumerate(['T_Panam_BaseColor','T_Panam_MetalRough','T_Panam_Normal']):
        tx=unreal.AssetImportTask();tx.filename=str(BASE/('Output/Image_%d.png'%i));tx.destination_path=DEST;tx.destination_name=name;tx.automated=True;tx.replace_existing=False;tx.save=True
        tools.import_asset_tasks([tx]);tex=unreal.load_asset(tx.imported_object_paths[0]);textures.append(tex)
        if i==1:tex.set_editor_property('srgb',False);tex.set_editor_property('compression_settings',unreal.TextureCompressionSettings.TC_MASKS)
        if i==2:tex.set_editor_property('srgb',False);tex.set_editor_property('compression_settings',unreal.TextureCompressionSettings.TC_NORMALMAP);tex.set_editor_property('flip_green_channel',True)
    mat=tools.create_asset('M_Panam',DEST,unreal.Material,unreal.MaterialFactoryNew())
    ml=unreal.MaterialEditingLibrary
    for i,tex in enumerate(textures):
        sample=ml.create_material_expression(mat,unreal.MaterialExpressionTextureSample,-500,i*250);sample.set_editor_property('texture',tex)
        if i==1:sample.set_editor_property('sampler_type',unreal.MaterialSamplerType.SAMPLERTYPE_MASKS)
        if i==2:sample.set_editor_property('sampler_type',unreal.MaterialSamplerType.SAMPLERTYPE_NORMAL)
        uv=ml.create_material_expression(mat,unreal.MaterialExpressionTextureCoordinate,-750,i*250);uv.set_editor_property('coordinate_index',i);ml.connect_material_expressions(uv,'',sample,'UVs')
        if i==0:ml.connect_material_property(sample,'RGB',unreal.MaterialProperty.MP_BASE_COLOR)
        if i==1:
            ml.connect_material_property(sample,'G',unreal.MaterialProperty.MP_ROUGHNESS);ml.connect_material_property(sample,'B',unreal.MaterialProperty.MP_METALLIC)
        if i==2:ml.connect_material_property(sample,'RGB',unreal.MaterialProperty.MP_NORMAL)
    ml.recompile_material(mat)
    for mesh in sk:
        unreal.SystemLibrary.execute_console_command(None,'Editor.AsyncSkinnedAssetCompilationFinishAll')
        slots=list(mesh.get_editor_property('materials'))
        for slot in slots:slot.set_editor_property('material_interface',mat)
        mesh.set_editor_property('materials',slots)
        assert mesh.get_editor_property('skeleton') is not None
    unreal.EditorAssetLibrary.save_directory(DEST,only_if_is_dirty=False,recursive=True)
    assets=list(unreal.EditorAssetLibrary.list_assets(DEST,recursive=True,include_folder=False))
    result={'status':'PASS','destination':DEST,'assets':assets,'skeletal_meshes':[m.get_path_name() for m in sk],'skeletons':[m.get_editor_property('skeleton').get_path_name() for m in sk]}
    (BASE/'Output/unreal_import_report.json').write_text(json.dumps(result,indent=2))
    unreal.log('PANAM_IMPORT_SUCCESS '+json.dumps(result))
except Exception:
    (BASE/'Output/unreal_import_error.txt').write_text(traceback.format_exc())
    unreal.log_error(traceback.format_exc())
    raise
