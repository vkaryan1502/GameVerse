import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);r=[]
for a in s.get_all_level_actors():
 if isinstance(a,unreal.StaticMeshActor):
  p,e=a.get_actor_bounds(False)
  if p.x-e.x<=3225<=p.x+e.x and p.y-e.y<=4722<=p.y+e.y and p.z+e.z<80:r.append({'label':a.get_actor_label(),'location':a.get_actor_location().to_tuple(),'bounds':[p.to_tuple(),e.to_tuple()],'material':str(a.static_mesh_component.get_material(0))})
open('C:/Users/vk285/Documents/New folder/phase9-surface-height.json','w').write(json.dumps(r,indent=2))
