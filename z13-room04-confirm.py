import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall');s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=list(s.get_all_level_actors());by={a.get_actor_label():a for a in aa};results=[]
for label in ['R04_Z13_Toolbox_Interactive','R04_Z13_Storage_R04_Door']:
 a=by[label];motion=a.get_editor_property('StorageMotion');expected=a.get_editor_property('StorageAngle')
 a.set_editor_property('StorageGoal',1.0)
 for i in range(12):a.call_method('UpdateStorageMotion',args=(.1,))
 r=a.get_editor_property('DoorPivot').get_editor_property('relative_rotation');angle=r.yaw if motion==0 else r.roll
 opened=abs(angle-expected)<.1
 a.set_editor_property('StorageGoal',0.0)
 for i in range(12):a.call_method('UpdateStorageMotion',args=(.1,))
 pivot=a.get_editor_property('DoorPivot');r=pivot.get_editor_property('relative_rotation');angle=r.yaw if motion==0 else r.roll
 closed=abs(angle)<.1
 # Store the normal closed pose, using the current reconstructed component binding.
 pivot.set_relative_rotation(unreal.Rotator(),False,True)
 results.append({'actor':label,'open_target_reached':opened,'closed_target_reached':closed})
leaf=by['R04_Z13_Storage_R04_Door'].get_editor_property('DoorMesh');counts={'Door_Reinforcement':0,'Door_Hinge':0};attached=[]
for a in s.get_all_level_actors():
 label=a.get_actor_label();rel=None;size=None
 if label=='R04_Z13_Lock_Block':rel=(-50,-12,-5);size=(12,10,30)
 elif label=='R04_Z13_Handle':rel=(-50,-21,-5);size=(5,5,25)
 else:
  for name,z0,sz in [('Door_Reinforcement',75,(126,5,12)),('Door_Hinge',85,(8,10,28))]:
   if label=='R04_Z13_'+name:
    z=-z0 if counts[name]==0 else z0;counts[name]+=1;rel=(0 if name=='Door_Reinforcement' else 65,-10,z);size=sz
 if rel:
  a.static_mesh_component.set_mobility(unreal.ComponentMobility.MOVABLE);a.attach_to_component(leaf,'',unreal.AttachmentRule.KEEP_WORLD,unreal.AttachmentRule.KEEP_WORLD,unreal.AttachmentRule.KEEP_WORLD,False);a.set_actor_relative_location(unreal.Vector(rel[0]/1.4,rel[1]/.16,rel[2]/2.5),False,True);a.set_actor_relative_scale3d(unreal.Vector(size[0]/140,size[1]/16,size[2]/250));attached.append(label)
out={'animation_tests':results,'hardware_attached':attached,'saved':unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)};(R/'z13-room04-confirmation.json').write_text(json.dumps(out,indent=2))
