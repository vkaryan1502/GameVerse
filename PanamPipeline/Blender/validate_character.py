import bpy, math, json, pathlib
from mathutils import Vector
BASE=pathlib.Path(__file__).resolve().parents[1]
rig=bpy.data.objects['Panam_Rig']; meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
valid={b.name for b in rig.data.bones if b.use_deform}
report={'bones':len(rig.data.bones),'meshes':[],'pose_tests':[],'limitations':['No facial or individual finger rig.','Automatic weights need visual review at extreme poses.','No gameplay animation, IK retargeter, or character blueprint configured.']}
for o in meshes:
    missing=bad=0
    for v in o.data.vertices:
        weights=[g.weight for g in v.groups if o.vertex_groups[g.group].name in valid]
        missing+=not bool(weights);bad+=any(not math.isfinite(w) or w<0 or w>1 for w in weights) or abs(sum(weights)-1)>1e-4
    assert not missing and not bad,(o.name,missing,bad)
    assert any(m.type=='ARMATURE' and m.object==rig for m in o.modifiers)
    assert o.matrix_world==rig.matrix_world
    report['meshes'].append({'name':o.name,'vertices':len(o.data.vertices),'unweighted':missing,'invalid_weights':bad,'uv_layers':len(o.data.uv_layers),'material_slots':len(o.data.materials)})
assert len([b for b in rig.data.bones if b.parent is None])==1
pts=[v.co for o in meshes for v in o.data.vertices]; center=Vector((0,0,.85))
bpy.ops.object.camera_add(location=(0,-5,.85));cam=bpy.context.object;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=2.2
scene=bpy.context.scene;scene.camera=cam;scene.render.engine='BLENDER_WORKBENCH';scene.display.shading.light='STUDIO';scene.display.shading.color_type='MATERIAL';scene.render.resolution_x=1000;scene.render.resolution_y=1000;scene.render.resolution_percentage=100
tests=[('arms',{'upperarm_l':(-.55,0,0),'upperarm_r':(-.55,0,0)}),('elbows',{'lowerarm_l':(.8,0,0),'lowerarm_r':(-.8,0,0)}),('knees',{'calf_l':(.8,0,0),'calf_r':(.8,0,0)}),('hips',{'thigh_l':(-.55,0,0),'thigh_r':(.3,0,0)}),('head',{'head':(0,.5,0)})]
for label,rotations in tests:
    for b in rig.pose.bones:b.rotation_mode='XYZ';b.rotation_euler=(0,0,0)
    for n,r in rotations.items():rig.pose.bones[n].rotation_euler=r
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get();maxmove=0
    for o in meshes:
        ev=o.evaluated_get(dg); mesh=ev.to_mesh()
        for a,b in zip(o.data.vertices,mesh.vertices):
            assert all(math.isfinite(x) for x in b.co)
            maxmove=max(maxmove,(a.co-b.co).length)
        ev.to_mesh_clear()
    assert .001<maxmove<2, (label,maxmove)
    report['pose_tests'].append({'test':label,'max_displacement_m':maxmove,'finite_geometry':True})
    scene.render.filepath=str(BASE/('Output/pose_'+label+'.png'));bpy.ops.render.render(write_still=True)
for b in rig.pose.bones:b.rotation_euler=(0,0,0)
bpy.context.view_layer.update()
bpy.data.objects.remove(cam,do_unlink=True)
report['structural_validation']='PASS';report['visual_review']='PENDING'
(BASE/'Output/rig_validation_report.json').write_text(json.dumps(report,indent=2))
bpy.ops.wm.save_as_mainfile(filepath=str(BASE/'Output/rigged.blend'))
