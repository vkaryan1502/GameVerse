import unreal,json
R='C:/Users/vk285/Documents/New folder/';s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors();r={'chairs':[],'storage_panels':[],'carts':[]}
for a in aa:
 l=a.get_actor_label()
 for c in a.get_components_by_class(unreal.StaticMeshComponent):
  if not c.static_mesh:continue
  mesh=c.static_mesh;path=mesh.get_path_name()
  if 'SchoolChair_01' in path:r['chairs'].append({'label':l,'blocking':a.get_actor_enable_collision() and c.get_collision_enabled()==unreal.CollisionEnabled.QUERY_AND_PHYSICS,'triangle_collision':mesh.get_editor_property('body_setup').get_editor_property('collision_trace_flag')==unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE})
  if a.get_class().get_name()=='BP_InteractiveStorage_C' and c.get_name() in ['DoorFrame','DoorMesh']:r['storage_panels'].append({'label':l,'name':c.get_name(),'blocking':a.get_actor_enable_collision() and c.get_collision_enabled()==unreal.CollisionEnabled.QUERY_AND_PHYSICS})
 if l.startswith('R12_Cart_Wheel_'):
  o,e=a.get_actor_bounds(False);r['carts'].append({'label':l,'bottom':o.z-e.z,'grounded':abs(o.z-e.z-180)<.01})
r['passed']=len(r['chairs'])==12 and len(r['storage_panels'])==200 and len(r['carts'])==2 and all(x['blocking'] and x['triangle_collision'] for x in r['chairs']) and all(x['blocking'] for x in r['storage_panels']) and all(x['grounded'] for x in r['carts'])
json.dump(r,open(R+'prop-repair-persistence.json','w'),indent=2)
exec(open(R+'prop-repair-preservation.py').read())
