import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='02'
try:
 exec(compile(open(R+'phase4-lib.py').read(),R+'phase4-lib.py','exec'))
 assert not any(a.get_actor_label().startswith('R02_') for a in s.get_all_level_actors())
 z=900
 retune('Upper_Right_Annex',650,(.5,.56,.61))
 for i,y in enumerate([-5960,-4490]):
  box('Experimental_Dais_'+str(i),(1170,y,z+8),(650,440,16),steel,'Containment')
  box('Unit_Base_'+str(i),(1170,y,z+32),(380,300,48),dark,'Containment')
  for dx in [-180,180]:
   for dy in [-135,135]:box('Unit_Post_'+str(i)+'_'+str(dx)+'_'+str(dy),(1170+dx,y+dy,z+175),(16,16,250),steel,'Containment')
  box('Unit_Cap_'+str(i),(1170,y,z+305),(400,320,28),dark,'Containment')
  for dy in [-140,140]:box('Observation_Glass_'+str(i)+'_'+str(dy),(1170,y+dy,z+175),(340,3,235),glass,'Containment',collision=False)
  for dx in [-175,175]:box('Side_Glass_'+str(i)+'_'+str(dx),(1170+dx,y,z+175),(3,260,235),glass,'Containment',collision=False)
  cylinder('Pressure_Vessel_'+str(i),(1170,y,z+56),110,175,steel,'Instruments')
  cylinder('Vessel_Lid_'+str(i),(1170,y,z+231),125,12,dark,'Instruments')
  cylinder('Containment_Core_'+str(i),(1170,y,z+78),115,95,glass,'Instruments',False)
  for k in [-1,1]:cylinder('Fluid_Reservoir_'+str(i)+'_'+str(k),(1170+k*115,y,z+57),34,120,glass,'Instruments',False)
  box('Unit_Status_'+str(i),(1170,y-159,z+282),(240,3,6),red if i==0 else cyan,'Containment',collision=False)
  text('Unit_Label_'+str(i),'EXPERIMENT '+str(i+1)+' / ISOLATION',(1170,y-165,z+245),-90,17)
  point('Unit_Accent_'+str(i),(1170,y-190,z+220),500,(1,.025,.015) if i==0 else (.2,.43,.6),450)
 for i,x in enumerate([650,1620]):cabinet('Chemical_Cabinet_'+str(i),x,-6370,z,150)
 console('Research_Console',1510,-5220,z)
 box('Shutdown_Panel',(1775,-5480,z+150),(25,120,150),steel,'Shutdown')
 box('Shutdown_Button',(1759,-5480,z+155),(5,32,32),red,'Shutdown',collision=False)
 text('Shutdown_Label','EMERGENCY\nSHUTDOWN',(1754,-5480,z+205),180,12,(250,170,30))
 for i,y in enumerate([-6100,-5250,-4400]):luminaire('Light_'+str(i),1140,y,z+430)
 for x in [570,1700]:
  cylinder('Overhead_Fluid_Pipe_'+str(x),(x,-6370,z+405),18,2140,rust,'Services',False,unreal.Rotator(pitch=90,yaw=90))
  for y in [-6200,-5600,-4800,-4300]:box('Pipe_Bracket_'+str(x)+'_'+str(y),(x,y,z+410),(50,10,55),steel,'Services',collision=False)
 text('Entrance_Sign','02 / EXPERIMENTAL CONTAINMENT',(1780,-5140,z+340),180,24,(230,165,40))
 # Failure evidence: a dropped instrument tray and a disconnected floor hose near the north unit.
 box('Dropped_Tray',(1550,-5780,z+5),(100,65,8),steel,'Failure_Evidence',yaw=18)
 for k in range(3):cylinder('Dropped_Instrument_'+str(k),(1540+k*20,-5780,z+10),8,30,steel,'Failure_Evidence',False,unreal.Rotator(pitch=80,yaw=k*20))
 for k in range(4):box('Disconnected_Hose_'+str(k),(1550+k*35,-5590+k*25,z+4),(45,8,8),dark,'Failure_Evidence',yaw=35,collision=False)
 drain('East_Drain',1640,-5900,z,460)
 finish_room((660,-5210,1075),0)
except Exception:r['error']=traceback.format_exc()
open(R+'phase4-room02-construction.json','w').write(json.dumps(r,indent=2))
