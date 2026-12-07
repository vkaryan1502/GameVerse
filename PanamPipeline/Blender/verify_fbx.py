import bpy, pathlib,json
BASE=pathlib.Path(__file__).resolve().parents[1]
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.fbx(filepath=str(BASE/'Output/Panam_Rigged.fbx'))
rigs=[o for o in bpy.context.scene.objects if o.type=='ARMATURE']; meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
assert len(rigs)==1 and len(meshes)==9
assert len(rigs[0].data.bones)==23
missing=0
for o in meshes:
    assert len(o.data.uv_layers)==4
    assert any(m.type=='ARMATURE' and m.object==rigs[0] for m in o.modifiers)
    missing+=sum(not any(g.weight>0 for g in v.groups) for v in o.data.vertices)
assert missing==0
report={'status':'PASS','armatures':len(rigs),'bones':len(rigs[0].data.bones),'skinned_meshes':len(meshes),'unweighted':missing,'uv_channels_per_mesh':4}
(BASE/'Output/fbx_roundtrip_report.json').write_text(json.dumps(report,indent=2));print(report)
