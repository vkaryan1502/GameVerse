import json
A=json.load(open('prop-repair-before.json'));P=json.load(open('prop-upgrade-plan.json'))['plans'];F=[c for a in A if a['label'].startswith('Floor_') for c in a['components']];B={a['label']:a for a in A}
for p in P:
 if p['model'] not in ['SchoolChair_01','tool_cart','old_bed_frame','steel_frame_shelves_01','portable_generator','Barrel_01','Barrel_02','utility_box_01','metal_office_desk']:continue
 label=p['key']+('_Interactive' if p['kind']=='storage' else '_PH');a=B.get(label)
 if not a:continue
 x,y,z=a['position'];fl=[f['max'][2] for f in F if f['min'][0]<x<f['max'][0] and f['min'][1]<y<f['max'][1]]
 if fl:
  floor=max(fl);bottom=min(c['min'][2] for c in a['components'] if c['name'] in ['StaticMeshComponent0','DoorFrame'])
  if abs(bottom-floor)>4:print(label,'bottom',round(bottom,2),'floor',floor)
