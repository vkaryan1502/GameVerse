import bpy, pathlib, math, json, sys
from mathutils import Matrix, Vector
from mathutils.kdtree import KDTree
BASE=pathlib.Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(BASE/'Output/prepared.blend'))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
# Inspected source: +X front, Y left, Z up; 1 source unit tall.
M=Matrix.Rotation(-math.pi/2,4,'Z')
for o in meshes:
    old=o.matrix_world.copy(); o.parent=None; o.matrix_world=Matrix.Identity(4)
    for v in o.data.vertices:
        p=M@(old@v.co); p.z+=0.50000012; v.co=p*1.7
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.object.armature_add(); rig=bpy.context.object;rig.name='Panam_Rig';rig.data.name='Panam_Skeleton'
bpy.ops.object.mode_set(mode='EDIT');rig.data.edit_bones.remove(rig.data.edit_bones[0])
def bone(name,h,t,parent=None,deform=True):
    b=rig.data.edit_bones.new(name); b.head=Vector(h)*1.7;b.tail=Vector(t)*1.7;b.use_deform=deform
    if parent:b.parent=rig.data.edit_bones[parent]
bone('root',(0,0,0),(0,0,.07),deform=False)
bone('pelvis',(0,0,.50),(0,0,.57),'root')
bone('spine_01',(0,0,.57),(0,0,.65),'pelvis')
bone('spine_02',(0,0,.65),(0,0,.72),'spine_01')
bone('spine_03',(0,0,.72),(0,0,.80),'spine_02')
bone('neck_01',(0,0,.80),(0,0,.85),'spine_03')
bone('head',(0,0,.85),(0,0,.96),'neck_01')
for side,s in [('l',1),('r',-1)]:
    def B(n,h,t,p):bone(n+'_'+side,h,t,p if p in ['pelvis','spine_03'] else p+'_'+side)
    B('clavicle',(0,0,.79),(s*.105,0,.78),'spine_03')
    B('upperarm',(s*.105,0,.78),(s*.205,0,.775),'clavicle')
    B('lowerarm',(s*.205,0,.775),(s*.305,-.005,.775),'upperarm')
    B('hand',(s*.305,-.005,.775),(s*.369,-.005,.775),'lowerarm')
    B('thigh',(s*.065,0,.51),(s*.080,-.003,.29),'pelvis')
    B('calf',(s*.080,-.003,.29),(s*.095,.005,.065),'thigh')
    B('foot',(s*.095,.005,.065),(s*.095,-.065,.025),'calf')
    B('ball',(s*.095,-.065,.025),(s*.095,-.085,.025),'foot')
bpy.ops.object.mode_set(mode='OBJECT')
rig.show_in_front=True
# A separate proxy joins export chunks and welds boundaries. Original topology stays intact.
copies=[]
for o in meshes:
    c=o.copy();c.data=o.data.copy();bpy.context.collection.objects.link(c);copies.append(c)
bpy.ops.object.select_all(action='DESELECT')
for c in copies:c.select_set(True)
bpy.context.view_layer.objects.active=copies[0];bpy.ops.object.join();proxy=bpy.context.object;proxy.name='WeightProxy'
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.00005);bpy.ops.object.mode_set(mode='OBJECT')
print('PROXY VERTICES',len(proxy.data.vertices),flush=True)
proxy.data.remesh_voxel_size=.009
bpy.ops.object.voxel_remesh()
print('REMESH VERTICES',len(proxy.data.vertices),flush=True)
bpy.ops.object.select_all(action='DESELECT');proxy.select_set(True);rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
valid={b.name for b in rig.data.bones if b.use_deform}
missing=sum(not any(g.weight>1e-6 and proxy.vertex_groups[g.group].name in valid for g in v.groups) for v in proxy.data.vertices)
if missing:raise RuntimeError('Automatic weighting failed: %d proxy vertices unweighted'%missing)
tree=KDTree(len(proxy.data.vertices))
for v in proxy.data.vertices:tree.insert(v.co,v.index)
tree.balance()
for o in meshes:
    groups={n:o.vertex_groups.new(name=n) for n in sorted(valid)}
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    transfer=o.modifiers.new('Interpolated proxy weights','DATA_TRANSFER');transfer.object=proxy;transfer.use_vert_data=True;transfer.data_types_verts={'VGROUP_WEIGHTS'};transfer.vert_mapping='POLYINTERP_NEAREST';transfer.layers_vgroup_select_src='ALL';transfer.layers_vgroup_select_dst='NAME'
    bpy.ops.object.modifier_apply(modifier=transfer.name)
    bpy.ops.object.vertex_group_limit_total(limit=4)
    bpy.ops.object.vertex_group_normalize_all(lock_active=False)
    o.parent=rig;mod=o.modifiers.new('Panam Skin','ARMATURE');mod.object=rig
bpy.data.objects.remove(proxy,do_unlink=True)
bpy.context.scene.unit_settings.system='METRIC';bpy.context.scene.unit_settings.scale_length=1
bpy.ops.wm.save_as_mainfile(filepath=str(BASE/'Output/rigged.blend'))
sys.path.insert(0,str(BASE/'Blender'))
import validate_character
import export_character
