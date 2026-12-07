import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='03'
try:
 exec(compile(open(R+'phase4-lib.py').read(),R+'phase4-lib.py','exec'));assert not any(a.get_actor_label().startswith('R03_') for a in s.get_all_level_actors());z=360
 retune('Central_Hall',700,(.5,.68,.82))
 for side,x in [('West',-2420),('East',-640)]:
  for j,y in enumerate([-2460,-1740,-1020]):
   cage(side+'_Observation_'+str(j+1),x,y,z,520,360,250)
   text(side+'_Specimen_'+str(j+1),'OBSERVATION '+str(j+1)+' / '+side.upper()+'\nSPECIMEN TRANSFERRED',(x,y-190,z+270),-90,14)
   box(side+'_Monitor_'+str(j),(x+200,y-200,z+160),(65,16,48),dark,'Monitoring')
   box(side+'_Display_'+str(j),(x+200,y-210,z+160),(55,2,36),cyan,'Monitoring',collision=False)
  drain(side+'_Drain',x+(-320 if side=='West' else 320),-1740,z,1900)
 # Two examination tables leave a 270 cm clear central lane.
 for i,x in enumerate([-1900,-1160]):
  box('Examination_Pedestal_'+str(i),(x,-1570,z+43),(70,110,86),dark,'Examination')
  box('Examination_Table_'+str(i),(x,-1570,z+94),(150,240,10),steel,'Examination')
  box('Restraint_Pad_'+str(i),(x,-1570,z+101),(115,170,4),dark,'Examination',collision=False)
  for yy in [-70,70]:box('Table_Strap_'+str(i)+'_'+str(yy),(x,-1570+yy,z+105),(130,10,2),rust,'Examination',collision=False)
 console('Monitoring_Station',-2400,-720,z)
 cabinet('Supply_Cabinet',-740,-760,z,190)
 for i,y in enumerate([-2450,-1800,-1050]):
  luminaire('Lab_Light_'+str(i),-1530,y,z+440)
 for x in [-2740,-320]:cylinder('Service_Pipe_'+str(x),(x,-2720,z+420),16,1900,steel,'Services',False,unreal.Rotator(pitch=90,yaw=90))
 box('Abandoned_Transport_Case',(-2600,-2000,z+35),(95,90,70),dark,'Occupancy_Evidence',yaw=14)
 for i in range(4):box('Scattered_Record_'+str(i),(-2100+i*35,-1150+i*18,z+1),(28,20,.4),paper,'Occupancy_Evidence',yaw=i*17,collision=False)
 text('Main_Warning','03 / ANIMAL OBSERVATION\nBIOHAZARD / KEEP AISLE CLEAR',(-1530,-2795,z+360),90,23,(230,175,40))
 point('Exit_Indicator',(-2050,-2680,z+300),400,(1,.025,.015),300)
 finish_room((-1530,-2660,535),90)
except Exception:r['error']=traceback.format_exc()
open(R+'phase4-room03-construction.json','w').write(json.dumps(r,indent=2))
