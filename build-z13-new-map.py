import unreal,json,math,pathlib,traceback
R=pathlib.Path('C:/Users/vk285/Documents/New folder');report={'map':'/Game/Maps/LVL_Z13_ContainmentHall','created':[]}
try:
 assert not unreal.EditorAssetLibrary.does_asset_exist(report['map']),'Map already exists; refusing to overwrite'
 unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True)
 world=unreal.EditorLoadingAndSavingUtils.new_blank_map(False);sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
 G='/Game/Maps/Underground_City_Geometry/';cube=unreal.load_asset('/Engine/BasicShapes/Cube');cylinder=unreal.load_asset('/Engine/BasicShapes/Cylinder')
 mats={k:unreal.load_asset(G+v) for k,v in {'floor':'M_Facility_Floor_WorldScale','wall':'M_R01_Aged_Concrete','metal':'M_Lab_Equipment_Charcoal','steel':'M_Lab_Brushed_Alloy','yellow':'M_Lab_Safety_Yellow','light':'M_Lab_Light_Diffuser','red':'M_Lab_Emergency_Red','screen':'M_Lab_Telemetry_Display','paper':'M_Lab_Document_Paper'}.items()};mats['glass']=unreal.load_asset('/Game/SketchFab/factory_door_16_mb/Materials/glass')
 def mesh(label,loc,size,mat='metal',yaw=0,shape=None,collision=True,folder='Architecture'):
  a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*loc),unreal.Rotator(yaw=yaw));a.set_actor_label(label);a.set_folder_path(folder);c=a.static_mesh_component;c.set_static_mesh(shape or cube);c.set_world_scale3d(unreal.Vector(*(v/100 for v in size)))
  if mats.get(mat):c.set_material(0,mats[mat])
  c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS if collision else unreal.CollisionEnabled.NO_COLLISION);report['created'].append(label);return a
 def light(label,loc,color,intensity=650,radius=450):
  a=sub.spawn_actor_from_class(unreal.PointLight,unreal.Vector(*loc));a.set_actor_label(label);a.set_folder_path('Lighting');c=a.point_light_component;c.set_light_color(unreal.LinearColor(*color));c.set_intensity(intensity);c.set_attenuation_radius(radius);c.set_cast_shadows(False);return a
 def fitted(label,path,center,height,yaw=0):
  m=unreal.load_asset(path)
  if not m:return
  b=m.get_bounds();s=height/(b.box_extent.z*2);t=math.radians(yaw);o=b.origin;offset=unreal.Vector((o.x*math.cos(t)-o.y*math.sin(t))*s,(o.x*math.sin(t)+o.y*math.cos(t))*s,(o.z-b.box_extent.z)*s)
  a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*center)-offset,unreal.Rotator(yaw=yaw));a.set_actor_label(label);a.set_folder_path('Equipment');a.static_mesh_component.set_static_mesh(m);a.set_actor_scale3d(unreal.Vector(s,s,s));a.static_mesh_component.set_collision_profile_name('BlockAll');report['created'].append(label);return a
 floor=240
 mesh('Hall_Foundation',(0,0,220),(2040,2040,40),'floor')
 # Front openings: central stairs and two red-lit restricted doors.
 for x,w in [(-955,90),(-455,510),(455,510),(955,90)]:mesh('Front_Wall_'+str(x),(x,1010,490),(w,40,500),'wall')
 for x,w in [(-580,840),(580,840)]:mesh('Rear_Wall_'+str(x),(x,-1010,490),(w,40,500),'wall')
 for x in [-1010,1010]:mesh('Side_Wall_'+str(x),(x,0,490),(40,2040,500),'wall')
 mesh('Rear_Door_Header',(0,-1010,665),(320,40,150),'wall')
 for y in [-1000,1000]:mesh('Wall_Crown_'+str(y),(0,y,730),(2080,80,45),'wall')
 for x in [-1000,1000]:mesh('Wall_Crown_'+str(x),(x,0,730),(80,2080,45),'wall')
 for x in [-900,-450,450,900]:
  for y in [-980,980]:mesh('Reinforced_Pier',(x,y,490),(65,85,500),'wall');mesh('Pier_Base',(x,y-10,265),(90,110,50),'steel')
 for side in [-1,1]:
  for y in [-850,-350,200,700]:mesh('Side_Pier',(side*975,y,490),(75,65,500),'wall')
 # Broad 16-riser staircase with 15 cm rises and 30 cm treads.
 for i in range(16):mesh('Entry_Stair_%02d'%i,(0,1475-i*30,(i+1)*15/2),(380,30,(i+1)*15),'steel',folder='Entry')
 mesh('Entry_Landing',(0,1570,-15),(460,160,30),'floor',folder='Entry')
 for x in [-205,205]:
  for i in range(0,17,4):mesh('Stair_Rail_Post',(x,1490-i*30,i*15+50),(8,8,100),'steel',folder='Entry')
  for i in range(16):mesh('Stair_Rail',(x,1475-i*30,(i+1)*15+98),(10,35,8),'steel',folder='Entry')
 for side in [-1,1]:
  x=side*730
  mesh('Restricted_Sealed_Door',(x,1005,385),(190,16,290),'metal',folder='Entry')
  for dx in [-105,105]:mesh('Door_Jamb',(x+dx,980,400),(22,60,320),'steel',folder='Entry')
  mesh('Door_Header',(x,980,565),(235,60,30),'steel');mesh('Door_Red_Lens',(x,947,558),(95,8,10),'red',collision=False);light('Red_Access_Light',(x,910,530),(1,.025,.01),500,320)
  mesh('Door_Access_Panel',(x+130,950,390),(25,12,45),'metal');mesh('Reader_LED',(x+130,942,395),(12,2,8),'red',collision=False)
 # A short real rear access vestibule, terminated by a sealed research gate.
 mesh('Rear_Vestibule_Floor',(0,-1180,220),(320,360,40),'floor')
 for x in [-170,170]:mesh('Rear_Vestibule_Wall',(x,-1180,490),(30,360,500),'wall')
 mesh('Rear_Sealed_Gate',(0,-1350,400),(320,25,320),'metal')
 # Circular floor mechanism, predominantly flush with the surrounding floor.
 mesh('Central_Recess',(0,0,241),(510,510,2),'metal',shape=cylinder)
 for radius,width,count,mat,z in [(255,16,72,'steel',243),(480,12,96,'steel',243),(510,7,96,'metal',243)]:
  for i in range(count):
   t=2*math.pi*i/count;mesh('Concentric_Rim',(radius*math.cos(t),radius*math.sin(t),z),(2*math.pi*radius/count+1,width,4),mat,math.degrees(t)+90,collision=False,folder='Central_Mechanism')
 for i in range(48):
  t=2*math.pi*i/48
  mesh('Outer_Grate_Segment',(455*math.cos(t),455*math.sin(t),242),(45,62,3),'metal',math.degrees(t)+90,collision=False,folder='Central_Mechanism')
  for j in [-18,-9,0,9,18]:mesh('Grate_Slat',((455+j)*math.cos(t),(455+j)*math.sin(t),244),(42,2,2),'steel',math.degrees(t)+90,collision=False,folder='Central_Mechanism')
 for i in range(40):
  t=2*math.pi*i/40;mesh('Hazard_Ring_Stripe',(278*math.cos(t),278*math.sin(t),244),(28,12,1),'yellow' if i%2==0 else 'metal',math.degrees(t)+55,collision=False,folder='Central_Mechanism')
 for x in [-1,1]:mesh('Mechanism_Crossbar',(x*122,0,246),(240,9,5),'steel',collision=False,folder='Central_Mechanism')
 mesh('Mechanism_Crossbar',(0,0,246),(9,495,5),'steel',collision=False,folder='Central_Mechanism')
 for i in range(8):
  t=2*math.pi*(i+.5)/8;x,y=440*math.cos(t),440*math.sin(t);mesh('Ring_Light_Housing',(x,y,246),(82,45,9),'metal',math.degrees(t)+90,collision=False);mesh('Ring_Light_Diffuser',(x,y,252),(66,30,3),'light',math.degrees(t)+90,collision=False)
  if i%2==0:light('Ring_Amber',(x,y,285),(1,.62,.27),550,360)
 # Containment bays and examination platforms; empty specimens are intentional.
 for side in [-1,1]:
  x=side*600;y=-760;prefix='Containment_L' if side<0 else 'Containment_R'
  mesh(prefix+'_Plinth',(x,y,265),(410,260,50),'metal',folder='Containment');mesh(prefix+'_Examination_Deck',(x,y,296),(365,220,12),'steel',folder='Containment')
  for dx in [-195,195]:
   for dy in [-115,115]:mesh(prefix+'_Upright',(x+dx,y+dy,425),(20,20,300),'metal',folder='Containment')
  for z in [300,570]:mesh(prefix+'_Front_Crossmember',(x,y+115,z),(410,22,20),'steel',folder='Containment');mesh(prefix+'_Rear_Crossmember',(x,y-115,z),(410,22,20),'steel',folder='Containment')
  mesh(prefix+'_Front_Glass',(x,y+112,434),(365,2,245),'glass',collision=True,folder='Containment');mesh(prefix+'_Roof',(x,y,580),(420,270,22),'metal',folder='Containment')
  mesh(prefix+'_Blue_Strip',(x,y+70,560),(330,10,6),'light',collision=False,folder='Containment');light(prefix+'_Interior',(x,y,490),(.38,.73,1),1500,480)
  mesh(prefix+'_Status',(x+220,y+110,430),(30,20,75),'metal');mesh(prefix+'_Status_LED',(x+220,y+123,455),(12,3,7),'red' if side>0 else 'screen',collision=False)
  mesh(prefix+'_Exam_Cradle',(x,y,330),(210,100,55),'metal',folder='Containment')
 def workstation(label,x,y,yaw):
  fitted(label+'_Desk','/Game/SketchFab/computer_table/StaticMeshes/computer_table',(x,y,floor),85,yaw+90)
  fitted(label+'_Monitor','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(x,y,325),48,yaw)
  fitted(label+'_Chair','/Game/Art/PolyHaven/SchoolChair_01/SM_SchoolChair_01',(x,y+90,240),100,yaw+180)
 for side in [-1,1]:
  for y in [-350,350]:workstation('Side_Workstation',side*825,y,side*90)
  workstation('Front_Research_Console',side*650,710,-side*20)
  workstation('Containment_Console',side*600,-570,0)
 # Layered service runs around the perimeter, with brackets and sensible terminations.
 for side in [-1,1]:
  for z in [620,655,690]:
   a=mesh('Side_Service_Pipe',(side*920,0,z),(14,14,1880),'steel',shape=cylinder,collision=False,folder='Infrastructure');a.set_actor_rotation(unreal.Rotator(pitch=90,yaw=90),True)
  for y in [-850,-450,0,450,850]:mesh('Pipe_Bracket',(side*930,y,650),(70,12,110),'metal',collision=False,folder='Infrastructure')
 for side in [-1,1]:
  for z in [640,680]:
   a=mesh('Rear_Service_Pipe',(side*610,-925,z),(16,16,750),'steel',shape=cylinder,collision=False,folder='Infrastructure');a.set_actor_rotation(unreal.Rotator(pitch=90),True)
 for x in [-850,-450,450,850]:
  mesh('Ceiling_Edge_Beam',(x,0,720),(35,2000,45),'metal',folder='Ceiling')
 for y in [-600,0,600]:mesh('Ceiling_Crossbeam',(0,y,735),(2000,35,35),'metal',folder='Ceiling')
 roof=mesh('Ceiling_Removable_Overview',(0,0,770),(2040,2040,35),'wall',folder='Ceiling');roof.set_is_temporarily_hidden_in_editor(True)
 for side in [-1,1]:
  for y in [-650,0,650]:
   mesh('Wall_Practical_Housing',(side*950,y,460),(25,35,65),'metal');mesh('Wall_Practical_Diffuser',(side*932,y,460),(6,22,45),'light',collision=False);light('Wall_Amber_Practical',(side*890,y,445),(1,.65,.32),900,520)
  fitted('Hazard_Barrel','/Game/Art/PolyHaven/Barrel_02/SM_Barrel_02',(side*900,-610,240),95)
  fitted('Supply_Crate','/Game/Art/PolyHaven/old_military_crate/SM_military_crate_m_01',(side*870,800,240),55)
 # Minimal cool overhead fill keeps routes readable without flattening practical lights.
 for x in [-500,500]:light('Ceiling_Cool_Fill',(x,0,650),(.45,.63,.82),1200,1100)
 start=sub.spawn_actor_from_class(unreal.PlayerStart,unreal.Vector(0,1550,100),unreal.Rotator(yaw=-90));start.set_actor_label('Z13_PlayerStart')
 camera=sub.spawn_actor_from_class(unreal.CameraActor,unreal.Vector(0,2350,2650),unreal.Rotator(pitch=-53,yaw=-90));camera.set_actor_label('Reference_Overview_Camera')
 unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(0,2350,2650),unreal.Rotator(pitch=-53,yaw=-90))
 report['saved']=unreal.EditorLoadingAndSavingUtils.save_map(world,report['map']);report['actor_count']=len(sub.get_all_level_actors());report['limitations']=['Containment platforms empty; no matching animal specimen asset assigned','Visual comparison and gameplay/performance validation pending']
except Exception:report['error']=traceback.format_exc()
(R/'z13-new-map-result.json').write_text(json.dumps(report,indent=2))
