import json,math,re
R='C:/Users/vk285/Documents/New folder/'
aa=json.load(open(R+'placement-before.json'));by={a['label']:a for a in aa};walls=[a for a in aa if a['label'].startswith(('Wall_','Facility_Partition')) and a['max'][2]-a['min'][2]>150]
def bounds(names):
 a=[by[n] for n in names if by[n]['components']];return ([min(v['min'][i] for v in a) for i in range(3)],[max(v['max'][i] for v in a) for i in range(3)])
def candidate(names,axis,side,limit=200,tlimit=800):
 lo,hi=bounds(names);t=1-axis;back=lo[axis] if side>0 else hi[axis];faces={}
 for w in walls:
  if w['max'][axis]-w['min'][axis]>45:continue
  if w['min'][2]>lo[2]+1 or w['max'][2]<hi[2]-1:continue
  face=w['max'][axis] if side>0 else w['min'][axis]
  dn=face+side*.2-back
  if abs(dn)>limit:continue
  faces.setdefault(round(face,2),[]).append((w['min'][t],w['max'][t],w['label']))
 opts=[]
 for face,intervals in faces.items():
  merged=[]
  for l,h,n in sorted(intervals):
   if merged and l<=merged[-1][1]+.1:merged[-1][1]=max(h,merged[-1][1]);merged[-1][2].append(n)
   else:merged.append([l,h,[n]])
  for l,h,wn in merged:
   if h-l<hi[t]-lo[t]+4:continue
   dt=max(l+2-lo[t],min(0,h-2-hi[t]));dn=face+side*.2-back
   if abs(dt)>tlimit:continue
   delta=[0,0,0];delta[axis]=dn;delta[t]=dt;opts.append((math.hypot(dn,dt),delta,wn,face))
 return min(opts,key=lambda o:o[0]) if opts else None
plans=[];unresolved=[]
def add(key,names,axis,side,limit=200,tlimit=800):
 if not names:return
 c=candidate(names,axis,side,limit,tlimit)
 if c:plans.append({'group':key,'names':names,'delta':c[1],'wall':c[2],'face':c[3],'axis':axis,'side':side})
 else:unresolved.append(key)
for n,a in by.items():
 if re.search(r'_Ref_\d+_Vent_Frame$',n):
  pre=n[:-10];names=[k for k in by if k.startswith(pre) and ('Vent_' in k or k==pre+'Panel_Feed')];axis=0 if a['max'][0]-a['min'][0]<a['max'][1]-a['min'][1] else 1;add(n,names,axis,1)
 if re.search(r'_Ref_\d+_Caged_Sconce_[01]$',n):
  yaw=a['rotation'][1];axis=0 if abs(math.cos(math.radians(yaw)))>.5 else 1;side=1 if (math.cos(math.radians(yaw)) if axis==0 else math.sin(math.radians(yaw)))>0 else -1
  add(n,[n,n.replace('Caged_Sconce','Warm_Practical')],axis,side,120,400)
for side,ax,sgn in [('West',0,1),('East',0,-1)]:
 for i in [1,2]:
  pre=f'R01_{side}_{i}_';add(pre,[n for n in by if n.startswith(pre)],ax,sgn,180,0)
for pre,ax,sgn in [('R06_Server_Rack_A_',1,1),('R06_Server_Rack_B_',1,-1),('R08_Specimen_Refrigerator_',0,-1),('R08_Chemical_Cabinet_',0,1),('R09_Filing_Cabinet_A_',1,1),('R09_Filing_Cabinet_B_',1,1)]:
 names=[n for n in by if n.startswith(pre)];add(pre,names,ax,sgn,180,0)
json.dump({'plans':plans,'unresolved':unresolved},open(R+'placement-plan.json','w'),indent=2)
for p in plans:print(p['group'],len(p['names']),[round(v,1) for v in p['delta']])
print('UNRESOLVED',unresolved)
# Extend explicit wall-mounted groups; leave central furnishings alone.
plans=[p for p in plans if p['group'] not in ['R08_Chemical_Cabinet_','R06_Server_Rack_A_','R09_Filing_Cabinet_A_','R09_Filing_Cabinet_B_']]
unresolved=[u for u in unresolved if not u.startswith(('R06_Server','R08_Specimen'))]
for pre,extras in [('R08_Specimen_Refrigerator_',['R08_Fridge_Status','R08_Cold_Label']),('R08_Chemical_Cabinet_',['R08_Chemical_Label'])]:add(pre,[n for n in by if n.startswith(pre)]+extras,1,1,180,0)
for i,suffix in enumerate(['A','B']):
 pre='R06_Server_Rack_'+suffix+'_';names=[n for n in by if n.startswith(pre) or n.startswith(('R06_Server_Vent_'+str(i)+'_','R06_Server_Status_'+str(i)+'_'))]
 # Rotate south rack to face the room; include its display parts.
 if i==1:
  for n in names:
   a=by[n];x,y,z=a['location'];a['location']=[-3270-x,4320-y,z];lo=a['min'][:];hi=a['max'][:];a['min'][0]=-3270-hi[0];a['max'][0]=-3270-lo[0];a['min'][1]=4320-hi[1];a['max'][1]=4320-lo[1]
 add(pre,names,1,1 if i==0 else -1,180,450)
 if i==1 and plans[-1]['group']==pre:plans[-1]['rotate']={'pivot':[-1635,2160,360],'yaw':180}
for suffix,x in [('A',3080),('B',3260)]:
 pre='R09_Filing_Cabinet_'+suffix+'_';add(pre,[n for n in by if n.startswith(pre) or n.startswith('R09_File_Drawer_'+str(x)+'_')],1,1,180,0)
for n,a in list(by.items()):
 if re.match(r'R15_[ABCD]_Wall_Light_\d+$',n):
  axis=1 if n.startswith('R15_C') else 0;add(n,[n,n.replace('Wall_Light','Diffuser')],axis,1,120,400)
 if re.match(r'R15_[ABD]_Access_Panel$',n):add(n,[n,n.replace('Panel','Display')],0,1,120,400)
 if re.match(r'R16_Damaged_Wall_Panel_\d+$',n):
  i=int(n[-1]);add(n,[n,'R16_Exposed_Panel_Frame_'+str(i)],0,1 if i==0 else -1,100,150)
 if re.match(r'R16_Narrow_Damaged_Panel_\d+$',n):add(n,[n],0,1 if n[-1]=='0' else -1,80,100)
 if re.match(r'R16_Emergency_Fixture_\d+$',n):add(n,[n,n.replace('Fixture','Guide')],0,1 if n[-1]=='0' else -1,180,200)
# Lamps at open wall ends: permit moving further along the same wall plane.
for n in unresolved[:]:
 if 'Caged_Sconce' in n:
  a=by[n];yaw=a['rotation'][1];axis=0 if abs(math.cos(math.radians(yaw)))>.5 else 1;side=1 if (math.cos(math.radians(yaw)) if axis==0 else math.sin(math.radians(yaw)))>0 else -1
  c=candidate([n],axis,side,120,850)
  if c:
   plans.append({'group':n,'names':[n,n.replace('Caged_Sconce','Warm_Practical')],'delta':c[1],'wall':c[2],'face':c[3],'axis':axis,'side':side});unresolved.remove(n)
# Keep tiny fasteners on the equipment they were generated for.
assigned=set(n for p in plans for n in p['names'])
for p in plans:
 if 'Ref_' in p['group'] or 'Wall_Light' in p['group']:continue
 lo,hi=bounds(p['names'])
 for n,a in by.items():
  if '_Ref_Rivet_' in n and n not in assigned and all(lo[i]-5<=a['location'][i]<=hi[i]+5 for i in range(3)):
   p['names'].append(n);assigned.add(n)
json.dump({'plans':plans,'unresolved':unresolved},open(R+'placement-plan.json','w'),indent=2)
print('FINAL',len(plans),'groups',sum(len(p['names']) for p in plans),'actors; unresolved',unresolved)
for p in plans:
 if not ('Ref_' in p['group']):print(p['group'],len(p['names']),[round(v,1) for v in p['delta']])
original={a['label']:a for a in json.load(open(R+'placement-before.json'))}
def rotated_plan(key,names,pivot,angle,axis,side,limit,tlimit):
 ca=math.cos(math.radians(angle));sa=math.sin(math.radians(angle))
 for n in names:
  a=json.loads(json.dumps(original[n]));corners=[]
  for x in [a['min'][0],a['max'][0]]:
   for y in [a['min'][1],a['max'][1]]:corners.append((pivot[0]+ca*(x-pivot[0])-sa*(y-pivot[1]),pivot[1]+sa*(x-pivot[0])+ca*(y-pivot[1])))
  for i in [0,1]:a['min'][i]=min(c[i] for c in corners);a['max'][i]=max(c[i] for c in corners)
  by[n]=a
 c=candidate(names,axis,side,limit,tlimit)
 if c:
  plans.append({'group':key,'names':names,'delta':c[1],'wall':c[2],'face':c[3],'axis':axis,'side':side,'rotate':{'pivot':pivot,'yaw':angle}})
  if key in unresolved:unresolved.remove(key)
pre='R06_Server_Rack_B_';names=[n for n in by if n.startswith(pre) or n.startswith(('R06_Server_Vent_1_','R06_Server_Status_1_'))];rotated_plan(pre,names,[-1635,2160,360],90,0,-1,300,100)
n='R18_Ref_0_Caged_Sconce_1';rotated_plan(n,[n,n.replace('Caged_Sconce','Warm_Practical')],original[n]['location'],-90,0,-1,700,600)
n='R16_Damaged_Wall_Panel_0';add(n,[n,'R16_Exposed_Panel_Frame_0'],0,1,100,400)
if plans[-1]['group']==n and n in unresolved:unresolved.remove(n)
json.dump({'plans':plans,'unresolved':unresolved},open(R+'placement-plan.json','w'),indent=2)
print('REMAINING',unresolved)
for p in plans[-3:]:print(p)
