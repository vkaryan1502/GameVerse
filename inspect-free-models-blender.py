import bpy,json,pathlib,traceback
R=pathlib.Path('C:/Users/vk285/Documents/New folder/');manifest=json.load(open(R/'FreeAsset_Upgrade_Source/download-manifest.json'));out=[]
for item in manifest:
 try:
  bpy.ops.wm.open_mainfile(filepath=item['file'],load_ui=False,use_scripts=False)
  rec={'id':item['id'],'objects':[],'images':[]}
  for o in bpy.data.objects:
   if o.type not in ['MESH','ARMATURE']:continue
   d={'name':o.name,'type':o.type,'location':list(o.location),'dimensions':list(o.dimensions),'hide_render':o.hide_render}
   if o.type=='MESH':d.update(vertices=len(o.data.vertices),materials=[s.material.name if s.material else None for s in o.material_slots],vertex_groups=[g.name for g in o.vertex_groups],modifiers=[m.type for m in o.modifiers])
   if o.type=='ARMATURE':d['bones']=[b.name for b in o.data.bones]
   rec['objects'].append(d)
  rec['images']=[{'name':im.name,'path':im.filepath,'packed':bool(im.packed_file)} for im in bpy.data.images if im.source=='FILE'];out.append(rec)
 except Exception:out.append({'id':item['id'],'error':traceback.format_exc()})
json.dump(out,open(R/'free-model-inspection.json','w'),indent=2)
