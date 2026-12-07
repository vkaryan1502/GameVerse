import unreal,json,pathlib
BASE=pathlib.Path(__file__).resolve().parent
DEST='/Game/Characters/Panam_Rigged_20261026'
names=['SK_Panam','SK_Panam_Skeleton','SK_Panam_PhysicsAsset','M_Panam','T_Panam_BaseColor','T_Panam_MetalRough','T_Panam_Normal']
assets={n:unreal.load_asset(DEST+'/'+n) for n in names}
assert all(assets.values()),'Missing saved assets'
mesh=assets['SK_Panam'];assert isinstance(mesh,unreal.SkeletalMesh)
assert mesh.get_editor_property('skeleton')==assets['SK_Panam_Skeleton']
assert mesh.get_editor_property('physics_asset')==assets['SK_Panam_PhysicsAsset']
unreal.SystemLibrary.execute_console_command(None,'Editor.AsyncSkinnedAssetCompilationFinishAll')
slots=list(mesh.get_editor_property('materials'))
assert slots,'No material slots'
assert all(s.get_editor_property('material_interface')==assets['M_Panam'] for s in mesh.get_editor_property('materials'))
assert not assets['T_Panam_MetalRough'].get_editor_property('srgb')
assert assets['T_Panam_Normal'].get_editor_property('flip_green_channel')
comp=unreal.new_object(unreal.SkeletalMeshComponent)
comp.set_skeletal_mesh_asset(mesh)
bone_count=comp.get_num_bones();bones=[str(comp.get_bone_name(i)) for i in range(bone_count)]
assert 'pelvis' in bones and 'root' in bones and bone_count>=23
height=mesh.get_imported_bounds().box_extent.z*2
assert 165<height<175,height
report={'status':'PASS','verification':'Fresh UE process reloaded saved assets','destination':DEST,'assets':{n:o.get_path_name() for n,o in assets.items()},'bones':bones,'height_cm':height,'material_slots':len(slots),'material_assigned':True,'texture_data_settings_valid':True,'limitations':'No animation blueprint, IK retargeter, individual finger or facial rig. Physics bodies and gameplay collision need manual review.'}
(BASE/'Output/unreal_import_report.json').write_text(json.dumps(report,indent=2))
unreal.log('PANAM_RELOAD_VERIFIED '+json.dumps(report))
# Remove only the incomplete assets produced by the first attempt in this run.
partial='/Game/Characters/Panam_AutoRig_20261026'
expected={'SK_Panam','T_Panam_BaseColor','T_Panam_MetalRough','T_Panam_Normal'}
found=list(unreal.EditorAssetLibrary.list_assets(partial,recursive=True,include_folder=False))
if found:
    assert {p.split('/')[-1].split('.')[0] for p in found}==expected
    unreal.EditorAssetLibrary.delete_directory(partial)
    assert not list(unreal.EditorAssetLibrary.list_assets(partial,recursive=True,include_folder=False)), 'Partial assets remain'
