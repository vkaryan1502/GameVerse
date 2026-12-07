import unreal,json,pathlib,math,shutil
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={'created':[]}
shutil.copy2('C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/LVL_Z13_ContainmentHall.umap',R/'Z13_Before_Room02.umap')
world=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall')
sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
assert 'LVL_Z13_ContainmentHall' in world.get_path_name()
G='/Game/Maps/Underground_City_Geometry/';cube=unreal.load_asset('/Engine/BasicShapes/Cube');cylinder=unreal.load_asset('/Engine/BasicShapes/Cylinder');mats={k:unreal.load_asset(G+v) for k,v in {'metal':'M_Lab_Equipment_Charcoal','steel':'M_Lab_Brushed_Alloy','yellow':'M_Lab_Safety_Yellow','red':'M_Lab_Emergency_Red','screen':'M_Lab_Telemetry_Display','light':'M_Lab_Light_Diffuser','paper':'M_Lab_Document_Paper'}.items()}
def box(label,p,size,mat='metal',yaw=0,shape=None,collision=True):
 a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('R02_Z13_'+label);a.set_folder_path('Facility/Room02_SecretResearch');a.static_mesh_component.set_static_mesh(shape or cube);a.set_actor_scale3d(unreal.Vector(*(x/100 for x in size)));a.static_mesh_component.set_material(0,mats[mat]);a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS if collision else unreal.CollisionEnabled.NO_COLLISION);out['created'].append(a.get_actor_label());return a
def fitted(label,path,p,height,yaw=0):
 m=unreal.load_asset(path)
 if not m:return
 b=m.get_bounds();s=height/(b.box_extent.z*2);t=math.radians(yaw);v=b.origin*s;offset=unreal.Vector(v.x*math.cos(t)-v.y*math.sin(t),v.x*math.sin(t)+v.y*math.cos(t),(b.origin.z-b.box_extent.z)*s);a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p)-offset,unreal.Rotator(yaw=yaw));a.set_actor_label('R02_Z13_'+label);a.set_folder_path('Facility/Room02_SecretResearch');a.static_mesh_component.set_static_mesh(m);a.set_actor_scale3d(unreal.Vector(s,s,s));a.static_mesh_component.set_collision_profile_name('BlockAll');out['created'].append(a.get_actor_label());return a
def light(label,p,color,intensity,radius):
 a=sub.spawn_actor_from_class(unreal.PointLight,unreal.Vector(*p));a.set_actor_label('R02_Z13_'+label);a.set_folder_path('Facility/Room02_SecretResearch/Lighting');c=a.point_light_component;c.set_light_color(unreal.LinearColor(*color));c.set_intensity(intensity);c.set_attenuation_radius(radius);c.set_cast_shadows(False);return a
def text(label,value,p,size=18,yaw=90):
 a=sub.spawn_actor_from_class(unreal.TextRenderActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('R02_Z13_'+label);a.set_folder_path('Facility/Room02_SecretResearch/Records');c=a.text_render;c.set_text(value);c.set_world_size(size);c.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER);c.set_text_render_color(unreal.Color(215,196,164,255));out['created'].append(a.get_actor_label());return a

mats.update({k:unreal.load_asset(G+v) for k,v in {'floor':'M_Facility_Floor_WorldScale','wall':'M_R01_Aged_Concrete'}.items()})
mats['glass']=unreal.load_asset('/Game/SketchFab/factory_door_16_mb/Materials/glass')
assert all(mats.values())
assert not any(a.get_actor_label().startswith('R02_Z13_') for a in sub.get_all_level_actors())
box('Floor',(0,-2070,220),(1240,1440,40),'floor')
for x in [-620,620]:box('Side_Wall',(x,-2070,490),(40,1440,500),'wall')
box('North_Wall',(0,-2790,490),(1280,40,500),'wall')
for x in [-390,390]:box('Entrance_Wall',(x,-1350,490),(460,40,500),'wall')
box('Entrance_Header',(0,-1350,665),(320,40,150),'wall')
box('Full_Roof',(0,-2070,770),(1280,1480,40),'wall')
box('Vestibule_Roof',(0,-1180,770),(370,360,40),'wall')
for a in list(sub.get_all_level_actors()):
 if a.get_actor_label()=='Rear_Sealed_Gate':sub.destroy_actor(a)
 if any(t in a.get_actor_label().lower() for t in ['roof','ceiling']):
  a.set_is_temporarily_hidden_in_editor(False);a.set_actor_hidden_in_game(False)
for i,y in enumerate([-2560,-1635]):
 box('Tank_Base',(0,y,265),(430,200,50))
 box('Examination_Deck',(0,y,295),(390,165,10),'steel')
 for dx in [-205,205]:
  for dy in [-90,90]:box('Tank_Frame',(dx,y+dy,400),(16,16,220),'steel')
 for z in [305,500]:
  for dy in [-90,90]:box('Tank_Rail',(0,y+dy,z),(430,16,16),'steel')
 for dy in [-87,87]:box('Tank_Glass',(0,y+dy,400),(390,2,185),'glass')
 for dx in [-200,200]:box('Tank_End_Glass',(dx,y,400),(2,160,185),'glass')
 box('Tank_Canopy',(0,y,515),(440,210,24))
 box('Examination_Pad',(0,y,325),(280,100,45))
 for dx in [-95,95]:box('Restraint',(dx,y,350),(12,105,8),'steel')
 box('Amber_Fixture',(0,y,495),(360,12,7),'light',collision=False)
 light('Amber_Tank',(0,y,430),(1,.57,.15),30,300)
 for dy in [-110,110]:
  for j in range(16):box('Hazard_Stripe',(-200+j*27,y+dy,242),(22,15,2),'yellow' if j%2 else 'metal',collision=False)
 text('Tank_ID','Z-13 / SPECIMEN %02d'%(i+1),(0,y+102,277),12)
for y in range(-2370,-1810,80):
 box('Aisle_Diamond',(0,y,241.5),(48,48,2),'metal',45,collision=False)
 for x in [-60,60]:box('Aisle_Inlay',(x,y,241.5),(20,20,2),'metal',45,collision=False)
for side in [-1,1]:
 for y in [-2600,-2200,-1800,-1450]:box('Wall_Reinforcement',(side*585,y,490),(30,45,500))
 for z in [650,685]:
  a=box('Service_Pipe',(side*550,-2070,z),(12,12,1300),'steel',shape=cylinder,collision=False);a.set_actor_rotation(unreal.Rotator(pitch=90,yaw=90),True)
 for y in [-2500,-2100,-1700]:box('Pipe_Bracket',(side*560,y,665),(55,12,80),'metal',collision=False)
for y in [-2600,-2200,-1800,-1420]:box('Ceiling_Beam',(0,y,725),(1200,28,35))
box('Cable_Tray',(-310,-2070,695),(65,1300,10),'steel',collision=False)
for y in range(-2670,-1400,65):box('Tray_Rung',(-310,y,703),(65,7,7),'metal',collision=False)
for y in [-2450,-2080,-1700]:
 fitted('West_Analysis_Desk','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(-490,y,240),85,-90)
 fitted('West_Analysis_Display','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(-490,y,325),42,90)
 fitted('West_Chair','/Game/Art/PolyHaven/SchoolChair_01/SM_SchoolChair_01',(-355,y,240),90,90)
 box('Diagnostic_Screen',(-593,y,470),(8,135,80),'screen',collision=False)
 fitted('East_Synthesis_Bench','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(490,y,240),85,90)
 for dy in [-42,42]:
  box('Process_Vessel',(500,y+dy,380),(35,35,110),'steel',shape=cylinder)
  box('Vessel_Indicator',(477,y+dy,380),(6,20,70),'red',collision=False)
  for z in [330,440]:box('Vessel_Cap',(500,y+dy,z),(43,43,12),'metal',shape=cylinder)
 fitted('Reagent_Bottle','/Game/Art/PolyHaven/multi_cleaner_bottle/SM_multi_cleaner_bottle',(450,y+85,325),25)
 box('Research_Record',(-470,y+50,327),(40,28,1),'paper',collision=False)
box('Control_Console',(310,-1540,285),(90,65,90))
fitted('Control_Display','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(310,-1540,330),42,0)
text('Research_Sign','Z-13\nRESEARCH UNIT',(0,-2765,620),28)
for x in [-370,370]:
 box('Warning_Banner',(x,-2766,550),(100,5,150),'red',collision=False)
 text('Warning','BIOHAZARD\nRESTRICTED',(x,-2760,565),12)
for y,title in [(-2450,'Z-13 DEVELOPMENT LOG'),(-2080,'SPECIMEN RESPONSE REPORT'),(-1700,'RESTRICTED CONTINUATION DIRECTIVE')]:text('Record_Label',title,(-360,y,360),8,0)
for y in [-2420,-1920,-1470]:
 box('Ceiling_Task_Fixture',(0,y,714),(130,24,6),'light',collision=False)
 light('Cool_Task',(0,y,620),(.58,.76,1),40,530)
for x,y in [(-560,-2530),(560,-1740)]:
 box('Red_Emergency_Lens',(x,y,600),(10,65,12),'red',collision=False)
 light('Emergency_Red',(x,y,575),(1,.015,.005),15,280)
text('Entrance_Label','02 / SECRET RESEARCH',(0,-1375,620),20,-90)
cam=sub.spawn_actor_from_class(unreal.CameraActor,unreal.Vector(0,-1420,650),unreal.Rotator(pitch=-16,yaw=-90));cam.set_actor_label('R02_Z13_Interior_Review_Camera');cam.camera_component.set_field_of_view(85)
out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False)
out['notes']=['12x14m; floor240; ceiling750','Entrance connected through rear vestibule','No existing Room08 connection found; no opening to void','Empty specimen pads: no verified suitable creature asset','Existing materials and imported meshes reused; no new Blueprint or import']
(R/'z13-room02-build-result.json').write_text(json.dumps(out,indent=2))
