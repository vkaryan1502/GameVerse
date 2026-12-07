import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';rec=next(m for m in json.load(open(R+'free-model-export-manifest.json')) if m['id']=='utility_box_01');r={}
try:
 ui=unreal.FbxImportUI();ui.import_mesh=True;ui.import_materials=False;ui.import_textures=False;ui.mesh_type_to_import=unreal.FBXImportType.FBXIT_STATIC_MESH;ui.automated_import_should_detect_type=False;d=ui.static_mesh_import_data;d.combine_meshes=True;d.convert_scene=False;d.convert_scene_unit=True;d.auto_generate_collision=True;ui.static_mesh_import_data=d
 t=unreal.AssetImportTask();t.filename=rec['files']['full'];t.destination_path='/Game/Art/PolyHaven/utility_box_01';t.automated=True;t.save=True;t.options=ui;unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]);r['paths']=list(t.imported_object_paths);m=unreal.load_asset(r['paths'][0]);b=m.get_bounding_box();r['bounds']={'min':list(b.min.to_tuple()),'max':list(b.max.to_tuple())};r['slots']=[str(s.material_slot_name) for s in m.static_materials]
except Exception:r['error']=traceback.format_exc()
json.dump(r,open(R+'free-import-probe.json','w'),indent=2)
