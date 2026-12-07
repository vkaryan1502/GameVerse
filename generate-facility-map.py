from PIL import Image,ImageDraw,ImageFont
import json,math
R='C:/Users/vk285/Documents/New folder/'
A=json.load(open(R+'map-gate-before.json'));S=2;W,H=1400,1100
im=Image.new('RGB',(W*S,H*S),(9,17,24));d=ImageDraw.Draw(im)
def font(n,bold=False):return ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if bold else 'segoeui.ttf'),n*S)
def text(p,t,n=18,fill='#bbced7',bold=False,anchor=None):d.text(tuple(v*S for v in p),t,font=font(n,bold),fill=fill,anchor=anchor)
def rect(box,fill,outline=None,width=1):d.rectangle(tuple(round(v*S) for v in box),fill=fill,outline=outline,width=width*S)
scale=.058;ox,oy=90,104
def pt(x,y):return (ox+(x+3600)*scale,oy+(y+7500)*scale)
text((40,25),'SHADOW ESCAPE',19,'#7ca1af',True);text((40,52),'UNDERGROUND RESEARCH FACILITY',31,'#edf5f8',True);text((1358,42),'M  /  CLOSE MAP',19,'#f0c57b',True,anchor='ra')
rect((38,94,665,1060),'#0c1821','#24404e',2)
for a in A:
 n=a['label'];lo=a['min'];hi=a['max']
 if not n.startswith(('Floor_','Stair_')):continue
 x,y=pt(lo[0],lo[1]);xx,yy=pt(hi[0],hi[1]);col='#385361' if lo[2]<300 else '#42616e' if lo[2]<600 else '#4c707b'
 rect((x,y,xx,yy),'#9b7847' if n.startswith('Stair_') else col)
for a in A:
 if not a['label'].startswith(('Wall_','Facility_Partition','R18_Gate_Reinforced_Wing','R18_Gate_Header')):continue
 # Door headers are above passage, so omit in plan.
 if 'Header' in a['label'] or a['min'][2]>1000:continue
 lo=a['min'];hi=a['max'];x,y=pt(lo[0],lo[1]);xx,yy=pt(hi[0],hi[1]);rect((x,y,max(x+1,xx),max(y+1,yy)),'#9fc0c9')
rooms=[('01','Main Entrance / Central Hall',-1530,-5310),('02','Ritual / Research Chamber',1140,-5310),('03','Observation / Experiment',-1530,-1740),('04','Small Storage',1920,-3300),('05','Animal Holding / Cages',2070,-1620),('06','Security Control',-1960,1500),('07','Infected Water Laboratory',1740,900),('08','Research Workshop',-800,1500),('09','Office / Records',3540,4530),('10','Dormitory / Staff',-2340,4140),('11','Bathroom / Showers',3540,6000),('12','Surgery / Autopsy',-1890,6630),('13','Utility / Maintenance',780,4980),('14','Tool Workshop',459,6744),('15','Secure Corridors / Type A',-945,0),('16','Service Corridors / Type B',1785,5100),('17','Cells / Isolation',-210,5130),('18','Lower Exit / Gate',1761,6950)]
for num,name,x,y in rooms:
 px,py=pt(x,y);bw=29;rect((px-bw/2,py-12,px+bw/2,py+12),'#10242f','#6d939f');text((px,py),num,15,'#ffffff',True,'mm')
text((710,112),'ROOM DIRECTORY',21,'#f0c57b',True)
for i,(num,name,_,_) in enumerate(rooms):
 y=162+i*39;text((710,y),num,18,'#72c8d8',True);text((760,y),name,19,'#d7e4ea')
text((710,905),'LIVE POSITION',17,'#f0c57b',True);d.ellipse((714*S,946*S,726*S,958*S),fill='#54f5d1');text((743,938),'YOU  -  position updates while open',18)
rect((711,990,739,1000),'#9b7847');text((753,979),'Stairs / elevation change',18)
text((710,1028),'Plan follows the level walls and passageways.',16,'#7d9ba9')
text((58,1038),'NORTH',13,'#7d9ba9',True);text((635,1038),'18 ROOMS',13,'#7d9ba9',True,anchor='ra')
im.save(R+'UndergroundFacilityMap.png')
json.dump({'width':W,'height':H,'origin':[ox,oy],'world_min':[-3600,-7500],'scale':scale,'rooms':[{'id':n,'name':s} for n,s,_,_ in rooms]},open(R+'minimap-layout.json','w'),indent=2)
