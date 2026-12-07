import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='16'
try:
 exec(compile(open(R+'phase7-lib.py').read(),R+'phase7-lib.py','exec'));assert not any(a.get_actor_label().startswith('R16_') for a in s.get_all_level_actors());damp=solid_material('M_Service_Damp',(.025,.045,.043),.18)
 retune('Lower_Right_Spine',600,(.75,.57,.38));retune('Lower_Central_West_Spine',450,(.70,.48,.29))
 for a in s.get_all_level_actors():
  if a.get_actor_label()=='Light_Lower_Right_Spine_02':a.point_light_component.set_intensity(130)
 # Large spine: damaged attachments stay on the west edge or between east-hand junctions.
 for i,(x,y,ang) in enumerate([(1430,3970,8),(2140,5160,-8)]):
  box('Damaged_Wall_Panel_'+str(i),(x,y,190),(10,190,220),rust,'Damaged_Panels',yaw=ang)
  box('Exposed_Panel_Frame_'+str(i),(x,y,325),(12,200,28),dark,'Damaged_Panels')
 pipe_between('Main_Exposed_Pipe',(1440,3890,420),(1440,6210,420),20,rust,'Exposed_Pipes')
 pipe_between('Damaged_Valve_Riser',(2130,5140,55),(2130,5140,410),14,steel,'Exposed_Pipes')
 for i,(a,b) in enumerate([((2130,5050,440),(2120,5100,300)),((2120,5100,300),(2130,5190,210)),((2130,5190,210),(2140,5250,175))]):pipe_between('Hanging_Cable_'+str(i),a,b,3,dark,'Electrical_Cables')
 for i,(x,y) in enumerate([(1460,5070),(2100,5180),(1450,6030)]):
  box('Fallen_Ceiling_Piece_'+str(i),(x,y,4),(85,130,8),unreal.load_asset(folder+'M_Facility_Wall_WorldScale'),'Debris',yaw=8)
  box('Small_Debris_'+str(i),(x+8,y+95,2),(50,35,4),rust,'Debris',yaw=-10)
 mesh('Leak_Puddle_Main',cylmesh,(1490,5490,.2),(1.25,.65,.002),damp,'Water_Leaks',collision=False)
 box('Leak_Streak_Main',(1402,5490,120),(4,130,230),damp,'Water_Leaks',collision=False)
 box('Broken_Main_Light',(2135,5180,295),(25,90,55),dark,'Broken_Lights',yaw=-8)
 box('Broken_Diffuser',(2110,5210,278),(4,55,15),paper,'Broken_Lights',yaw=-14,collision=False)
 # Narrow service spine: shallow attachments preserve a central walking lane.
 pipe_between('Narrow_Exposed_Pipe',(520,5410,420),(520,6230,420),14,rust,'Exposed_Pipes')
 for i,(x,y) in enumerate([(510,5540),(810,6110)]):
  box('Narrow_Damaged_Panel_'+str(i),(x,y,180),(10,170,210),rust,'Damaged_Panels',yaw=5 if i==0 else -5)
  box('Narrow_Debris_'+str(i),(520 if i==0 else 800,y+95,3),(55,85,6),dark,'Debris')
 mesh('Leak_Puddle_Narrow',cylmesh,(540,5800,.2),(1,.5,.002),damp,'Water_Leaks',collision=False)
 box('Leak_Streak_Narrow',(494,5800,110),(4,80,210),damp,'Water_Leaks',collision=False)
 box('Broken_Narrow_Light',(515,5700,280),(22,65,45),dark,'Broken_Lights')
 for i,(x,y) in enumerate([(1500,4000),(2050,6130),(760,5430),(760,6220)]):
  box('Emergency_Fixture_'+str(i),(x,y,285),(24,28,35),red,'Emergency_Lighting',collision=False)
  point('Emergency_Guide_'+str(i),(x,y,270),230,(1,.055,.018),280)
 text('Main_Route_ID','16 / DAMAGED SERVICE ROUTE',(1785,6200,360),-90,22,(240,165,55))
 text('Narrow_Route_ID','UTILITY / LOWER GATE',(660,6220,350),-90,14,(240,165,55))
 finish_room((1785,3990,175),90)
except Exception:r['error']=traceback.format_exc()
open(R+'phase7-room16-construction.json','w').write(json.dumps(r,indent=2))
