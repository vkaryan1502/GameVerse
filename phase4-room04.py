import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='04'
try:
 exec(compile(open(R+'phase4-lib.py').read(),R+'phase4-lib.py','exec'));assert not any(a.get_actor_label().startswith('R04_') for a in s.get_all_level_actors());z=540
 retune('Right_Upper_Nook',800,(.85,.58,.30))
 for i,x in enumerate([1600,2170]):
  for dx in [-160,160]:
   for yy in [-28,28]:box('Shelf_Post_'+str(i)+'_'+str(dx)+'_'+str(yy),(x+dx,-3510+yy,z+125),(8,8,250),steel,'Shelving')
  for level,h in enumerate([25,100,175,240]):
   box('Shelf_Deck_'+str(i)+'_'+str(level),(x,-3510,z+h),(345,70,6),steel,'Shelving')
   for k in [-1,0,1]:
    if level%2==0:
     box('Supply_Box_'+str(i)+'_'+str(level)+'_'+str(k),(x+k*93,-3510,z+h+27),(70,53,48),paper,'Supplies')
     box('Packing_Tape_'+str(i)+'_'+str(level)+'_'+str(k),(x+k*93,-3510,z+h+52),(10,54,2),yellow,'Supplies',collision=False)
    else:
     cylinder('Chemical_Drum_'+str(i)+'_'+str(level)+'_'+str(k),(x+k*90,-3510,z+h+4),44,55,dark,'Chemicals')
     cylinder('Drum_Cap_'+str(i)+'_'+str(level)+'_'+str(k),(x+k*90,-3510,z+h+59),44,3,steel,'Chemicals')
  text('Shelf_Label_'+str(i),'MEDICAL SUPPLIES' if i else 'CHEMICAL STORAGE',(x,-3468,z+215),90,14,(230,170,45))
 for i,y in enumerate([-3370,-3220]):
  cylinder('Floor_Barrel_'+str(i),(1450,y,z),68,100,rust,'Barrels')
  cylinder('Barrel_Rim_'+str(i),(1450,y,z+97),72,5,steel,'Barrels')
 box('Medical_Crate',(2200,-3390,z+35),(100,80,70),dark,'Crates')
 box('Medical_Marking',(2200,-3348,z+40),(65,3,12),white,'Crates',collision=False)
 box('Medical_Marking_Vertical',(2200,-3346,z+40),(12,3,50),white,'Crates',collision=False)
 box('Toolbox',(2370,-3220,z+30),(90,110,60),steel,'Tools')
 box('Toolbox_Lid',(2370,-3220,z+63),(94,114,6),dark,'Tools')
 box('Broom_Head',(1460,-3090,z+5),(40,18,10),paper,'Cleaning')
 cylinder('Broom_Handle',(1460,-3090,z+10),4,155,steel,'Cleaning')
 cylinder('Cleaning_Bucket',(1430,-3060,z),36,40,dark,'Cleaning')
 box('Electrical_Panel',(2438,-3450,z+200),(22,100,140),steel,'Electrical')
 text('Electrical_Warning','240 V',(2424,-3450,z+220),180,14,(250,180,35))
 luminaire('Warm_Ceiling',1920,-3310,z+425)
 text('Room_ID','04 / SUPPLIES\nHAZARDOUS MATERIALS',(1920,-3575,z+330),90,22,(240,175,45))
 # A split packing case and loose drum lid imply hurried abandonment.
 box('Damaged_Packing_Case',(1730,-3420,z+20),(75,65,40),paper,'Damage',yaw=12)
 box('Broken_Case_Flap',(1745,-3375,z+8),(70,40,3),paper,'Damage',yaw=28,collision=False)
 cylinder('Discarded_Lid',(1495,-3420,z+2),60,4,steel,'Damage',False)
 finish_room((1920,-3080,710),-90)
except Exception:r['error']=traceback.format_exc()
open(R+'phase4-room04-construction.json','w').write(json.dumps(r,indent=2))
