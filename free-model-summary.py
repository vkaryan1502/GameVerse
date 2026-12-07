import json
for a in json.load(open('free-model-inspection.json')):
 print(a['id'])
 if 'error' in a:print(a['error']);continue
 for o in a['objects']:
  if o['type']=='ARMATURE' or a['id'] in ['utility_box_01','old_military_crate','medical_box','metal_tool_chest']:print(o)
 print('meshes',len([o for o in a['objects'] if o['type']=='MESH']),'images',a['images'][:2])
