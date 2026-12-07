import bpy,json,pathlib,collections
R=pathlib.Path('C:/Users/vk285/Documents/New folder/');out={}
for id in ['steel_frame_shelves_01','tool_cart','old_bed_frame']:
 bpy.ops.wm.open_mainfile(filepath=str(R/'FreeAsset_Upgrade_Source'/id/(id+'.blend')),load_ui=False,use_scripts=False);os=[o for o in bpy.data.objects if o.type=='MESH' and not o.hide_render];z=collections.defaultdict(float);v=[]
 for o in os:
  for p in o.data.polygons:
   if p.normal.z>.95 and p.area>.001:z[round((o.matrix_world@p.center).z,3)]+=p.area
  for vv in o.data.vertices:
   q=o.matrix_world@vv.co
   if abs(q.x)<.3 and abs(q.y)<.5:v.append(q.z)
 out[id]={'planes':[(h,a) for h,a in sorted(z.items()) if a>.03],'central_median_z':sorted(v)[len(v)//2] if v else None}
json.dump(out,open(R/'free-platform-heights.json','w'),indent=2)
