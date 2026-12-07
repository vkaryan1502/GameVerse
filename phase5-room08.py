import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='08'
try:
 exec(compile(open(R+'phase5-lib.py').read(),R+'phase5-lib.py','exec'));assert not any(a.get_actor_label().startswith('R08_') for a in s.get_all_level_actors());z=360
 for a in s.get_all_level_actors():
  if isinstance(a,unreal.PointLight) and str(a.get_folder_path())=='Underground_City/Interior_Lighting/Rooms/Left_Middle_Chamber' and a.get_actor_location().x>-1370:
   c=a.point_light_component;c.set_intensity(700);c.set_light_color(unreal.LinearColor(.60,.74,.90,1));c.set_attenuation_radius(680)
 cabinet('Specimen_Refrigerator',-680,825,z,190)
 box('Fridge_Status',(-680,865,z+190),(120,3,18),cyan,'Cold_Storage',collision=False)
 text('Cold_Label','SPECIMEN COLD STORAGE\n4 C / SEALED',(-680,870,z+140),90,13)
 cabinet('Chemical_Cabinet',-1160,825,z,180)
 text('Chemical_Label','REAGENTS',(-1160,867,z+160),90,14,(240,175,40))
 # Long laboratory bench against the east wall, facing the clear centre aisle.
 box('Lab_Bench_Base',(-390,1160,z+43),(80,350,86),dark,'Laboratory_Benches')
 box('Lab_Bench_Top',(-390,1160,z+90),(100,380,8),steel,'Laboratory_Benches')
 for i,y in enumerate([1040,1160,1280]):
  for h in [28,55,78]:box('Drawer_'+str(i)+'_'+str(h),(-442,y,z+h),(4,100,3),steel,'Drawers',collision=False)
  cylinder('Glass_Reagent_Jar_'+str(i),(-390,y,z+95),36,58,glass,'Glassware',False)
  cylinder('Reagent_Lid_'+str(i),(-390,y,z+153),39,5,steel,'Glassware')
  cylinder('Reagent_Core_'+str(i),(-390,y,z+96),18,38,cyan,'Glassware',False)
 console('Research_Computer',-390,1900,z);rotate_group('Research_Computer',-390,1900,90)
 mesh('Research_Chair',unreal.load_asset('/Game/StarterContent/Props/SM_Chair'),(-590,1900,z),(.95,.95,.95),None,'Furniture',yaw=180,collision=False)
 # Instrument bench and compact centrifuge; no microscope asset exists to reuse.
 box('Instrument_Bench_Base',(-1220,1900,z+43),(80,280,86),dark,'Instruments')
 box('Instrument_Bench_Top',(-1220,1900,z+90),(100,300,8),steel,'Instruments')
 cylinder('Centrifuge_Body',(-1220,1880,z+95),68,48,steel,'Instruments')
 cylinder('Centrifuge_Lid',(-1220,1880,z+143),72,7,dark,'Instruments')
 box('Analyser_Body',(-1220,2000,z+120),(60,70,50),dark,'Instruments')
 box('Analyser_Display',(-1188,2000,z+128),(3,45,20),cyan,'Instruments',collision=False)
 # Wall-mounted evacuation records and experiment documentation.
 box('Documentation_Board',(-255,1550,z+220),(18,250,170),dark,'Documentation')
 for i in range(6):
  y=1475+(i%3)*75;h=z+190+(i//3)*65
  box('Pinned_Record_'+str(i),(-267,y,h),(2,56,48),paper,'Documentation',collision=False)
  text('Record_ID_'+str(i),'EXP '+str(110+i),(-270,y,h),180,7,(40,55,60))
 text('Documentation_Header','RESEARCH / EVACUATION LOG',(-270,1550,z+320),180,14)
 for i,y in enumerate([1060,1930]):
  luminaire('Lab_Light_'+str(i),-850,y,z+435)
  point('Instrument_Fill_'+str(i),(-550,y,z+210),400,(.12,.38,.75),360)
 cylinder('Reagent_Service_Line',(-310,810,z+415),12,1350,steel,'Services',False,unreal.Rotator(pitch=90,yaw=90))
 # Loose records and an open sample case imply a rushed evacuation, off the through-route.
 box('Evacuation_Case',(-570,2060,z+22),(90,70,44),dark,'Evacuation_Evidence',yaw=14)
 box('Evacuation_Case_Lid',(-570,2110,z+7),(92,60,5),steel,'Evacuation_Evidence',yaw=14,collision=False)
 for i in range(4):box('Loose_Research_Record_'+str(i),(-570+i*28,1760+i*16,z+1),(26,18,.3),paper,'Evacuation_Evidence',yaw=i*17,collision=False)
 text('Room_ID','08 / RESEARCH WORKSHOP',(-850,748,z+350),90,21)
 finish_room((-900,2150,535),-90)
except Exception:r['error']=traceback.format_exc()
open(R+'phase5-room08-construction.json','w').write(json.dumps(r,indent=2))
