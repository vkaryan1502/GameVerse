import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='18'
try:
 exec(compile(open(R+'phase8-lib.py').read(),R+'phase8-lib.py','exec'));assert not any(a.get_actor_label().startswith('R18_') for a in s.get_all_level_actors());concrete=unreal.load_asset(folder+'M_Facility_Wall_WorldScale')
 for a in s.get_all_level_actors():
  if isinstance(a,unreal.PointLight) and str(a.get_folder_path())=='Underground_City/Interior_Lighting/Rooms/Lower_Central_Chamber' and a.get_actor_location().x>1120:a.point_light_component.set_intensity(600);a.point_light_component.set_light_color(unreal.LinearColor(.65,.58,.48,1))
 existing_door('Lower_Exit_Gate',(1110,7470,0),90,320,320,False)
 for x in [385,1835]:box('Gate_Reinforced_Wing_'+str(x),(x,7470,250),(1130,40,500),concrete,'Gate_Structure')
 box('Gate_Header',(1110,7470,410),(320,40,180),dark,'Gate_Structure')
 for x in [675,1545]:
  box('Concrete_Buttress_'+str(x),(x,7410,250),(110,100,500),concrete,'Structural_Supports')
  for i in range(6):
   a=box('Hazard_Band_'+str(x)+'_'+str(i),(x,7358,60+i*38),(100,3,12),yellow,'Hazard_Markings',collision=False);a.set_actor_rotation(unreal.Rotator(pitch=20),False)
  box('Gate_Light_Housing_'+str(x),(x,7352,355),(45,18,70),dark,'Emergency_Lighting')
  box('Gate_Emergency_Lens_'+str(x),(x,7340,355),(32,3,50),red,'Emergency_Lighting',collision=False)
  point('Gate_Emergency_Fill_'+str(x),(x,7310,335),340,(1,.035,.015),360)
 text('Gate_Main_Sign','LOWER TRANSIT / SECTOR EXIT',(1110,7447,435),-90,23,(240,180,65))
 text('Gate_Warning','CONTROLLED ACCESS / KEEP CLEAR',(1110,7446,370),-90,13)
 text('Gate_Reverse_Sign','FACILITY / RE-ENTRY',(1110,7495,430),90,20)
 box('Approach_Grate_Bed',(1110,7310,1),(520,180,2),dark,'Floor_Grates',collision=False)
 for i in range(26):box('Approach_Grate_Bar_'+str(i),(860+i*20,7310,3),(6,180,2),steel,'Floor_Grates',collision=False)
 box('Electrical_Panel',(2380,6930,205),(28,200,200),dark,'Electrical_Panels')
 for i in range(5):box('Electrical_Vent_'+str(i),(2363,6930,150+i*24),(3,165,7),steel,'Electrical_Panels',collision=False)
 box('Access_Control_Display',(2360,6580,185),(22,140,180),dark,'Access_Control')
 box('Access_Control_Screen',(2346,6580,205),(3,110,90),cyan,'Access_Control',collision=False)
 text('Access_Control_Label','TRANSIT AUTHORIZATION\nGATE READY',(2341,6580,178),180,11)
 for x in [2320,2260]:pipe_between('Power_Feeder_'+str(x),(x,6390,435),(x,7330,435),12,steel,'Services')
 for j,y in enumerate([6540,7070]):luminaire('Transit_Ceiling_'+str(j),1785,y,430)
 text('Route_Sign','18 / LOWER EXIT\nSERVICE TUNNEL ACCESS',(1785,6330,355),90,21,(235,185,75))
 finish_room((1650,7100,175),125)
except Exception:r['error']=traceback.format_exc()
open(R+'phase8-room18-construction.json','w').write(json.dumps(r,indent=2))
