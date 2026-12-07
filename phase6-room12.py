import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='12'
try:
 exec(compile(open(R+'phase6-lib.py').read(),R+'phase6-lib.py','exec'));assert not any(a.get_actor_label().startswith('R12_') for a in s.get_all_level_actors());z=180
 retune('Lower_West_Chamber',650,(.62,.74,.84))
 cabinet('Sterile_Storage_A',-2710,6120,z,150);cabinet('Sterile_Storage_B',-2460,6120,z,150)
 for i,x in enumerate([-2710,-2460]):text('Cabinet_Label_'+str(i),'STERILE '+str(i+1),(x,6163,z+170),90,12)
 box('Operating_Table_Base',(-2320,6500,z+45),(70,170,90),dark,'Medical_Tables')
 box('Operating_Table',(-2320,6500,z+100),(140,255,10),steel,'Medical_Tables')
 box('Operating_Pad',(-2320,6510,z+108),(112,175,5),dark,'Medical_Tables')
 a=box('Adjustable_Headrest',(-2320,6400,z+121),(120,65,14),steel,'Medical_Tables');a.set_actor_rotation(unreal.Rotator(roll=-12),False)
 box('Autopsy_Workbench',(-2210,7070,z+92),(240,90,8),steel,'Medical_Tables')
 for dx in [-85,85]:box('Autopsy_Bench_Leg_'+str(dx),(-2210+dx,7070,z+44),(16,65,88),dark,'Medical_Tables')
 box('Workbench_Instrument_Tray',(-2210,7070,z+99),(110,55,6),steel,'Abandoned_Tools')
 cylinder('Surgical_Light_Suspension',(-2320,6500,z+330),8,170,steel,'Surgical_Lighting')
 cylinder('Surgical_Light_Housing',(-2320,6500,z+315),125,15,dark,'Surgical_Lighting')
 cylinder('Surgical_Light_Diffuser',(-2320,6500,z+312),112,3,white,'Surgical_Lighting',False)
 point('Surgical_Light',(-2320,6500,z+307),600,(.72,.85,1),410)
 # Two wheeled medical carts with tools, containers and status monitors.
 for i,(x,y) in enumerate([(-1660,6200),(-1420,7050)]):
  for dx in [-45,45]:
   for dy in [-30,30]:
    cylinder('Cart_Wheel_'+str(i)+'_'+str(dx)+'_'+str(dy),(x+dx,y+dy,z+12),20,8,dark,'Medical_Carts',True,unreal.Rotator(pitch=90))
    box('Cart_Post_'+str(i)+'_'+str(dx)+'_'+str(dy),(x+dx,y+dy,z+55),(5,5,60),steel,'Medical_Carts')
  for h in [30,85]:box('Cart_Shelf_'+str(i)+'_'+str(h),(x,y,z+h),(120,90,6),steel,'Medical_Carts')
  box('Medical_Monitor_'+str(i),(x,y,z+126),(75,18,50),dark,'Monitoring')
  box('Medical_Monitor_Display_'+str(i),(x,y-11,z+126),(65,2,40),cyan,'Monitoring',collision=False)
  for k in range(4):box('Monitor_Readout_'+str(i)+'_'+str(k),(x,y-13,z+113+k*8),(48-k*6,1,1.4),dark,'Monitoring',collision=False)
  for k in [-1,1]:
   cylinder('Specimen_Vial_'+str(i)+'_'+str(k),(x+k*35,y+24,z+89),15,30,glass,'Specimen_Containers',False)
   cylinder('Specimen_Cap_'+str(i)+'_'+str(k),(x+k*35,y+24,z+119),17,3,steel,'Specimen_Containers',False)
 # A privacy screen and examination supplies provide restrained medical context.
 for y in [6440,6800]:
  box('Privacy_Screen_Post_'+str(y),(-2700,y,z+105),(8,8,210),steel,'Medical_Screens')
  box('Privacy_Screen_Foot_'+str(y),(-2700,y,z+4),(65,14,8),dark,'Medical_Screens')
 box('Privacy_Screen_Fabric',(-2700,6620,z+118),(4,350,170),paper,'Medical_Screens')
 for y in [6420,6800]:box('Screen_Rail_'+str(y),(-2700,y,z+202),(6,30,6),steel,'Medical_Screens')
 # Stainless wash station with wall-mounted reflective mirror.
 box('Wash_Stand',(-2730,6340,z+40),(45,80,80),steel,'Wash_Station')
 box('Wash_Basin_Bottom',(-2730,6340,z+82),(70,120,6),steel,'Wash_Station')
 for dx in [-30,30]:box('Wash_Basin_Rim_'+str(dx),(-2730+dx,6340,z+94),(10,120,20),steel,'Wash_Station')
 for dy in [-55,55]:box('Wash_Basin_End_'+str(dy),(-2730,6340+dy,z+94),(60,10,20),steel,'Wash_Station')
 cylinder('Wash_Tap_Stem',(-2755,6340,z+94),5,35,chrome,'Wash_Station')
 cylinder('Wash_Tap_Spout',(-2755,6340,z+129),5,32,chrome,'Wash_Station',False,unreal.Rotator(pitch=90))
 cylinder('Wash_Waste_Pipe',(-2750,6340,z+5),8,70,steel,'Wash_Station')
 box('Wash_Mirror_Frame',(-2805,6340,z+200),(12,170,135),dark,'Wash_Station')
 box('Wash_Mirror',(-2797,6340,z+200),(2,150,115),chrome,'Wash_Station',collision=False)
 cylinder('Medical_Waste_Bin',(-2660,7100,z),55,80,dark,'Waste')
 cylinder('Waste_Lid',(-2660,7100,z+80),62,5,steel,'Waste')
 text('Waste_Label','MEDICAL\nWASTE',(-2660,7065,z+48),-90,9,(235,185,45))
 # Non-graphic stains and disorganized tools suggest an interrupted procedure.
 box('Table_Wear',(-2320,6540,z+111),(60,95,.4),rust,'Wear',collision=False)
 for k in range(5):
  cylinder('Abandoned_Tool_'+str(k),(-2255+k*20,7070,z+104),4,28,steel,'Abandoned_Tools',False,unreal.Rotator(pitch=90,yaw=k*17))
 for k in range(3):box('Procedure_Record_'+str(k),(-1680+k*25,6240,z+90),(25,18,.3),paper,'Abandoned_Tools',yaw=k*15,collision=False)
 for i,x in enumerate([-2500,-1500]):luminaire('Clinical_Overhead_'+str(i),x,6830,z+435)
 point('Restrained_Emergency_Light',(-1220,7040,z+285),240,(1,.025,.015),260)
 text('Room_ID','12 / SURGERY & AUTOPSY\nSTERILE AREA',(-1900,6030,z+360),90,23)
 finish_room((-1280,6500,355),175)
except Exception:r['error']=traceback.format_exc()
open(R+'phase6-room12-construction.json','w').write(json.dumps(r,indent=2))
