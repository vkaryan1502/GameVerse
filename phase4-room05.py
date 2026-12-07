import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='05'
try:
 exec(compile(open(R+'phase4-lib.py').read(),R+'phase4-lib.py','exec'));assert not any(a.get_actor_label().startswith('R05_') for a in s.get_all_level_actors());z=360
 retune('Right_Upper_Chamber',600,(.52,.62,.67))
 for side,x,angle in [('West',1390,90),('East',2750,-90)]:
  for j,y in enumerate([-1960,-1240]):
   name=side+'_Holding_'+str(j+1);damaged=side=='East' and j==0;cage(name,x,y,z,450,500,270,damaged)
   prefix='R05_'+name+'_';rad=math.radians(angle)
   for a in s.get_all_level_actors():
    if a.get_actor_label().startswith(prefix):
     p=a.get_actor_location();dx=p.x-x;dy=p.y-y;a.set_actor_location(unreal.Vector(x+dx*math.cos(rad)-dy*math.sin(rad),y+dx*math.sin(rad)+dy*math.cos(rad),p.z),False,False);rr=a.get_actor_rotation();rr.yaw+=angle
     if '_Bent_Bar_' in a.get_actor_label():rr.roll=22 if a.get_actor_label().endswith('1') else -22
     a.set_actor_rotation(rr,False)
   front=x+255 if side=='West' else x-255
   text(name+'_Label','HOLDING '+str(j+1)+' / '+side.upper()+('\nLOCK FAILURE' if damaged else '\nQUARANTINE'),(front,y,z+300),0 if side=='West' else 180,16,(235,165,40))
   box(name+'_Observation_Pane',(front,y+115,z+180),(3,180,120),glass,'Observation_Windows',collision=False)
 # Transport crates and cleaning kit are in the gap between the enclosures.
 for i,x in enumerate([1380,2770]):
  box('Transport_Crate_'+str(i),(x,-1600,z+48),(120,130,96),dark,'Transport_Crates')
  for k in [-40,0,40]:box('Crate_Vent_'+str(i)+'_'+str(k),(x,-1533,z+55+k*.5),(85,3,5),steel,'Transport_Crates',collision=False)
  box('Crate_Handle_'+str(i),(x,-1600,z+101),(60,12,10),steel,'Transport_Crates',collision=False)
 for x in [1710,2430]:drain('Floor_Drain_'+str(x),x,-1620,z,1050)
 cylinder('Cleaning_Water_Drum',(1150,-2220,z),55,100,steel,'Cleaning')
 box('Cleaning_Mop_Head',(1140,-1030,z+5),(45,22,10),paper,'Cleaning')
 cylinder('Cleaning_Mop_Handle',(1140,-1030,z+10),4,150,steel,'Cleaning')
 for i,y in enumerate([-2070,-1320]):luminaire('Holding_Light_'+str(i),2080,y,z+435)
 for i,pos in enumerate([(1920,-2200,z+310),(2280,-1050,z+310)]):
  point('Emergency_'+str(i),pos,650,(1,.02,.01),320)
  box('Emergency_Lens_'+str(i),(pos[0],pos[1],pos[2]),(32,20,22),red,'Lighting_Fixtures',collision=False)
 text('Room_ID','05 / ANIMAL HOLDING\nCONTAINMENT BREACH',(2070,-2260,z+365),90,22,(240,155,35))
 for x in [1170,2960]:cylinder('Overhead_Water_Pipe_'+str(x),(x,-2210,z+420),14,1180,rust,'Services',False,unreal.Rotator(pitch=90,yaw=90))
 # Scraped metal plates and loose hardware at the failed lock, below step height.
 for k in range(3):box('Escaped_Cage_Scrape_'+str(k),(2460,-1980+k*25,z+1),(90,4,.5),steel,'Escape_Evidence',yaw=-25,collision=False)
 finish_room((2070,-2140,535),90)
except Exception:r['error']=traceback.format_exc()
open(R+'phase4-room05-construction.json','w').write(json.dumps(r,indent=2))
