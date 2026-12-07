import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='09'
try:
 exec(compile(open(R+'phase6-lib.py').read(),R+'phase6-lib.py','exec'));assert not any(a.get_actor_label().startswith('R09_') for a in s.get_all_level_actors());z=0
 retune('Lower_Right_North',850,(.85,.62,.37))
 for name,x,y,angle in [('Primary_Desk',3540,4260,0),('Records_Desk',3900,4810,180)]:
  console(name,x,y,z);rotate_group(name,x,y,angle)
  a=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='R09_'+name+'_Worktop');a.static_mesh_component.set_material(0,wood)
  yy=y+180 if angle==0 else y-180;mesh(name+'_Chair',unreal.load_asset('/Game/StarterContent/Props/SM_Chair'),(x,yy,z),(.95,.95,.95),None,'Furniture',yaw=-90 if angle==0 else 90,collision=False)
 cabinet('Filing_Cabinet_A',3080,4180,z,160);cabinet('Filing_Cabinet_B',3260,4180,z,160)
 for x in [3080,3260]:
  for h in [45,95,145,195]:box('File_Drawer_'+str(x)+'_'+str(h),(x,4217,h),(140,3,4),dark,'Records',collision=False)
 for y in [4280,4580]:
  for x in [4070,4130]:box('Bookcase_Upright_'+str(x)+'_'+str(y),(x,y,125),(8,8,250),wood,'Bookcases')
 for level,h in enumerate([25,90,155,220]):
  box('Bookcase_Shelf_'+str(level),(4100,4430,h),(70,320,7),wood,'Bookcases')
  for i in range(10):box('Bound_Record_'+str(level)+'_'+str(i),(4100,4305+i*26,h+25),(45,18,44),paper if i%3==0 else cardboard if i%3==1 else dark,'Records')
 box('Whiteboard_Frame',(3540,4070,250),(420,16,190),dark,'Documentation')
 box('Whiteboard_Surface',(3540,4080,250),(400,3,170),paper,'Documentation',collision=False)
 text('Incident_Heading','INCIDENT REVIEW / TRANSFER HALTED',(3540,4084,294),90,17,(55,65,70))
 text('Incident_Note','WATER SAMPLES: RECHECK\nSTAFF REPORTS - UNRESOLVED',(3540,4084,244),90,13,(120,35,30))
 box('Noticeboard',(4152,4800,245),(15,250,170),wood,'Documentation')
 for i in range(6):
  y=4720+(i%3)*75;h=210+(i//3)*65;box('Pinned_Report_'+str(i),(4142,y,h),(2,55,48),paper,'Documentation',collision=False)
  text('Report_ID_'+str(i),'LOG '+str(21+i),(4139,y,h),180,8,(50,55,60))
 cylinder('Desk_Lamp_Base',(3610,4270,96),24,4,steel,'Practical_Lighting')
 cylinder('Desk_Lamp_Stem',(3610,4270,100),3,35,steel,'Practical_Lighting')
 cylinder('Desk_Lamp_Shade',(3610,4270,132),24,15,dark,'Practical_Lighting')
 cylinder('Desk_Lamp_Diffuser',(3610,4270,130),19,2,white,'Practical_Lighting',False)
 point('Warm_Desk_Light',(3610,4270,145),180,(1,.65,.30),220)
 for k in range(5):box('Research_Paper_'+str(k),(3490+k*16,4270+k*7,96),(26,19,.3),paper,'Research_Papers',yaw=k*13,collision=False)
 box('Archive_Box',(4000,4920,32),(80,70,64),cardboard,'Storage_Boxes')
 text('Room_ID','09 / SCIENTIST OFFICE & RECORDS',(3540,4072,380),90,22,(235,185,105))
 luminaire('Office_Ceiling',3540,4540,435)
 finish_room((3070,4740,175),-25)
except Exception:r['error']=traceback.format_exc()
open(R+'phase6-room09-construction.json','w').write(json.dumps(r,indent=2))
