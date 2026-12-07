import json,math
A=json.load(open('placement-before.json'));B=json.load(open('placement-after.json'));P=json.load(open('placement-plan.json'));by={a['label']:a for a in B};allowed={n for g in P['plans'] for n in g['names']};doors={'Facility_Door_Control_Lab','Facility_Door_Workshop_Exit','R15_A_Security_Door'};r={'actors_before':len(A),'actors_after':len(B),'changed':[],'unexpected_changes':[],'wall_contact_errors':[]}
for a in A:
 b=by.get(a['label']);assert b,a['label']
 if a['location']!=b['location'] or a['rotation']!=b['rotation'] or a['scale']!=b['scale']:
  r['changed'].append(a['label'])
  if a['label'] not in allowed:r['unexpected_changes'].append(a['label'])
for g in P['plans']:
 bs=[by[n] for n in g['names'] if by[n]['components']];axis=g['axis'];back=min(b['min'][axis] for b in bs) if g['side']>0 else max(b['max'][axis] for b in bs);gap=(back-g['face'])*g['side']
 if abs(gap-.2)>.05:r['wall_contact_errors'].append({'group':g['group'],'gap':gap})
r['groups']=len(P['plans']);r['untouched_actors']=len(A)-len(r['changed']);json.dump(r,open('placement-layout-validation.json','w'),indent=2);print({k:v for k,v in r.items() if k!='changed'})
