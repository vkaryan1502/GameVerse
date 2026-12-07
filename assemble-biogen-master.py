import pathlib,json,math,unreal as u,traceback
root=pathlib.Path('C:/Users/vk285/Documents/New folder')
exec(compile((root/'build-biogen-reception.py').read_text(encoding='utf-8-sig').split('\ntry:\n    build()')[0],'biogen helpers','exec'))
report={'placed':{},'sources':{},'missing':[]}
layout=json.loads((root/'Biogen_B2_layout.json').read_text())
imports=json.loads((root/'Biogen_Master_Import.json').read_text())
reception={key:paths[0] for key,paths in json.loads((root/'Biogen-build-result.json').read_text())['imports'].items()}
reception.update(json.loads((root/'Biogen-finish-result.json').read_text())['imports'])
r={row[0][:2]:row for row in layout['rooms'] if 'Support Bay' not in row[0]}
cache={}
def asset(key):
 if key not in cache:
  if key in imports:
   path=imports[key].get('mesh')
  elif key in reception:
   path=reception[key]
  elif key.startswith('starter/'):
   path='/Game/StarterContent/'+key.removeprefix('starter/')
  else:
   path=f'/Game/Art/PolyHaven/{key}/SM_{key}'
  if path:
   cache[key]=get(path)
   report['sources'][key]=cache[key].get_path_name()
  else:
   report['missing'].append(key)
   cache[key]=None
 return cache[key]
def put(group,key,label,x,y,z=None,size=None,yaw=0,mat=None):
 if z is None:z=r[group][5]
 a=asset(key)
 if not a:return
 a=mesh(a,label,group,x,y,z,size,yaw,mat)
 a.set_folder_path('Biogen Environment/'+group)
 return a
def textmark(group,label,value,x,y,z,yaw=90,size=19):
 a=actors.spawn_actor_from_class(u.TextRenderActor,u.Vector(x,y,z),u.Rotator(yaw=yaw))
 a.set_actor_label(label)
 a.set_folder_path('Biogen Environment/'+group)
 c=a.text_render
 c.set_text(value); c.set_world_size(size); c.set_horizontal_alignment(u.HorizTextAligment.EHTA_CENTER)
 c.set_text_render_color(u.Color(46,102,135,255))
def fixture(group,label,x,y,z,size=(60,60,30)):
 return put(group,'starter/Props/SM_Lamp_Ceiling',label,x,y,z,size)
def work(group,label,x,y,yaw=0,scope=False):
 z=r[group][5]
 put(group,'metal_office_desk',label,x,y,z,(188,76,84),yaw)
 for key,dx,dy,sz in [('desktop_monitor',-33,8,(52,18,40))]:
  xx=x+dx*math.cos(math.radians(yaw))-dy*math.sin(math.radians(yaw))
  yy=y+dx*math.sin(math.radians(yaw))+dy*math.cos(math.radians(yaw))
  a=put(group,key,label+' display',xx,yy,z+84,sz,yaw+180)
  if a:
   c=a.static_mesh_component
   m=u.load_asset('/Game/ResearchFacility/Materials/M_Biogen_Surveillance')
   for i in range(c.get_num_materials()):
    if c.get_material(i) and 'screen' in c.get_material(i).get_name().lower() and m:c.set_material(i,m)
 if scope:
  xx=x+51*math.cos(math.radians(yaw)); yy=y+51*math.sin(math.radians(yaw))
  put(group,'scope',label+' microscope',xx,yy,z+84,None,yaw+180)
  put(group,'flasks',label+' glassware',x,y,z+84,(30,19,22),yaw)
 dx,dy=70*math.sin(math.radians(yaw)),-70*math.cos(math.radians(yaw))
 put(group,'office_chair',label+' chair',x+dx,y+dy,z,None,yaw+180)
def build():
 assert levels.load_level(level)
 base={a.get_actor_label():a for a in actors.get_all_level_actors()}
 assert 'Visitor reception' in base and '12 Secret Research Chamber floor' in base
 assert not any(str(a.get_folder_path()).startswith('Biogen Environment/') for a in base.values())
 floor='starter/Architecture/Floor_400x400'
 wall='starter/Architecture/Wall_400x400'
 tile=starter('Materials/M_Concrete_Tiles')
 metal=starter('Materials/M_Metal_Brushed_Nickel')
 concrete=starter('Materials/M_Concrete_Panels')
 ceiling=starter('Materials/M_Concrete_Poured')
 # 01 — Entry checkpoint and southern approach.
 end=base.get('01 Main Entrance wall -2450 -240')
 assert end
 assert actors.destroy_actor(end)
 put('01',wall,'Entry overhead lintel',0,-2465,61,(480,30,235),mat=concrete)
 for x in [-255,255]:
  put('01',wall,f'Approach return {x}',x,-2675,-204,(30,450,500),mat=concrete)
 put('01',floor,'South approach deck',0,-2675,-228,(480,450,24),mat=tile)
 roof=put('01',floor,'South approach roof',0,-2675,296,(480,450,24),mat=ceiling)
 roof.set_folder_path('B2 Overhead Geometry')
 src=base['South industrial biparting doors - held open'].static_mesh_component.get_editor_property('static_mesh')
 entry=mesh(src,'B2 main entry sliding portal','01',0,-2450,-240,(480,42,300))
 entry.set_folder_path('Biogen Environment/01')
 entry.static_mesh_component.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
 for x in [-219,219]:
  put('01','industrial_wall_lamp',f'Entrance wall fixture {x}',x,-2550,12,(26,15,35),90 if x<0 else -90)
 put('01','card_reader','Exterior card reader',-215,-2480,-95,(9,6,16))
 textmark('01','Main entry marker','BIOGEN  /  B2 SECURE ENTRY',0,-2490,160,-90,21)
 # 02 — preserve furnished reception and add a side security screen clear of both aisles.
 # 03 — Locker banks to the west, shower bays and changing bench to the north.
 for x in [-915,-802,-689]:
  put('03','locker',f'Staff locker bank {x}',x,2545)
 for x in [-485,-350]:
  put('03','shower',f'Decontamination shower {x}',x,2525)
 put('03','prep','Stainless preparation station',75,2495)
 put('03','medcart','Clean PPE trolley',167,2270)
 put('03','industrial_coffee_table','Changing bench',-693,2405,0,(155,46,48))
 textmark('03','Decon identification','03  /  STAFF DECONTAMINATION',-410,2585,262,-90,22)
 # 04 — Three sleeping bays, desks and individual storage.
 for y in [2090,2440,2810]:
  put('04','bed',f'Staff bunk {y}',-2525,y,0,None,90)
  put('04','locker',f'Bedside storage {y}',-2335,y+88,0,(80,47,168),90)
 work('04','Staff study station',-1750,2880,90)
 put('04','cabinet','Staff common storage',-1770,1910)
 textmark('04','Dormitory identification','04  /  STAFF DORMITORY',-2430,3185,276,-90,21)
 # 05 — Dining sits east of the north/south through route.
 for y in [3850,4200]:
  put('05','dining',f'Mess table {y}',-1440,y)
  for x in [-1530,-1430,-1330]:
   for dy in [-92,92]:
    put('05','SchoolChair_01',f'Dining chair {x} {y+dy}',x,y+dy,0,None,0 if dy<0 else 180)
 for x in [-1050,-868]:
  put('05','prep',f'Mess service counter {x}',x,4510,0,None,180)
 put('05','wall_display','Common area display',-1650,4600,145)
 put('05','industrial_coffee_table','Lounge low table',-1810,4400)
 put('05','modern_arm_chair_01','Lounge seat',-1700,4490,0,None,180)
 textmark('05','Mess identification','05  /  STAFF MESS',-1480,4615,267,-90,24)
 # 06 and 13 — industrial assembly benches with distinct station groupings.
 for code,cx,cy,z in [('06',-2110,-140,0),('13',1850,2100,0)]:
  work(code,'Maintenance dispatch desk',cx+185,cy+245,180)
  put(code,'prep','Central repair workbench',cx,cy,z,(185,77,108))
  for i,dx in enumerate([-285,-115,60]):
   put(code,'steel_frame_shelves_01',f'Parts rack {i+1}',cx+dx,cy+410,z,(125,55,192))
  for dx,dy,key in [(-350,-310,'portable_generator'),(-200,-310,'metal_tool_chest'),(4,-310,'tool_cart'),(174,-316,'propane_tank'),(-240,45,'plastic_crate_01')]:
   put(code,key,'Equipment '+key,cx+dx,cy+dy,z)
  put(code,'power_box_01','Power distribution enclosure',cx-315,cy+400,z+222)
  textmark(code,'Industrial room marker',code+'  /  '+('FACILITY UTILITIES' if code=='06' else 'EQUIPMENT WORKSHOP'),cx,cy+456,z+310,-90,22)
 for i,x in enumerate([1510,1690,1880,2080,2250],1):
  put('13','steel_frame_shelves_01',f'Support bay rack {i}',x,3380,0,(128,55,198))
 work('13','Support bay service desk',2120,2960,180)
 # 07 — clinical bays on west, lab work on east, keep the centre line open.
 for i,(x,y) in enumerate([(1040,6350),(1080,6740)],1):
  put('07','exam',f'Clinical examination bed {i}',x,y,408,None,90)
  put('07','medcart',f'Examination trolley {i}',x+160,y+25)
  fixture('07',f'Examination lamp {i}',x,y,868)
 for y in [6370,6750]:
  work('07',f'Diagnostics station {y}',2140,y,-90,True)
 put('07','cabinet','Sterile instrument cabinet',2045,6965)
 textmark('07','Clinical identification','07  /  MEDICAL RESEARCH',1150,7025,715,-90,21)
 # 08 — remove the single slab only here. Existing modular floor panels form the
 # perimeter, the basin bottom, and the non-colliding water-material carrier.
 assert actors.destroy_actor(base['08 Water Containment floor'])
 def deck(label,x0,x1,y0,y1,z,material):
  return put('08',floor,label,(x0+x1)/2,(y0+y1)/2,z,(x1-x0,y1-y0,24),mat=material)
 for data in [('South service deck',620,2450,4660,4940),('North service deck',620,2450,5380,5680),('West service deck',620,940,4940,5380),('East service deck',2120,2450,4940,5380)]:
  deck(*data,180,tile)
 deck('Basin foundation',940,2120,4940,5380,-18,metal)
 water=get('/Game/StarterContent/Materials/M_Water_Lake')
 w=deck('Water containment surface',940,2120,4940,5380,86,water)
 w.static_mesh_component.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
 for x in [940,2120]:
  put('08',wall,f'Basin longitudinal retaining wall {x}',x,5160,6,(24,440,198),mat=concrete)
 for y in [4940,5380]:
  put('08',wall,f'Basin transverse retaining wall {y}',1530,y,6,(1180,24,198),mat=concrete)
 for y in [4940,5380]:
  for x in [1120,1940]:
   put('08','rail',f'Basin safety rail {x} {y}',x,y,204,(385,25,105))
 for x in [940,2120]:
  put('08','rail',f'Basin return rail {x}',x,5160,204,(415,25,105),90)
 bridge=put('08','catwalk','Inspection catwalk',1525,5160,183,(160,105,445))
 bridge.set_actor_rotation(u.Rotator(roll=90),False)
 o,e=bridge.get_actor_bounds(False)
 bridge.set_actor_location(bridge.get_actor_location()+u.Vector(1525-o.x,5160-o.y,183+e.z-o.z),False,False)
 for x in [805,2290]:
  put('08','ventilation',f'Water service duct {x}',x,5200,656,(96,102,46))
  put('08','portable_generator',f'Pump service equipment {x}',x,4820)
 textmark('08','Water chamber marker','08  /  WATER CONTAINMENT',2240,5655,470,-90,19)
 # 09 — keep centre path between chemical shelving and drum storage.
 for x in [1370,1550,1880,2060]:
  put('09','steel_frame_shelves_01',f'Chemical shelving {x}',x,7940,408,(140,60,195))
 for i,x in enumerate([1370,1485,1910,2025,2110]):
  put('09','Barrel_01' if i%2 else 'Barrel_02',f'Chemical drum {i+1}',x,7550)
 put('09','cabinet','Chemical safety cabinet',2130,7750,408,None,90)
 textmark('09','Chemical identification','09  /  CHEMICAL STORAGE',1700,8005,700,-90,21)
 # 10 — four work areas around a clear connection to the main research bridge.
 for x,y,yaw in [(410,8900,90),(410,9200,90),(1100,9100,-90),(1100,8700,-90)]:
  work('10',f'Virus research station {x} {y}',x,y,yaw,True)
 for x in [590,785,985]:
  put('10','cabinet',f'Sample storage cabinet {x}',x,9310)
 put('10','pod','Secondary lab sample isolation',1240,8320,408,(132,225,150),90)
 textmark('10','Secondary lab identification','10  /  VIRUS RESEARCH',795,9365,715,-90,24)
 # 11 — parallel glazed specimen rows flank the central aisle.
 for i,y in enumerate([5520,5890,6260],1):
  for side,x in [('West',-2200),('East',-925)]:
   put('11','pod',f'{side} observation enclosure {i}',x,y,204,(140,150,224))
 for x in [-2100,-980]:
  work('11',f'Observation desk {x}',x,6630,180,True)
 put('11','exam','Veterinary examination station',-1910,5800,204,None,90)
 textmark('11','Animal lab identification','11  /  ANIMAL OBSERVATION',-1540,6785,490,-90,25)
 # 12 — sourced circular ring and glazed central installation.
 center=(-1510,8110)
 put('12','ring','Circular containment platform',*center,408,(670,670,30))
 put('12','tank','Central specimen containment installation',*center,408,(205,223,365))
 for x,y,yaw in [(-2200,7760,90),(-2220,8360,90),(-822,7790,-90),(-825,8630,-90),(-1540,8795,0)]:
  work('12',f'Core control {x} {y}',x,y,yaw,True)
 for x in [-1970,-1120]:
  put('12','wall_display',f'Core observation display {x}',x,8908,568)
 textmark('12','Core chamber identification','12  /  PRIMARY CONTAINMENT',-1510,8925,745,-90,27)
 # Corridor architecture stays open, with wall-mounted services and fixture runs.
 for i,(n,x0,x1,y0,y1,z) in enumerate(layout['connectors']):
  x=(x0+x1)/2; y=(y0+y1)/2
  long_x=x1-x0>y1-y0
  fixture('Corridors',n+' ceiling luminaire',x,y,z+470,(58,58,30))
  side_x=x if long_x else x0+9
  side_y=y1-9 if long_x else y
  put('Corridors','industrial_wall_lamp',n+' wall fixture',side_x,side_y,z+253,(32,20,38),0 if long_x else 90)
  if i%3==0:
   put('Corridors','power_box_01',n+' wall junction',side_x+(50 if long_x else 0),side_y+(0 if long_x else 70),z+105,(35,14,43),0 if long_x else 90)
  textmark('Corridors',n+' directional sign',n.upper(),side_x,side_y,z+350,-90 if long_x else 0,15)
 for n,x0,x1,y0,y1,z in layout['rooms']:
  if n.startswith('02'):continue
  a=base.get(n+' layout light')
  if a:
   c=a.point_light_component
   color={'04':(1.0,.77,.55,1),'08':(.30,.86,.91,1),'11':(.55,.76,1,1),'12':(.41,.68,1,1)}.get(n[:2],(.87,.94,1,1))
   c.set_light_color(u.LinearColor(*color))
   c.set_intensity(1900 if n[:2] in ('08','11','12') else 1450)
  for dx in [-.23,.23]:
   fixture(n[:2],n+' overhead fixture '+str(dx),(x0+x1)/2+(x1-x0)*dx,(y0+y1)/2,z+470)
 for n,x0,x1,y0,y1,low,high in layout['stairs']:
  fixture('Corridors',n+' overhead luminaire',(x0+x1)/2,(y0+y1)/2,high+470)
 assert levels.save_current_level()
 report['saved']=True
 report['actor_count']=len(actors.get_all_level_actors())
try:
 build()
except Exception:
 report['error']=traceback.format_exc()
 raise
finally:
 (root/'Biogen_Master_Assembly.json').write_text(json.dumps(report,indent=2))



