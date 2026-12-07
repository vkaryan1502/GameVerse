import unreal,json,pathlib,math,re,traceback
R=pathlib.Path('C:/Users/vk285/Documents/New folder');w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert 'Underground_city_lvl' in w.get_path_name();sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);actors=list(sub.get_all_level_actors());out={'reused':[],'hidden':[],'created':[]}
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
def hide(a):a.modify();a.set_actor_hidden_in_game(True);a.set_is_temporarily_hidden_in_editor(True);a.set_actor_enable_collision(False);out['hidden'].append(a.get_actor_label())
try:
 # PASS A: reuse four existing cage footprints; eliminate the middle pair, not surrounding architecture.
 for a in actors:
  label=a.get_actor_label();p=a.get_actor_location();match=re.match(r'R03_(West|East)_Observation_([123])_',label)
  if match:
   side,index=match.group(1),int(match.group(2))
   if index==2 or '_Bar_' in label or '_Side_Bar_' in label or '_Midrail_' in label or '_Side_Rail_' in label:hide(a);continue
   oldx=-2420 if side=='West' else -640;newx=-2250 if side=='West' else -810;oldy=-2460 if index==1 else -1020;newy=-2350 if index==1 else -1130
   a.modify();a.set_actor_location(unreal.Vector(newx+(p.x-oldx)*.85,newy+(p.y-oldy),p.z),False,True);a.set_actor_scale3d(a.get_actor_scale3d()*unreal.Vector(.85,1,1));out['reused'].append(label)
  if re.match(r'R03_(West|East)_Specimen_2$',label):hide(a)
  if label.startswith('R03_Monitoring_Station'):
   a.modify();a.set_actor_location(unreal.Vector(-1530-(p.x+2400),-800-(p.y+720),p.z),False,True);r=a.get_actor_rotation();a.set_actor_rotation(unreal.Rotator(pitch=r.pitch,yaw=r.yaw+180,roll=r.roll),True);out['reused'].append(label)
 # PASS B/C: four transparent inspection faces, real enclosure collision and distinct state graphics.
 units=[(-2250,-1130,'A-04','OBSERVATION ACTIVE',False),(-810,-1130,'A-03','BEHAVIORAL MONITORING',False),(-2250,-2350,'P-02','ELEVATED ALERT',True),(-810,-2350,'B-02','CONTAINMENT BREACH',True)]
 for i,(x,y,subject,state,warning) in enumerate(units):
  inward=1 if x<-1530 else -1
  box(subject+'_Glass_Inspection_Face',(x+inward*221,y,490),(2,340,230),'glass')
  for dy in [-175,175]:box(subject+'_End_Glass',(x,y+dy,490),(425,2,230),'glass')
  box(subject+'_Examination_Pad',(x,y,389),(310,210,26),'metal');box(subject+'_Ceiling_Strip',(x,y,594),(350,10,5),'light',collision=False)
  light(subject+'_Interior',(x,y,535),(.36,.66,1),32,420)
  box(subject+'_Status_Housing',(x+inward*235,y-130,455),(25,45,65));box(subject+'_Status_Lens',(x+inward*250,y-130,470),(3,25,12),'red' if warning else 'screen',collision=False)
  text(subject+'_ID',subject+'\n'+state,(x,y-182,570),13)
  if warning:light(subject+'_Warning',(x+inward*190,y-120,550),(1,.015,.005),16,330)
  if i==3:
   # Safe visual damage on the inspection panel; no loose collision in the aisle.
   for dy,z,ang in [(-50,510,25),(20,465,-35)]:box('Breached_Panel_Scratch',(x+inward*223,y+dy,z),(1,110,2),'steel',ang,collision=False)
 # Far-wall observation station and large diagnostic wall display.
 box('Main_Observation_Display_Frame',(-1530,-700,650),(350,16,155));box('Main_Diagnostic_Screen',(-1530,-711,650),(325,2,130),'screen',collision=False)
 for x in [-1610,-1450]:fitted('Observation_Desktop_Display','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(x,-800,454),45,180)
 text('Observation_Unit_Sign','Z-13 ANIMAL OBSERVATION\nEARLY EXPERIMENTATION WING',(-1530,-724,775),18)
 # Side work islands occupy gaps between containment rows, leaving the central route open.
 for x,y,yaw in [(-2500,-1730,90),(-560,-1730,-90)]:
  fitted('Side_Research_Desk','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(x,y,360),90,yaw)
  fitted('Side_Diagnostic_Monitor','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(x,y,450),48,yaw)
 # Entrance-side sample analysis bench, positioned outside the central entrance route.
 fitted('Sample_Analysis_Bench','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(-2400,-2720,360),90,0)
 fitted('Sample_Analysis_Display','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(-2450,-2720,450),42,0)
 box('Microscope_Base',(-2340,-2720,456),(34,28,8),'steel');box('Microscope_Column',(-2340,-2728,479),(8,8,42),'metal');box('Microscope_Stage',(-2340,-2716,477),(26,22,5),'steel');box('Microscope_Head',(-2340,-2712,503),(12,23,12),'metal')
 # Compact sealed specimen storage, six jars at varied sizes, not additional animal tanks.
 box('Specimen_Storage_Cabinet',(-590,-2740,425),(190,80,130));box('Specimen_Shelf',(-590,-2740,494),(200,90,8),'steel')
 for i in range(6):
  x=-660+i*28;h=25+(i%3)*8;box('Sealed_Specimen_Jar',(x,-2740,500+h/2),(20,20,h),'glass',shape=cylinder,collision=False);box('Jar_Amber_Core',(x,-2740,500+h*.3),(11,11,h*.5),'yellow',shape=cylinder,collision=False);box('Jar_Lid',(x,-2740,501+h),(22,22,4),'steel',shape=cylinder,collision=False)
 light('Specimen_Storage_Amber',(-590,-2740,555),(1,.62,.22),22,320)
 # Readable route grates and local damage at the breached unit.
 for y in [-2440,-1900,-1360]:
  box('Aisle_Drain_Bed',(-1190,y,361),(110,200,2),'metal',collision=False)
  for j in range(10):box('Aisle_Drain_Slat',(-1190,y-90+j*20,363),(105,3,2),'steel',collision=False)
 for title,value,p in [('Animal_Trials','PROJECT Z-13\nANIMAL TRIALS - PHASE I',(-2340,-2650,500)),('Behavioral_Changes','BEHAVIORAL CHANGE REPORT\nSUBJECT A-04',(-1850,-2290,500)),('Breach_Evidence','CONTAINMENT FAILURE\nSUBJECT UNACCOUNTED FOR',(-1090,-2460,520)),('Restricted_Memo','RESTRICTED REVIEW\nFURTHER TRIALS PROPOSED',(-1530,-850,510))]:text(title,value,p,12)
 # Do not cut new doorways: preserve existing entrances, secondary routes, and game actors.
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False);out['units']=[{'center':[x,y],'subject':s,'state':state} for x,y,s,state,_ in units]
except Exception:out['error']=traceback.format_exc()
(R/'room03-rebuild-result.json').write_text(json.dumps(out,indent=2))
