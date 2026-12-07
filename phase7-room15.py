import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='15'
try:
 exec(compile(open(R+'phase7-lib.py').read(),R+'phase7-lib.py','exec'));assert not any(a.get_actor_label().startswith('R15_') for a in s.get_all_level_actors())
 for group in ['Left_Middle_Link','East_Hall_Down_Link','Middle_Lower_Across']:retune(group,600,(.44,.60,.74))
 segments=[('A',-2160,-1800,-660,720,360,'Y'),('B',-1350,-540,-660,645,360,'Y'),('C',-675,1380,3000,3810,0,'X'),('D',1005,1815,2760,4110,0,'Y')]
 for prefix,x0,x1,y0,y1,z,axis in segments:
  if axis=='Y':
   pipe_between(prefix+'_Ceiling_Pipe',(x0+55,y0+70,z+420),(x0+55,y1-70,z+420),14,rust,'Ceiling_Services')
   box(prefix+'_Cable_Tray',(x1-60,(y0+y1)/2,z+437),(70,y1-y0-140,26),dark,'Cable_Trays',collision=False)
   drain(prefix+'_Drain',x1-45,(y0+y1)/2,z,y1-y0-140)
   for i,y in enumerate(range(int(y0+140),int(y1-70),350)):
    box(prefix+'_Cross_Beam_'+str(i),((x0+x1)/2,y,z+465),(x1-x0-40,22,30),steel,'Repeated_Frames')
    box(prefix+'_Wall_Light_'+str(i),(x0+22,y,z+260),(20,38,65),dark,'Wall_Lights')
    box(prefix+'_Diffuser_'+str(i),(x0+34,y,z+260),(3,28,50),white,'Wall_Lights',collision=False)
   box(prefix+'_Access_Panel',(x0+22,(y0+y1)/2-170,z+165),(20,70,90),dark,'Access_Panels')
   box(prefix+'_Access_Display',(x0+34,(y0+y1)/2-170,z+175),(3,50,50),cyan,'Access_Panels',collision=False)
   point(prefix+'_Guide_Light',(x0+75,(y0+y1)/2,z+260),180,(.18,.38,.64),420)
  else:
   pipe_between(prefix+'_Ceiling_Pipe',(x0+70,y0+55,z+420),(x1-70,y0+55,z+420),14,rust,'Ceiling_Services')
   box(prefix+'_Cable_Tray',((x0+x1)/2,y1-60,z+437),(x1-x0-140,70,26),dark,'Cable_Trays',collision=False)
   drain(prefix+'_Drain',(x0+x1)/2,y1-45,z,x1-x0-140);rotate_group(prefix+'_Drain',(x0+x1)/2,y1-45,90)
   for i,x in enumerate(range(int(x0+140),int(x1-70),350)):
    box(prefix+'_Cross_Beam_'+str(i),(x,(y0+y1)/2,z+465),(22,y1-y0-40,30),steel,'Repeated_Frames')
    box(prefix+'_Wall_Light_'+str(i),(x,y0+22,z+260),(38,20,65),dark,'Wall_Lights')
    box(prefix+'_Diffuser_'+str(i),(x,y0+34,z+260),(28,3,50),white,'Wall_Lights',collision=False)
   point(prefix+'_Guide_Light',((x0+x1)/2,y0+75,z+260),180,(.18,.38,.64),420)
  marker=((x0+x1)/2,y0+100,z+355);text(prefix+'_Route_ID','15 / SECURITY ROUTE',marker,90,16)
 # A single unlocked door reuses the established Blueprint, with a 200 cm clear opening.
 cls=unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C');a=s.spawn_actor_from_class(cls,unreal.Vector(-1980,30,360),unreal.Rotator(yaw=90));a.set_actor_label('R15_A_Security_Door');a.set_folder_path('Underground_City/Room_15/Security_Door');a.set_editor_property('bIsLocked',False);r['created'].append(a.get_path_name())
 for c in a.get_components_by_class(unreal.SceneComponent):
  n=c.get_name().strip()
  if n=='DoorFrame':c.set_relative_location(unreal.Vector(),False,False);c.set_relative_scale3d(unreal.Vector(1.5,20/9,1.4));c.set_material(0,steel)
  if n=='DoorPivot':c.set_relative_location(unreal.Vector(0,100,0),False,False);c.set_relative_rotation(unreal.Rotator(),False,False)
  if n=='DoorMesh':c.set_relative_location(unreal.Vector(),False,False);c.set_relative_scale3d(unreal.Vector(1.5,20/9,1.4));c.set_material(0,steel)
  if n=='InteractionBox':c.set_relative_location(unreal.Vector(0,0,140),False,False);c.set_box_extent(unreal.Vector(160,190,160),True)
  if n in ['DoorIndicatorMesh','DoorIndicatorLight']:c.set_relative_location(unreal.Vector(-24,0,320),False,False)
 for x in [-2120,-1840]:box('A_Door_Filler_'+str(x),(x,30,610),(80,24,500),unreal.load_asset(folder+'M_Facility_Wall_WorldScale'),'Security_Door')
 box('A_Door_Header',(-1980,30,750),(200,24,220),unreal.load_asset(folder+'M_Facility_Wall_WorldScale'),'Security_Door')
 text('A_Checkpoint_Label','CHECKPOINT / AUTHORIZED ACCESS',(-1980,14,710),-90,13,(240,185,70))
 box('C_Side_Debris',(-500,3700,4),(80,55,8),rust,'Occasional_Debris',yaw=9)
 finish_room((-1980,-520,535),90)
except Exception:r['error']=traceback.format_exc()
open(R+'phase7-room15-construction.json','w').write(json.dumps(r,indent=2))
