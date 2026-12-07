import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall');s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=list(s.get_all_level_actors());by={a.get_actor_label():a for a in aa};door=by['R04_Z13_Storage_R04_Door'];leaf=next(c for c in door.get_components_by_class(unreal.SceneComponent) if c.get_name()=='DoorMesh')
hardware=[]
for a in aa:
 label=a.get_actor_label()
 if not label.startswith('R04_Z13_'):continue
 rel=None;size=None
 if label.endswith('Lock_Block'):rel=(-50,-12,-5);size=(12,10,30)
 elif label.endswith('Handle'):rel=(-50,-21,-5);size=(5,5,25)
 elif 'Door_Reinforcement' in label:
  z=-75 if not any('Reinforcement' in x for x in hardware) else 75;rel=(0,-10,z);size=(126,5,12)
 elif 'Door_Hinge' in label:
  z=-85 if not any('Hinge' in x for x in hardware) else 85;rel=(65,-10,z);size=(8,10,28)
 if rel:
  a.static_mesh_component.set_mobility(unreal.ComponentMobility.MOVABLE)
  assert a.attach_to_component(leaf,'',unreal.AttachmentRule.KEEP_WORLD,unreal.AttachmentRule.KEEP_WORLD,unreal.AttachmentRule.KEEP_WORLD,False)
  a.set_actor_relative_location(unreal.Vector(rel[0]/1.4,rel[1]/.16,rel[2]/2.5),False,True);a.set_actor_relative_scale3d(unreal.Vector(size[0]/140,size[1]/16,size[2]/250));a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION);hardware.append(label)
diagnostic=[]
for actor in [by['R04_Z13_Toolbox_Interactive'],door]:
 pivot=next(c for c in actor.get_components_by_class(unreal.SceneComponent) if c.get_name()=='DoorPivot')
 actor.set_editor_property('StorageGoal',1.0)
 for i in range(10):actor.call_method('UpdateStorageMotion',args=(.1,))
 r=pivot.get_editor_property('relative_rotation')
 diagnostic.append({'actor':actor.get_actor_label(),'alpha_after_function_calls':actor.get_editor_property('StorageAlpha'),'pivot_rotation':str(r),'expected_angle':actor.get_editor_property('StorageAngle')})
 actor.set_editor_property('StorageAlpha',0.0);actor.set_editor_property('StorageGoal',0.0);pivot.set_relative_rotation(unreal.Rotator(),False,True)
out={'hardware_attached_to_moving_leaf':hardware,'editor_function_diagnostic':diagnostic,'saved':unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)}
(R/'z13-room04-final-result.json').write_text(json.dumps(out,indent=2))
