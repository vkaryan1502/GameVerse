import bpy,json,pathlib,math
R=pathlib.Path('C:/Users/vk285/Documents/New folder/');out=[]
for id in ['utility_box_01','medical_box','metal_tool_chest']:
 bpy.ops.wm.open_mainfile(filepath=str(R/'FreeAsset_Upgrade_Source'/id/(id+'.blend')),load_ui=False,use_scripts=False)
 for o in bpy.data.objects:
  if o.type=='MESH':out.append({'id':id,'name':o.name,'rot':list(o.rotation_euler),'parent':o.parent.name if o.parent else None,'dims':list(o.dimensions),'groups':[g.name for g in o.vertex_groups]})
json.dump(out,open(R/'storage-model-parts.json','w'),indent=2)
