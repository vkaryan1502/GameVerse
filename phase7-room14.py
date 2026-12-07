import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='14'
try:
 exec(compile(open(R+'phase7-lib.py').read(),R+'phase7-lib.py','exec'));assert not any(a.get_actor_label().startswith('R14_') for a in s.get_all_level_actors());z=0
 for a in s.get_all_level_actors():
  if isinstance(a,unreal.PointLight) and str(a.get_folder_path())=='Underground_City/Interior_Lighting/Rooms/Lower_Central_Chamber' and a.get_actor_location().x<1098:a.point_light_component.set_intensity(750);a.point_light_component.set_light_color(unreal.LinearColor(.8,.67,.45,1))
 for name,x,y,wid,dep in [('Repair_Bench',50,6420,300,80),('Assembly_Bench',500,7070,460,100)]:
  box(name+'_Top',(x,y,84),(wid,dep,8),wood,'Workbenches')
  for dx in [-wid*.34,wid*.34]:
   box(name+'_Pedestal_'+str(dx),(x+dx,y,40),(70,dep-10,80),dark,'Drawers')
   for h in [25,50,72]:box(name+'_Drawer_'+str(dx)+'_'+str(h),(x+dx,y+(dep/2+2 if name=='Repair_Bench' else -dep/2-2),h),(60,3,3),steel,'Drawers',collision=False)
 box('North_Toolboard',(50,6320,210),(320,18,190),dark,'Tool_Racks')
 for i,x in enumerate([-65,-20,25,70,115,160]):
  box('Rack_Handle_'+str(i),(x,6332,190),(8,5,66),steel,'Tool_Racks',collision=False)
  mesh('Rack_Ring_'+str(i),torus,(x,6337,226),(.26,.26,.12),steel,'Tool_Racks',collision=False,rot=unreal.Rotator(pitch=90,yaw=90))
 box('South_Toolboard',(500,7170,210),(480,12,180),dark,'Tool_Racks')
 for i,x in enumerate([340,420,500,580,660]):
  box('Hammer_Handle_'+str(i),(x,7161,186),(8,5,64),wood,'Tool_Racks',collision=False)
  box('Hammer_Head_'+str(i),(x,7161,221),(40,8,18),steel,'Tool_Racks',collision=False)
 cylinder('Drill_Column',(100,6420,88),12,100,steel,'Small_Machinery')
 box('Drill_Motor',(100,6420,190),(60,55,40),dark,'Small_Machinery')
 cylinder('Drill_Bit',(100,6420,140),5,35,steel,'Small_Machinery',False)
 box('Drill_Table',(100,6420,130),(80,55,6),steel,'Small_Machinery')
 box('Bench_Vise',(-60,6440,100),(70,45,32),steel,'Small_Machinery')
 for y in [6390,6550]:
  for x in [1030,1080]:box('Shelf_Post_'+str(x)+'_'+str(y),(x,y,125),(6,6,250),steel,'Parts_Shelves')
 for i,h in enumerate([35,105,175,240]):
  box('Parts_Shelf_'+str(i),(1055,6470,h),(60,180,6),steel,'Parts_Shelves')
  for k,y in enumerate([6415,6470,6525]):
   box('Parts_Bin_'+str(i)+'_'+str(k),(1055,y,h+22),(45,42,38),dark,'Spare_Parts')
   box('Bin_Label_'+str(i)+'_'+str(k),(1029,y,h+25),(2,26,10),paper,'Spare_Parts',collision=False)
 for k in range(3):mesh('Spare_Bearing_'+str(k),torus,(430+k*60,7070,89),(.4,.4,.2),steel,'Spare_Parts',collision=False)
 cylinder('Task_Lamp_Base',(165,6420,89),22,4,steel,'Task_Lighting');cylinder('Task_Lamp_Stem',(165,6420,93),4,50,steel,'Task_Lighting');box('Task_Lamp_Head',(165,6420,146),(45,25,12),dark,'Task_Lighting');box('Task_Lamp_Diffuser',(165,6420,139),(37,19,2),white,'Task_Lighting',collision=False)
 point('Bench_Light',(165,6420,135),180,(1,.75,.42),260)
 luminaire('Workshop_Ceiling',580,6650,425)
 text('Room_ID','14 / TOOLS & REPAIR',(100,6328,370),90,22,(235,185,75))
 finish_room((660,6470,175),110)
except Exception:r['error']=traceback.format_exc()
open(R+'phase7-room14-construction.json','w').write(json.dumps(r,indent=2))
