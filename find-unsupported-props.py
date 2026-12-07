import json,math
A=json.load(open('prop-repair-before.json'));C=[(a,c) for a in A for c in a['components'] if c['name']!='IndicatorMesh'];out=[]
for a,c in C:
 l=a['label'];lo,hi=c['min'],c['max'];d=[hi[i]-lo[i] for i in range(3)];x=(hi[0]+lo[0])/2;y=(hi[1]+lo[1])/2
 if not l.startswith('R') or not max(d)<190 or '_Ref_' in l or l.endswith(('_PH','_Interactive')) or any(s in l for s in ['Post','Pipe','Rail','Wall','Light','Vent','Supply','Flange','Clamp','Tray','Feed','Ceiling','Door','Ladder','Cable','Bunk','Sign','Indicator','Alarm','Wiring','Board','Pinned']):continue
 supports=[(o['max'][2],b['label']) for b,o in C if b!=a and o['min'][0]-2<=x<=o['max'][0]+2 and o['min'][1]-2<=y<=o['max'][1]+2 and o['max'][2]<=lo[2]+2]
 if supports:
  top,name=max(supports)
  if lo[2]-top>8:out.append((round(lo[2]-top,1),l,a['position'],name))
for row in out:print(row)
