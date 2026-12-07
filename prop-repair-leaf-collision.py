import unreal,json
R='C:/Users/vk285/Documents/New folder/';r=[]
for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
 if a.get_class().get_name()!='BP_InteractiveStorage_C':continue
 for c in a.get_components_by_class(unreal.StaticMeshComponent):
  if c.get_name() in ['DoorMesh','DoorFrame']:
   c.modify();c.set_collision_profile_name('BlockAll');c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
   if len(r)<4:r.append({'label':a.get_actor_label(),'name':c.get_name(),'visible':c.is_visible(),'enabled':str(c.get_collision_enabled()),'profile':str(c.get_collision_profile_name())})
unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);json.dump(r,open(R+'prop-repair-leaf-collision.json','w'),indent=2)
