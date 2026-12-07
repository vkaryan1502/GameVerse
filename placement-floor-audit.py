import json,re
A=json.load(open('placement-after.json'));floors=[a for a in A if a['label'].startswith(('Floor_','Stair_'))]
for a in A:
 if not re.search(r'(Cabinet_Body|_Body$|_Pedestal_|_Chair|_Crate|Locker_Body)',a['label']):continue
 x,y,z=a['location'];lo=a['min'];hi=a['max'];x=(lo[0]+hi[0])/2;y=(lo[1]+hi[1])/2
 f=[b['max'][2] for b in floors if b['min'][0]<=x<=b['max'][0] and b['min'][1]<=y<=b['max'][1] and b['max'][2]<=lo[2]+2]
 if f and lo[2]-max(f)>3:print(a['label'],'gap',round(lo[2]-max(f),1))
