import unreal,json,math
R='C:/Users/vk285/Documents/New folder/'
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors();by={a.get_actor_label():a for a in aa};old=json.load(open(R+'storage-upgrade-before.json'));ap=json.load(open(R+'prop-upgrade-applied.json'));removed=set(ap['removed']);errors=[];unchanged=0
for o in old:
 if o['label'] in removed:
  if o['label'] in by:errors.append('Old source remains '+o['label'])
  continue
 a=by.get(o['label'])
 if not a:errors.append('Missing '+o['label']);continue
 v=a.get_actor_location();r=a.get_actor_rotation();sc=a.get_actor_scale3d()
 for key,actual in [('location',[v.x,v.y,v.z]),('rotation',[r.pitch,r.yaw,r.roll]),('scale',[sc.x,sc.y,sc.z])]:
  if any(abs(x-y)>.02 for x,y in zip(actual,o[key])):errors.append('Changed '+key+' '+o['label'])
 unchanged+=1
for n in ap['created']:
 a=by.get(n['label'])
 if not a:errors.append('Missing replacement '+n['label']);continue
 for c in a.get_components_by_class(unreal.StaticMeshComponent):
  if c.is_visible() and not c.static_mesh:errors.append('Missing mesh '+n['label'])
 if n['kind']=='storage' and (a.get_editor_property('bIsOpen') or a.get_editor_property('StorageAlpha')!=0):errors.append('Saved open '+n['label'])
json.dump({'actors':len(aa),'expected':len(old)-len(removed)+len(ap['created']),'removed':len(removed),'new':len(ap['created']),'original_actors_preserved':unchanged,'errors':errors,'passed':not errors},open(R+'storage-preservation-audit.json','w'),indent=2)
