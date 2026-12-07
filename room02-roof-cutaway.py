import unreal,json
sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);out=[]
for a in sub.get_all_level_actors():
 o,e=a.get_actor_bounds(False)
 if o.x-e.x<1140<o.x+e.x and o.y-e.y<-5310<o.y+e.y and o.z+e.z>1400:
  out.append({'label':a.get_actor_label(),'class':a.get_class().get_name(),'origin':list(o.to_tuple()),'extent':list(e.to_tuple())});a.set_is_temporarily_hidden_in_editor(True)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(1140,-4000,3000),unreal.Rotator(pitch=-58,yaw=-90),'')
open('C:/Users/vk285/Documents/New folder/room02-covering-actors.json','w').write(json.dumps(out,indent=2))
