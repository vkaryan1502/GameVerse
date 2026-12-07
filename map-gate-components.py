import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);r=[]
for a in s.get_all_level_actors():
 if a.get_actor_label()!='R18_Lower_Exit_Gate':continue
 for c in a.get_components_by_class(unreal.SceneComponent):
  d={'name':c.get_name(),'rel':list(c.get_editor_property('relative_location').to_tuple()),'scale':list(c.get_editor_property('relative_scale3d').to_tuple()),'rot':str(c.get_editor_property('relative_rotation')),'world':list(c.get_world_location().to_tuple())}
  if isinstance(c,unreal.StaticMeshComponent) and c.static_mesh:d['mesh']=c.static_mesh.get_path_name();d['localbox']=str(c.static_mesh.get_bounding_box())
  r.append(d)
json.dump(r,open('C:/Users/vk285/Documents/New folder/map-gate-components.json','w'),indent=2)
