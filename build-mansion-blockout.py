import json,math,pathlib,traceback
import unreal as u

root=pathlib.Path('C:/Users/vk285/Documents/New folder')
report={}
sub=u.get_editor_subsystem(u.EditorActorSubsystem)
levels=u.get_editor_subsystem(u.LevelEditorSubsystem)
ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
world=ed.get_editor_world()
assert world.get_path_name().startswith('/Game/Maps/LVL_LuxuryMansionEstate.')
seed,=sub.get_all_level_actors()
assert isinstance(seed,u.DynamicMeshActor) and seed.get_actor_label()=='Box'
seed_bounds=seed.get_actor_bounds(False)[1]
assert all(abs(v-50)<0.05 for v in (seed_bounds.x,seed_bounds.y,seed_bounds.z))
specs=[]
def box(folder,name,x,y,z,dx,dy,dz,yaw=0):
 if min(dx,dy,dz)>0.001:specs.append((folder,name,x,y,z,dx,dy,dz,yaw))
def rect(folder,name,r,top,thick=.26):
 a,b,c,d=r
 box(folder,name,(a+b)/2,(c+d)/2,top-thick,b-a,d-c,thick)
def line(folder,name,axis,fixed,lo,hi,z,height,thick):
 if axis=='H':box(folder,name,(lo+hi)/2,fixed,z,hi-lo,thick,height)
 else:box(folder,name,fixed,(lo+hi)/2,z,thick,hi-lo,height)
def cut(r,h):
 x0,x1,y0,y1=r; a,b,c,d=h
 a,b,c,d=max(x0,a),min(x1,b),max(y0,c),min(y1,d)
 if a>=b or c>=d:return [r]
 return [v for v in [(x0,a,y0,y1),(b,x1,y0,y1),(a,b,y0,c),(a,b,d,y1)] if v[0]<v[1] and v[2]<v[3]]

G={
'Grand foyer':(-12,16,-15,0),'West gallery':(-16,-12,-15,22),'East security corridor':(12,16,0,22),
'Study office':(-32.5,-16,-15,-7),'Powder room':(-24,-16,-7,-3),'Study alcove':(-32.5,-24,-7,-3),
'Music room':(-32.5,-16,-3,7),'Library':(-32.5,-16,7,18),
'Guest bedroom':(-32.5,-21,18,35),'Guest hall':(-21,-16,18,27),'Guest bathroom':(-21,-16,27,35),
'Family room':(-16,-1,22,35),'Dining room':(-1,12,22,35),'Kitchen':(12,25,22,35),
'Media room':(16,25,-4,6),'Target vault':(16,25,6,16),'CCTV control':(16,25,16,22),
'Garage':(16,32.5,-15,-4),'Service corridor':(25,28.5,-4,35),'Service lobby':(28.5,32.5,-4,5),
'Storage':(28.5,32.5,5,15),'Laundry':(28.5,32.5,15,25),'Pantry':(28.5,32.5,25,35),
'Courtyard':(-12,12,0,22)}
U={
'South stair gallery':(-12,12,-15,0),'West courtyard gallery':(-16,-12,-15,25),
'East courtyard gallery':(12,16,-15,25),'North suite gallery':(-12,12,22,25),
'Additional lounge':(-30,-16,-15,-5),'Bedroom 3 bath':(-30,-16,-5,3),'Bedroom 3':(-30,-16,3,21),
'West suite vestibule':(-30,-16,21,25),'Bedroom 3 dressing':(-30,-16,25,35),
'Guest lounge':(16,30,-15,-5),'Bedroom 4 bath':(16,30,-5,3),'Bedroom 4':(16,30,3,21),
'East suite vestibule':(16,30,21,25),'Bedroom 4 dressing':(16,30,25,35),
'Master bedroom':(-16,2,25,35),'Walk-in closet':(2,9,25,35),'Master bathroom':(9,16,25,35)}
B={
'Basement hall':(-6,6,-13,26),'Storage':(-24,-6,14,26),'Wine cellar':(-24,-6,1,14),
'Utility electrical':(-24,-6,-13,1),'Armory':(6,24,15,26),'Safe room':(6,24,9,15),
'Archive records':(6,24,-2,9),'Maintenance':(6,24,-13,-2)}
courtyard=(-12,12,0,22)
up=(-8.9,-5.9,-11,-2.0)
down=(2,5.1,-12,-3.2)
gz=.6; uz=4.85; bz=-3.2

def floor_plan(folder,rooms,z,height,links,exits,holes=(),open_void=False):
 links={frozenset(p) for p in links}
 xs=sorted({v for a,b,c,d in rooms.values() for v in (a,b)})
 ys=sorted({v for a,b,c,d in rooms.values() for v in (c,d)})
 pieces={}
 for name,r in rooms.items():
  a,b,c,d=r
  f=folder+'/'+name
  slabs=[r]
  for h in holes:slabs=[p for slab in slabs for p in cut(slab,h)]
  for i,s in enumerate(slabs):rect(f,f'{name} slab {i+1}',s,z)
  for axis,fixed,lo,hi,grid in [('H',c,a,b,xs),('H',d,a,b,xs),('V',a,c,d,ys),('V',b,c,d,ys)]:
   spans=[v for v in grid if lo<=v<=hi]
   for s,t in zip(spans,spans[1:]):pieces.setdefault((axis,fixed,s,t),[]).append(name)
 groups={}
 for (axis,fixed,lo,hi),names in pieces.items():
  key=(axis,fixed,tuple(sorted(names)))
  groups.setdefault(key,[]).append((lo,hi))
 done=set()
 actual=[]
 for (axis,fixed,names),spans in groups.items():
  merged=[]
  for lo,hi in sorted(spans):
   if merged and abs(merged[-1][1]-lo)<.001:merged[-1]=(merged[-1][0],hi)
   else:merged.append((lo,hi))
  for lo,hi in merged:
   name=names[0]
   f=folder+'/'+name
   outer=len(names)==1
   edge=frozenset(names)
   thick=.3 if outer else .22
   courtyard_edge=open_void and outer and ((axis=='H' and fixed in (0,22) and -12<=lo<hi<=12) or (axis=='V' and fixed in (-12,12) and 0<=lo<hi<=22))
   if courtyard_edge:
    line(folder+'/Courtyard guard',name+' courtyard parapet',axis,fixed,lo,hi,z,1.1,.2)
    continue
   openings=[]
   if edge in links and edge not in done and hi-lo>1.65:
    width=min(2.15 if any('gallery' in n or 'corridor' in n for n in names) else 1.55,hi-lo-.32)
    center=(lo+hi)/2
    openings.append((center-width/2,center+width/2,0,2.35))
    actual.append(list(names));done.add(edge)
   if outer:
    for room,ax,wall,center,width,h in exits:
     if name==room and axis==ax and fixed==wall and lo<=center-width/2 and center+width/2<=hi:
      openings.append((center-width/2,center+width/2,0,h))
   if outer and not openings and hi-lo>3.7 and folder!='03 Basement':
    n=max(1,int((hi-lo)/4.9))
    for i in range(n):
     center=lo+(i+.5)*(hi-lo)/n
     openings.append((center-.86,center+.86,1.02,2.64))
   cursor=lo
   for k,(a,b,sill,head) in enumerate(sorted(openings)):
    line(f,name+f' wall pier {axis} {fixed} {cursor}',axis,fixed,cursor,a,z,height,thick)
    line(f,name+f' opening header {axis} {fixed} {k}',axis,fixed,a,b,z+head,height-head,thick)
    if sill:line(f,name+f' window sill {axis} {fixed} {k}',axis,fixed,a,b,z,sill,thick)
    cursor=b
   line(f,name+f' wall {axis} {fixed} {cursor}',axis,fixed,cursor,hi,z,height,thick)
 assert done==links,sorted([sorted(x) for x in links-done])
 seen={next(iter(rooms))}
 while True:
  after=seen|{n for a in actual if seen.intersection(a) for n in a}
  if after==seen:break
  seen=after
 assert seen==set(rooms),sorted(set(rooms)-seen)
 return actual

gl=[('Grand foyer','West gallery'),('Grand foyer','Media room'),('Grand foyer','Courtyard'),('West gallery','Courtyard'),('East security corridor','Courtyard'),
    ('West gallery','Study office'),('Study office','Study alcove'),('West gallery','Powder room'),('West gallery','Music room'),('West gallery','Library'),
    ('West gallery','Guest hall'),('Guest hall','Guest bedroom'),('Guest hall','Guest bathroom'),('West gallery','Family room'),
    ('Family room','Dining room'),('Dining room','Courtyard'),('Dining room','Kitchen'),('Kitchen','East security corridor'),
    ('East security corridor','Media room'),('East security corridor','Target vault'),('East security corridor','CCTV control'),
    ('Media room','Garage'),('Media room','Service corridor'),('Kitchen','Service corridor'),
    ('Service corridor','Service lobby'),('Service corridor','Storage'),('Service corridor','Laundry'),('Service corridor','Pantry')]
ul=[('South stair gallery','West courtyard gallery'),('South stair gallery','East courtyard gallery'),('West courtyard gallery','North suite gallery'),
    ('East courtyard gallery','North suite gallery'),('West courtyard gallery','Additional lounge'),('West courtyard gallery','Bedroom 3'),
    ('Bedroom 3','Bedroom 3 bath'),('West courtyard gallery','West suite vestibule'),('West suite vestibule','Bedroom 3 dressing'),
    ('East courtyard gallery','Guest lounge'),('East courtyard gallery','Bedroom 4'),('Bedroom 4','Bedroom 4 bath'),
    ('East courtyard gallery','East suite vestibule'),('East suite vestibule','Bedroom 4 dressing'),
    ('North suite gallery','Master bedroom'),('Master bedroom','Walk-in closet'),('Walk-in closet','Master bathroom')]
bl=[('Basement hall',n) for n in B if n!='Basement hall']
def stairs(folder,name,r,low,high,n):
 x0,x1,y0,y1=r
 for i in range(n):
  a=y0+(y1-y0)*i/n; b=y0+(y1-y0)*(i+1)/n
  rect(folder,f'{name} tread {i+1:02}',(x0,x1,a,b),low+(high-low)*(i+1)/n,(high-low)*(i+1)/n)
 for x in [x0-.09,x1+.09]:
  box(folder,name+' opening guard',x,(y0+y1)/2,high,.18,y1-y0,1.05)
def ring(folder,name,x,y,z,r,width,height,n=24):
 length=2*r*math.tan(math.pi/n)+.02
 for i in range(n):
  angle=2*math.pi*i/n
  box(folder,f'{name} {i+1:02}',x+r*math.cos(angle),y+r*math.sin(angle),z,length,width,height,math.degrees(angle)+90)
def feature_disk(folder,name,x,y,z,r,h,n=19):
 for i in range(n):
  a=-r+2*r*i/n; b=-r+2*r*(i+1)/n; m=(a+b)/2
  box(folder,f'{name} strip {i+1:02}',x,y+m,z,2*math.sqrt(r*r-m*m),b-a,h)

def site():
 f='00 Estate'
 pool=(-13.5,15.5,39.5,47.0)
 land=[(-60,60,-50,50)]
 for gap in [(-32.5,32.5,-15,35),pool]:land=[p for r in land for p in cut(r,gap)]
 for i,r in enumerate(land):rect(f+'/Site grade',f'Estate grade slab {i+1}',r,0,.5)
 rect(f+'/Roads','Public road',(-72,72,-61,-53),.025,.25)
 rect(f+'/Roads','Front sidewalk',(-72,72,-53,-50),.09,.18)
 rect(f+'/Roads','Main entrance lane',(-4.5,4.5,-53,-34),.12,.22)
 rect(f+'/Roads','Service road',(48,55,-50,47),.10,.2)
 rect(f+'/Roads','Garage apron',(16,32.5,-24,-15),.10,.22)
 rect(f+'/Roads','Garage exit lane',(30,52,-24,-18),.10,.22)
 for name,r in [('West garden',(-56,-35,-38,34)),('East garden',(35,47,-39,34)),('BBQ outdoor dining',(-43,-20,37,47)),('Gazebo platform',(30,38,39,47))]:
  rect(f+'/Garden zones',name,r,.12,.2)
 for x in [30.3,37.7]:
  for y in [39.3,46.7]:
   box(f+'/Garden zones','Gazebo structural post',x,y,.12,.3,.3,2.75)
 rect(f+'/Garden zones','Gazebo canopy',(30,38,39,47),3.07,.2)
 for r in cut((-19,21,36.5,49),pool):rect(f+'/Swimming pool','Pool deck',r,.15,.3)
 rect(f+'/Swimming pool','Pool basin bottom',pool,-1.65,.35)
 for x in [-13.5,15.5]:line(f+'/Swimming pool','Pool retaining side','V',x,39.5,47,-1.65,1.8,.28)
 for y in [39.5,47]:line(f+'/Swimming pool','Pool retaining end','H',y,-13.5,15.5,-1.65,1.8,.28)
 for i in range(6):rect(f+'/Swimming pool',f'Pool access step {i+1}',(11,14,40+i*.34,40+(i+1)*.34),.15-(i+1)*.30,.35)
 feature_disk(f+'/Drive court','Drive court',0,-31,.055,14,.065)
 ring(f+'/Drive court','Driveway fountain rim',0,-31,.12,3.3,.35,.55)
 feature_disk(f+'/Drive court','Driveway fountain base',0,-31,.12,3.28,.17,13)
 ring('01 Ground Floor/Courtyard','Courtyard fountain rim',0,11,.6,2.6,.28,.52,20)
 feature_disk('01 Ground Floor/Courtyard','Courtyard fountain base',0,11,.60,2.55,.16,13)
 for side,fixed,segments in [('H',-50,[(-60,-4.5),(4.5,48),(55,60)]),('H',50,[(-60,60)]),('V',-60,[(-50,50)]),('V',60,[(-50,35),(42,50)])]:
  for lo,hi in segments:
   line(f+'/Boundary','Boundary wall base',side,fixed,lo,hi,0,1.55,.38)
   line(f+'/Boundary','Boundary fence top rail',side,fixed,lo,hi,2.13,.16,.20)
   count=max(1,math.ceil((hi-lo)/3))
   for i in range(count+1):
    t=lo+(hi-lo)*i/count
    x,y=(t,fixed) if side=='H' else (fixed,t)
    box(f+'/Boundary','Fence upright',x,y,1.55,.22,.22,.74)
 for label,x,y in [('Main gate west jamb',-4.6,-50),('Main gate east jamb',4.6,-50),('Service gate south jamb',60,35),('Service gate north jamb',60,42),('Garage exit west jamb',48,-50),('Garage exit east jamb',55,-50)]:
  box(f+'/Boundary',label,x,y,0,.85,.85,2.85)
 rect(f+'/Roads','Service gate link',(55,63,35,42),.10,.21)
 gh=(6,13,-49.8,-44.8);rect(f+'/Gatehouse','Gatehouse base',gh,.20)
 for y in [-49.8,-44.8]:line(f+'/Gatehouse','Gatehouse facade','H',y,6,13,.20,2.8,.22)
 line(f+'/Gatehouse','Gatehouse east wall','V',13,-49.8,-44.8,.20,2.8,.22)
 for a,b in [(-49.8,-48.3),(-46.8,-44.8)]:line(f+'/Gatehouse','Gatehouse west jamb','V',6,a,b,.20,2.8,.22)
 line(f+'/Gatehouse','Gatehouse doorway head','V',6,-48.3,-46.8,2.4,.6,.22)
 rect(f+'/Gatehouse','Gatehouse roof',gh,3.23)
 for x in [-69,68]:
  rect(f+'/Neighbor lots','Neighbor property grade',(x-7,x+7,-49,49),0,.25)
  line(f+'/Neighbor lots','Neighbor lot rear boundary','H',49,x-7,x+7,0,1.8,.3)
  line(f+'/Neighbor lots','Neighbor lot separator','H',-15,x-7,x+7,0,1.8,.3)
  line(f+'/Neighbor lots','Neighbor far boundary','V',x+(-7 if x<0 else 7),-49,49,0,1.8,.3)
 for i in range(4):
  rect(f+'/Entry stairs',f'Mansion entry tread {i+1}',(-3.9,3.9,-16.6+i*.4,-16.2+i*.4),.15*(i+1),.16)
 rect(f+'/Roads','Entry walkway',(-3.9,3.9,-21,-16.6),.035,.13)

def build():
 ground=floor_plan('01 Ground Floor',G,gz,4,gl,[('Grand foyer','H',-15,0,4.6,3.1),('Garage','H',-15,24.25,10.5,3.05),('Garage','V',32.5,-9.5,4.1,2.65),('Service corridor','H',35,26.75,2,2.5),('Family room','H',35,-8.5,2.8,2.55),('Dining room','H',35,5.5,2.6,2.55)],(down,))
 upper=floor_plan('02 First Floor',U,uz,3.5,ul,[],(up,),True)
 basement=floor_plan('03 Basement',B,bz,3.5,bl,[])
 stairs('01 Ground Floor/Foyer stair','Foyer to first floor',up,gz,uz,24)
 stairs('03 Basement/Basement stair','Basement to foyer',down,bz,gz,22)
 site()
 report['planned_boxes']=len(specs)
 report['rooms']={'ground':list(G),'first':list(U),'basement':list(B)}
 report['open_internal_connections']=[len(ground),len(upper),len(basement)]
 report['built']=0
 for index,(folder,label,x,y,z,dx,dy,dz,yaw) in enumerate(specs):
  a=sub.duplicate_actor(seed,world,u.Vector()) if index else seed
  assert a,f'Duplication failed at {label}'
  a.set_actor_rotation(u.Rotator(yaw=yaw),False)
  a.set_actor_scale3d(u.Vector(dx,dy,dz))
  a.set_actor_location(u.Vector(x*100,y*100,z*100),False,False)
  a.set_actor_label(label)
  a.set_folder_path(folder)
  c=a.get_dynamic_mesh_component()
  c.set_collision_profile_name('BlockAll')
  c.enable_complex_as_simple_collision()
  report['built']+=1
 sub.set_selected_level_actors([])
 ed.set_level_viewport_camera_info(u.Vector(9300,-11900,14800),u.Rotator(pitch=-47,yaw=126))
 u.SystemLibrary.execute_console_command(world,'viewmode unlit')
 assert levels.save_current_level()
 report['saved']=True
 report['map']=world.get_path_name()
try:build()
except Exception:
 report['error']=traceback.format_exc()
 raise
finally:(root/'Mansion_Blockout_Result.json').write_text(json.dumps(report,indent=2))

