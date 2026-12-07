import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='06'
try:
 exec(compile(open(R+'phase5-lib.py').read(),R+'phase5-lib.py','exec'));assert not any(a.get_actor_label().startswith('R06_') for a in s.get_all_level_actors());z=360
 for a in s.get_all_level_actors():
  if isinstance(a,unreal.PointLight) and str(a.get_folder_path())=='Underground_City/Interior_Lighting/Rooms/Left_Middle_Chamber' and a.get_actor_location().x<-1370:
   c=a.point_light_component;c.set_intensity(450);c.set_light_color(unreal.LinearColor(.24,.45,.70,1));c.set_attenuation_radius(650)
 for j,y in enumerate([1090,1970]):
  name='Control_Desk_'+str(j);console(name,-2390,y,z);rotate_group(name,-2390,y,-90)
  mesh('Operator_Chair_'+str(j),unreal.load_asset('/Game/StarterContent/Props/SM_Chair'),(-2180,y,z),(.95,.95,.95),None,'Furniture',yaw=0,collision=False)
  box('Comms_Radio_'+str(j),(-2390,y+55,z+115),(32,38,32),dark,'Communications')
  cylinder('Radio_Antenna_'+str(j),(-2400,y+55,z+131),3,48,steel,'Communications',False)
  point('Monitor_Fill_'+str(j),(-2290,y,z+190),450,(.06,.35,.70),350)
 # Six static camera-status screens, with individual channel labels rather than costly captures.
 for row,h in enumerate([210,340]):
  for col,y in enumerate([1240,1500,1760]):
   name='Camera_'+str(row*3+col+1)
   box(name+'_Frame',(-2490,y,z+h),(20,220,112),dark,'Security_Displays')
   box(name+'_Panel',(-2478,y,z+h),(2,202,94),cyan,'Security_Displays',collision=False)
   box(name+'_Viewport',(-2476,y,z+h+5),(1,185,62),dark,'Security_Displays',collision=False)
   text(name+'_Status','CAM '+str(row*3+col+1)+' / SIGNAL LOST',(-2474,y,z+h),0,11)
 cabinet('Server_Rack_A',-1635,825,z,180);cabinet('Server_Rack_B',-1635,2160,z,180)
 for i,y in enumerate([825,2160]):
  for k in range(7):
   box('Server_Vent_'+str(i)+'_'+str(k),(-1635,y+38,z+55+k*21),(140,3,8),dark,'Servers',collision=False)
   box('Server_Status_'+str(i)+'_'+str(k),(-1575,y+41,z+55+k*21),(8,2,4),cyan,'Servers',collision=False)
 box('Cable_Tray',(-2410,1500,z+430),(90,1410,35),dark,'Cable_Management',collision=False)
 for k in range(5):cylinder('Signal_Cable_'+str(k),(-2440+k*14,820,z+444),5,1350,steel,'Cable_Management',False,unreal.Rotator(pitch=90,yaw=90))
 box('Emergency_Control_Panel',(-1400,1900,z+175),(28,140,160),steel,'Control_Panels')
 box('Emergency_Stop',(-1417,1900,z+175),(6,30,30),red,'Control_Panels',collision=False)
 text('Shutdown_Label','FACILITY\nEMERGENCY STOP',(-1423,1900,z+235),180,12,(240,175,40))
 for i,y in enumerate([900,2110]):luminaire('Dim_Overhead_'+str(i),-1960,y,z+440)
 text('Room_ID','06 / SECURITY CONTROL',(-1940,750,z+355),90,23)
 for k in range(4):box('Abandoned_Log_'+str(k),(-2360,2010+k*12,z+97),(24,16,.3),paper,'Abandoned_Work',yaw=k*13,collision=False)
 box('Dropped_Headset',(-2210,2020,z+3),(28,24,5),dark,'Abandoned_Work',yaw=15,collision=False)
 finish_room((-1980,950,535),90)
except Exception:r['error']=traceback.format_exc()
open(R+'phase5-room06-construction.json','w').write(json.dumps(r,indent=2))
