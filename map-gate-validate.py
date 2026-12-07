import json
R='C:/Users/vk285/Documents/New folder/'
A=json.load(open(R+'map-gate-before.json'));B=json.load(open(R+'map-gate-after.json'));by={a['label']:a for a in B};allowed=set(json.load(open(R+'map-gate-applied.json'))['moved']);unexpected=[];gaps=[]
for a in A:
 b=by[a['label']]
 if a['location']!=b['location'] or a['rotation']!=b['rotation'] or a['scale']!=b['scale']:
  if a['label'] not in allowed:unexpected.append(a['label'])
for a in B:
 if a['label'].startswith('R01_Ref_Service_') and a['label'].endswith('_Body'):
  west='_West_' in a['label'];gap=a['min'][0]-(-2820) if west else (-240)-a['max'][0];gaps.append({'label':a['label'],'wall_gap_cm':round(gap,3)})
tr=json.load(open(R+'map-gate-player-traversal.json'));nav=json.load(open(R+'map-gate-runtime-navigation.json'));rt=json.load(open(R+'minimap-runtime-tests.json'));j=json.load(open(R+'minimap-binding-audit.json'));binding=json.loads(json.loads(j['result']['content'][0]['text'])['returnValue']);gate=[a for a in json.load(open(R+'map-gate-components.json')) if a['name']=='DoorMesh'][0]
r={'actors_before':len(A),'actors_after':len(B),'moved_wall_parts':len(allowed),'unexpected_actor_moves':unexpected,'wall_unit_contacts':gaps,'gate_mesh_scale':gate['scale'],'gate_leaf_width_cm':180*gate['scale'][1],'gate_leaf_height_cm':280*gate['scale'][2],'map_tests':rt,'M_binding':binding,'player_routes':tr,'navigation_complete':nav['all_complete']}
print({k:v for k,v in r.items() if k not in ['map_tests','player_routes']});assert len(A)==len(B) and not unexpected and all(abs(g['wall_gap_cm']-.2)<.01 for g in gaps) and rt['passed'] and binding['passed'] and tr['complete'] and all(t['passed'] for t in tr['results']) and nav['all_complete'];json.dump(r,open(R+'map-gate-final-validation.json','w'),indent=2);print({k:v for k,v in r.items() if k not in ['map_tests','player_routes']})

