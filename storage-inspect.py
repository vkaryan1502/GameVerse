import unreal,json
R='C:/Users/vk285/Documents/New folder/'
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
r=[]
for a in s.get_all_level_actors():
 o,e=a.get_actor_bounds(False);d={'label':a.get_actor_label(),'path':a.get_path_name(),'location':list(a.get_actor_location().to_tuple()),'rotation':[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll],'scale':list(a.get_actor_scale3d().to_tuple()),'min':[o.x-e.x,o.y-e.y,o.z-e.z],'max':[o.x+e.x,o.y+e.y,o.z+e.z],'components':[]}
 for c in a.get_components_by_class(unreal.StaticMeshComponent):
  d['components'].append({'name':c.get_name(),'mesh':c.static_mesh.get_path_name() if c.static_mesh else None,'location':list(c.get_editor_property('relative_location').to_tuple()),'scale':list(c.get_editor_property('relative_scale3d').to_tuple())})
 r.append(d)
json.dump(r,open(R+'storage-upgrade-before.json','w'),indent=1)


