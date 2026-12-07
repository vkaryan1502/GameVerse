import unreal,json
unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(x=-1500,y=-6300,z=880),unreal.Rotator(pitch=-2,yaw=90,roll=0))
c=unreal.EditorLevelLibrary.get_level_viewport_camera_info()
open('C:/Users/vk285/Documents/New folder/phase1-view-camera.json','w').write(json.dumps({'location':c[0].to_tuple(),'rotation':{'pitch':c[1].pitch,'yaw':c[1].yaw,'roll':c[1].roll}}))
