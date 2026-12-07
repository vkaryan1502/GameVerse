import json
M=json.load(open('free-model-import-manifest.json'))
for id in ['utility_box_01','old_military_crate','medical_box','metal_office_desk','power_box_01']:
 m=next(m for m in M if m['id']==id);print(id,'pivot',m.get('pivot_cm'),'movingbounds',m['ue_bounds'].get('moving'))
