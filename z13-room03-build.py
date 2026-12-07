import unreal,json,pathlib,math,shutil
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={'created':[]}
shutil.copy2('C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/LVL_Z13_ContainmentHall.umap',R/'Z13_Before_Room03.umap')
w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
assert 'LVL_Z13_ContainmentHall' in w.get_path_name()
assert not any(a.get_actor_label().startswith('R03_Z13_') for a in sub.get_all_level_actors()),'Room03 already exists'
G='/Game/Maps/Underground_City_Geometry/';cube=unreal.load_asset('/Engine/BasicShapes/Cube');cylinder=unreal.load_asset('/Engine/BasicShapes/Cylinder');mats={k:unreal.load_asset(G+v) for k,v in {'metal':'M_Lab_Equipment_Charcoal','steel':'M_Lab_Brushed_Alloy','light':'M_Lab_Light_Diffuser','screen':'M_Lab_Telemetry_Display','yellow':'M_Lab_Safety_Yellow','red':'M_Lab_Emergency_Red','paper':'M_Lab_Document_Paper'}.items()};mats['glass']=unreal.load_asset('/Game/SketchFab/factory_door_16_mb/Materials/glass')
def box(label,p,d,mat='metal',yaw=0,shape=None,collision=True):
 a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('R03_Z13_'+label);a.set_folder_path('Facility/Room03_AnimalLaboratory');a.static_mesh_component.set_static_mesh(shape or cube);a.set_actor_scale3d(unreal.Vector(*(v/100 for v in d)));a.static_mesh_component.set_material(0,mats[mat]);a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS if collision else unreal.CollisionEnabled.NO_COLLISION);out['created'].append(a.get_actor_label());return a
def fitted(label,path,p,h,yaw=0):
 m=unreal.load_asset(path)
 if not m:return
 b=m.get_bounds();s=h/(b.box_extent.z*2);t=math.radians(yaw);v=b.origin*s;o=unreal.Vector(v.x*math.cos(t)-v.y*math.sin(t),v.x*math.sin(t)+v.y*math.cos(t),(b.origin.z-b.box_extent.z)*s);a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p)-o,unreal.Rotator(yaw=yaw));a.set_actor_label('R03_Z13_'+label);a.set_folder_path('Facility/Room03_AnimalLaboratory');a.static_mesh_component.set_static_mesh(m);a.set_actor_scale3d(unreal.Vector(s,s,s));a.static_mesh_component.set_collision_profile_name('BlockAll');out['created'].append(a.get_actor_label());return a
def light(label,p,color,power,radius):
 a=sub.spawn_actor_from_class(unreal.PointLight,unreal.Vector(*p));a.set_actor_label('R03_Z13_'+label);a.set_folder_path('Facility/Room03_AnimalLaboratory/Lighting');c=a.point_light_component;c.set_light_color(unreal.LinearColor(*color));c.set_intensity(power);c.set_attenuation_radius(radius);c.set_cast_shadows(False)
def text(label,value,p,size=16,yaw=-90):
 a=sub.spawn_actor_from_class(unreal.TextRenderActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('R03_Z13_'+label);a.set_folder_path('Facility/Room03_AnimalLaboratory/Records');a.text_render.set_text(value);a.text_render.set_world_size(size);a.text_render.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER);out['created'].append(a.get_actor_label());return a

mats.update({k:unreal.load_asset(G+v) for k,v in {'floor':'M_Facility_Floor_WorldScale','wall':'M_R01_Aged_Concrete'}.items()});assert all(mats.values())
# 10m wide x 16m long; same floor elevation as existing hall.
box('Floor',(1800,0,220),(1040,1640,40),'floor')
box('East_Wall',(2320,0,490),(40,1680,500),'wall')
for y in [-820,820]:box('End_Wall',(1800,y,490),(1040,40,500),'wall')
for y in [-470,470]:box('West_Wall',(1280,y,490),(40,700,500),'wall')
box('West_Entry_Header',(1280,0,665),(40,240,150),'wall')
box('Full_Roof',(1800,0,770),(1080,1680,40),'wall')
box('Connection_Floor',(1140,0,220),(280,240,40),'floor')
box('Connection_Roof',(1140,0,770),(280,280,40),'wall')
for y in [-140,140]:box('Connection_Wall',(1140,y,490),(280,40,500),'wall')
# Only replace the exact hall side wall with two matching segments and a header.
walls=[a for a in sub.get_all_level_actors() if a.get_actor_label()=='Side_Wall_1010']
assert len(walls)==1,'Expected hall east wall not found'
for a in walls:sub.destroy_actor(a)
for y in [-580,580]:box('Hall_Connection_Wall',(1010,y,490),(40,880,500),'wall')
box('Hall_Connection_Header',(1010,0,665),(40,280,150),'wall')
# Four containment bays; inspection faces point into the longitudinal aisle.
units=[(1450,-380,'A-04','OBSERVATION ACTIVE'),(2150,-380,'A-03','BEHAVIORAL MONITORING'),(1450,380,'P-02','ELEVATED ALERT'),(2150,380,'B-02','CONTAINMENT BREACH')]
for i,(x,y,subject,state) in enumerate(units):
 inward=1 if x<1800 else -1
 box(subject+'_Base',(x,y,265),(270,390,50))
 box(subject+'_Pad',(x,y,302),(210,300,24),'steel')
 for dx in [-125,125]:
  for dy in [-185,185]:box(subject+'_Frame',(x+dx,y+dy,410),(18,18,270),'steel')
 for z in [300,540]:
  for dx in [-125,125]:box(subject+'_Rail',(x+dx,y,z),(18,390,18),'steel')
 box(subject+'_Back',(x-inward*124,y,415),(10,360,220))
 box(subject+'_Inspection_Glass',(x+inward*123,y,415),(2,350,220),'glass')
 for dy in [-178,178]:box(subject+'_End_Glass',(x,y+dy,415),(230,2,220),'glass')
 box(subject+'_Canopy',(x,y,555),(285,405,24))
 box(subject+'_Interior_Strip',(x,y,532),(180,12,6),'light',collision=False)
 light(subject+'_Interior',(x,y,475),(.38,.7,1),25,260)
 box(subject+'_Status',(x+inward*140,y+130,400),(20,40,60))
 box(subject+'_Status_Lens',(x+inward*151,y+130,410),(3,24,12),'red' if i>1 else 'screen',collision=False)
 text(subject+'_Label',subject+' / '+state,(x,y+201,535),11,90)
 if i>1:light(subject+'_Alarm',(x+inward*130,y,540),(1,.015,.005),10,200)
 for dy in [-160,160]:box('Hazard_Marker',(x+inward*139,y+dy,242),(20,25,2),'yellow',collision=False)
# Far-wall monitoring and distinct side work zones.
box('Observation_Wall_Screen_Frame',(1800,-793,510),(360,14,160))
box('Observation_Diagnostic_Screen',(1800,-783,510),(335,2,135),'screen',collision=False)
for x in [1680,1920]:
 fitted('Observation_Desk','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(x,-700,240),85)
 fitted('Observation_Monitor','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(x,-700,325),42)
text('Wing_Title','Z-13 ANIMAL OBSERVATION / EARLY TRIALS',(1800,-780,650),17,90)
fitted('Analysis_Bench','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(1470,700,240),85,180)
fitted('Analysis_Monitor','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(1440,700,325),40,180)
box('Microscope_Base',(1535,700,330),(30,25,8),'steel')
box('Microscope_Column',(1535,710,352),(7,7,40),'steel')
box('Microscope_Stage',(1535,695,350),(25,20,5),'steel')
box('Microscope_Head',(1535,692,375),(12,20,12))
box('Specimen_Storage',(2130,710,285),(200,90,90))
box('Specimen_Shelf',(2130,710,334),(210,100,8),'steel')
for i in range(6):
 x=2050+i*30;h=30+(i%3)*7
 box('Specimen_Jar',(x,710,340+h/2),(22,22,h),'glass',shape=cylinder,collision=False)
 box('Specimen_Core',(x,710,340+h/3),(12,12,h*.5),'yellow',shape=cylinder,collision=False)
 box('Specimen_Lid',(x,710,342+h),(24,24,4),'steel',shape=cylinder,collision=False)
light('Storage_Amber',(2130,700,420),(1,.6,.23),15,260)
fitted('Side_Workstation','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(2190,0,240),85,90)
fitted('Side_Workstation_Display','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(2190,0,325),40,90)
for y in [-570,-190,190,570]:
 box('Aisle_Drain',(1950,y,241),(60,180,2),collision=False)
 for j in range(9):box('Drain_Slat',(1950,y-80+j*20,243),(55,3,2),'steel',collision=False)
for x in [1330,2270]:
 for z in [655,690]:
  a=box('Overhead_Pipe',(x,0,z),(12,12,1500),'steel',shape=cylinder,collision=False);a.set_actor_rotation(unreal.Rotator(pitch=90,yaw=90),True)
 for y in [-650,-200,200,650]:box('Pipe_Bracket',(x,y,670),(55,12,75),collision=False)
for y in [-650,-250,250,650]:box('Roof_Beam',(1800,y,720),(1000,28,40))
box('Cable_Tray',(1650,0,695),(60,1500,8),'steel',collision=False)
for y in range(-700,701,70):box('Tray_Rung',(1650,y,704),(60,7,7),collision=False)
for y in [-550,0,550]:
 box('Ceiling_Fixture',(1800,y,710),(120,25,7),'light',collision=False)
 light('Cool_Task',(1800,y,625),(.55,.72,1),32,470)
for x,y in [(1320,-600),(2280,580)]:
 box('Emergency_Lens',(x,y,590),(10,65,12),'red',collision=False)
 light('Emergency_Red',(x,y,560),(1,.015,.005),14,280)
text('Trials_Record','PROJECT Z-13 / ANIMAL TRIALS - PHASE I',(1480,660,380),10,-90)
text('Breach_Record','B-02 / CONTAINMENT FAILURE / SUBJECT UNACCOUNTED',(2150,590,380),9,90)
text('Observation_Record','BEHAVIORAL CHANGE REPORT / RESTRICTED',(1800,-650,360),10,90)
text('Entry_Identifier','03 / ANIMAL OBSERVATION',(1305,0,620),15,0)
for a in sub.get_all_level_actors():
 if any(t in a.get_actor_label().lower() for t in ['roof','ceiling']):a.set_is_temporarily_hidden_in_editor(False);a.set_actor_hidden_in_game(False)
# Explicit blocking collision on all new physical equipment and architecture.
for a in sub.get_all_level_actors():
 if a.get_actor_label().startswith('R03_Z13_') and isinstance(a,unreal.StaticMeshActor):
  c=a.static_mesh_component
  if c.get_collision_enabled()!=unreal.CollisionEnabled.NO_COLLISION:c.set_collision_profile_name('BlockAll')
out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
out['units']=[{'center':[x,y],'subject':subject,'state':state} for x,y,subject,state in units]
out['room02_preserved']=sum(a.get_actor_label().startswith('R02_Z13_Tank_Base') for a in sub.get_all_level_actors())==2
(R/'z13-room03-build-result.json').write_text(json.dumps(out,indent=2))
