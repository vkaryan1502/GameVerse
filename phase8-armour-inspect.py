import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
r=[]
for a in s.get_all_level_actors():
 if a.get_actor_label().startswith('R17_NW_Isolation_Door_Armour'):
  r.append({'label':a.get_actor_label(),'loc':a.get_actor_location().to_tuple(),'scale':a.get_actor_scale3d().to_tuple(),'hidden':a.is_hidden_ed(),'mesh':str(a.static_mesh_component.static_mesh),'bounds':str(a.get_actor_bounds(False)),'parent':str(a.root_component.get_attach_parent())})
open('C:/Users/vk285/Documents/New folder/phase8-armour-reloaded.json','w').write(json.dumps(r,indent=2))
