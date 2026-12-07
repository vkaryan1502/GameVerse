import unreal
sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in sub.get_all_level_actors():
 p=a.get_actor_location()
 if 450<p.x<1830 and -6500<p.y<-4100 and p.z>1340:a.set_is_temporarily_hidden_in_editor(True)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(1140,-3200,3000),unreal.Rotator(pitch=-62,yaw=-90),'')
