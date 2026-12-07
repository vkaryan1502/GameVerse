import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall');s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=list(s.get_all_level_actors());by={a.get_actor_label():a for a in aa};out={'bindings':[]}
handles=[a for a in aa if a.get_actor_label()=='R04_Z13_Drawer_Handle']
for a,(y,z) in zip(handles,[(y,z) for y in [1290,1490] for z in [262,285,308]]):
 a.detach_from_actor(unreal.DetachmentRule.KEEP_WORLD,unreal.DetachmentRule.KEEP_WORLD,unreal.DetachmentRule.KEEP_WORLD);a.set_actor_location(unreal.Vector(1676,y,z),False,True);a.set_actor_scale3d(unreal.Vector(.04,.2,.03));a.set_actor_rotation(unreal.Rotator(),True)
for a in [by['R04_Z13_Toolbox_Interactive'],by['R04_Z13_Storage_R04_Door']]:
 p=next(c for c in a.get_components_by_class(unreal.SceneComponent) if c.get_name()=='DoorPivot');bound=a.get_editor_property('DoorPivot');a.set_editor_property('StorageGoal',1.0)
 for i in range(10):a.call_method('UpdateStorageMotion',args=(.1,))
 out['bindings'].append({'actor':a.get_actor_label(),'component':p.get_path_name(),'variable':bound.get_path_name() if bound else None,'bound_rotation':str(bound.get_editor_property('relative_rotation')) if bound else None,'motion':a.get_editor_property('StorageMotion'),'alpha':a.get_editor_property('StorageAlpha')})
 a.set_editor_property('StorageAlpha',0.0);a.set_editor_property('StorageGoal',0.0);p.set_relative_rotation(unreal.Rotator(),False,True)
 if bound and bound!=p:bound.set_relative_rotation(unreal.Rotator(),False,True)
out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);(R/'z13-room04-binding-check.json').write_text(json.dumps(out,indent=2))
