import unreal,json,pathlib,math,shutil
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={'created':[],'hidden_superseded':[]}
shutil.copy2('C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap',R/'Underground_Before_Room01_20261102.umap')
w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
assert 'Underground_city_lvl' in w.get_path_name()
assert not any(a.get_actor_label().startswith('R01_RefMatch_') for a in sub.get_all_level_actors()),'Revision already present'
G='/Game/Maps/Underground_City_Geometry/';cube=unreal.load_asset('/Engine/BasicShapes/Cube');cylinder=unreal.load_asset('/Engine/BasicShapes/Cylinder');mats={k:unreal.load_asset(G+v) for k,v in {'metal':'M_Lab_Equipment_Charcoal','steel':'M_Lab_Brushed_Alloy','light':'M_Lab_Light_Diffuser','screen':'M_Lab_Telemetry_Display','yellow':'M_Lab_Safety_Yellow','red':'M_Lab_Emergency_Red','paper':'M_Lab_Document_Paper'}.items()};mats['glass']=unreal.load_asset('/Game/SketchFab/factory_door_16_mb/Materials/glass')
def box(label,p,d,mat='metal',yaw=0,shape=None,collision=True):
 a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('R01_RefMatch_'+label);a.set_folder_path('Facility/Room01_ReferenceMatch');a.static_mesh_component.set_static_mesh(shape or cube);a.set_actor_scale3d(unreal.Vector(*(v/100 for v in d)));a.static_mesh_component.set_material(0,mats[mat]);a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS if collision else unreal.CollisionEnabled.NO_COLLISION);out['created'].append(a.get_actor_label());return a
def fitted(label,path,p,h,yaw=0):
 m=unreal.load_asset(path)
 if not m:return
 b=m.get_bounds();s=h/(b.box_extent.z*2);t=math.radians(yaw);v=b.origin*s;o=unreal.Vector(v.x*math.cos(t)-v.y*math.sin(t),v.x*math.sin(t)+v.y*math.cos(t),(b.origin.z-b.box_extent.z)*s);a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p)-o,unreal.Rotator(yaw=yaw));a.set_actor_label('R01_RefMatch_'+label);a.set_folder_path('Facility/Room01_ReferenceMatch');a.static_mesh_component.set_static_mesh(m);a.set_actor_scale3d(unreal.Vector(s,s,s));a.static_mesh_component.set_collision_profile_name('BlockAll');out['created'].append(a.get_actor_label());return a
def light(label,p,color,power,radius):
 a=sub.spawn_actor_from_class(unreal.PointLight,unreal.Vector(*p));a.set_actor_label('R01_RefMatch_'+label);a.set_folder_path('Facility/Room01_ReferenceMatch/Lighting');c=a.point_light_component;c.set_light_color(unreal.LinearColor(*color));c.set_intensity(power);c.set_attenuation_radius(radius);c.set_cast_shadows(False)
def text(label,value,p,size=16,yaw=-90):
 a=sub.spawn_actor_from_class(unreal.TextRenderActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('R01_RefMatch_'+label);a.set_folder_path('Facility/Room01_ReferenceMatch/Records');a.text_render.set_text(value);a.text_render.set_world_size(size);a.text_render.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER);out['created'].append(a.get_actor_label());return a

mats['wall']=unreal.load_asset(G+'M_R01_Aged_Concrete');mats['floor']=unreal.load_asset(G+'M_Facility_Floor_WorldScale');assert all(mats.values())
cx,cy,floor=-1530,-5310,720
actors=list(sub.get_all_level_actors());out['protected']=[{'name':a.get_name(),'label':a.get_actor_label(),'p':list(a.get_actor_location().to_tuple())} for a in actors if a.get_actor_label().startswith(('Floor_','Ceiling_','Wall_','Stair_')) or a.get_class().get_name().startswith('BP_')]
# Superseded circular landmark only: keep old pieces recoverable and remove their collision.
for a in actors:
 n=a.get_actor_label()
 if n=='R01_Research_Dais' or n.startswith(('R01_Dais_','R01_Ref_Central_Grille_','R01_Ref_Floor_Lamp_')):
  a.set_actor_hidden_in_game(True);a.set_is_temporarily_hidden_in_editor(True);a.set_actor_enable_collision(False);out['hidden_superseded'].append(n)
  if isinstance(a,unreal.Light):a.light_component.set_intensity(0)
# Merged repeated geometry reduces actor and draw-call counts.
def merged(name,parts,mat):
 path=G+'SM_R01_RefMatch_'+name;m=unreal.load_asset(path)
 if not m:
  dm=unreal.DynamicMesh()
  for pos,size,yaw in parts:
   t=unreal.Transform(location=unreal.Vector(*pos),rotation=unreal.Rotator(yaw=yaw));unreal.GeometryScript_Primitives.append_box(dm,unreal.GeometryScriptPrimitiveOptions(),t,*size,origin=unreal.GeometryScriptPrimitiveOriginMode.CENTER)
  opts=unreal.GeometryScriptCreateNewStaticMeshAssetOptions();opts.enable_collision=False
  m,status=unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(dm,path,opts);assert m,str(status);m.set_material(0,mats[mat]);unreal.EditorAssetLibrary.save_loaded_asset(m,False)
 a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(cx,cy,floor));a.set_actor_label('R01_RefMatch_'+name);a.set_folder_path('Facility/Room01_ReferenceMatch/Mechanism');a.static_mesh_component.set_static_mesh(m);a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION);out['created'].append(a.get_actor_label());return a
frame=[];grates=[];hazard=[];plates=[]
for radius in [280,302,510,658]:
 for i in range(96):
  t=2*math.pi*i/96;frame.append(((radius*math.cos(t),radius*math.sin(t),5),(2*math.pi*radius/96+1,8,5),math.degrees(t)+90))
for i in range(24):
 t=2*math.pi*i/24;angle=math.degrees(t)
 plates.append(((588*math.cos(t),588*math.sin(t),1),(150,153,2),angle))
 for rr in range(525,651,15):grates.append(((rr*math.cos(t),rr*math.sin(t),4),(3,140,3),angle))
 frame.append(((587*math.cos(t),587*math.sin(t),6),(145,8,6),angle))
for i in range(-38,39):
 x=i*7
 if abs(x)<270:grates.append(((x,0,5),(3,2*math.sqrt(270**2-x*x),3),0))
frame.extend([((0,0,8),(12,550,6),0),((0,0,8),(550,12,6),0)])
for i in range(64):
 t=i*2*math.pi/64;hazard.append(((318*math.cos(t),318*math.sin(t),3),(24,12,2),math.degrees(t)+55))
merged('Annular_Dark_Deck',plates,'metal');merged('Concentric_Steel_Frames',frame,'steel');merged('Circular_Grilles',grates,'steel');merged('Safety_Ring',hazard,'yellow')
box('Inner_Mechanical_Recess',(cx,cy,721),(550,550,2),'metal',shape=cylinder,collision=False)
for i in range(8):
 t=2*math.pi*(i+.5)/8;x=cx+590*math.cos(t);y=cy+590*math.sin(t);yaw=math.degrees(t)+90
 box('Ring_Practical_Housing',(x,y,727),(100,45,12),'metal',yaw,collision=False);box('Ring_Practical_Diffuser',(x,y,734),(84,30,3),'light',yaw,collision=False)
 if i%2==0:light('Ring_Amber',(x,y,770),(1,.62,.28),45,340)
# Far wall focal group: paired glass chambers, with a sealed central service door.
for i,x in enumerate([cx-590,cx+590]):
 y=-6780
 box('Containment_Base',(x,y,745),(440,285,50));box('Examination_Deck',(x,y,778),(390,245,16),'steel')
 for dx in [-210,210]:
  for dy in [-130,130]:box('Containment_Upright',(x+dx,y+dy,890),(20,20,280),'steel')
 for z in [790,1025]:
  for dy in [-130,130]:box('Containment_Crossmember',(x,y+dy,z),(440,20,18),'metal')
 box('Containment_Back',(x,y-130,900),(400,10,220),'metal')
 box('Containment_Front_Glass',(x,y+126,900),(395,2,220),'glass')
 for dx in [-205,205]:box('Containment_End_Glass',(x+dx,y,900),(2,240,220),'glass')
 box('Containment_Canopy',(x,y,1043),(455,300,25),'metal')
 box('Empty_Examination_Pad',(x,y,810),(270,145,50),'metal')
 for dx in [-100,100]:box('Restraint',(x+dx,y,840),(12,150,8),'steel')
 box('Containment_Cool_Strip',(x,y+60,1015),(350,12,8),'light',collision=False);light('Containment_Cool',(x,y+10,950),(.35,.65,1),90,420)
 box('Status_Console',(x+225,y+130,900),(28,25,90),'metal');box('Status_Indicator',(x+225,y+145,925),(15,3,12),'red' if i else 'screen',collision=False)
 text('Containment_ID','Z-13 / A-01 / OBSERVATION' if i==0 else 'Z-13 / B-02 / CONTAINMENT ALERT',(x,y+145,1010),12,90)
 fitted('Chamber_Research_Desk','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(x,y+285,720),90)
 fitted('Chamber_Research_Display','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(x,y+285,810),42)
 for dx in [-65,65]:box('Bench_Control',(x+dx,y+312,816),(22,16,4),'screen',collision=False)
for x in [cx-165,cx+165]:box('Rear_Service_Pier',(x,-7040,960),(65,100,480),'wall')
box('Rear_Sealed_Service_Door',(cx,-7055,895),(260,20,350),'metal');box('Rear_Service_Lintel',(cx,-7040,1140),(390,100,55),'steel')
text('Rear_Door_ID','Z-13 / SEALED SERVICE ACCESS',(cx,-7035,1110),16,90)
# Large front consoles frame the central mechanism without occupying stair or side route.
for i,x in enumerate([cx-650,cx+650]):
 y=-4190
 fitted('Front_Research_Console','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(x,y,720),90)
 for dx in [-50,50]:fitted('Dual_Monitor','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(x+dx,y,810),45,-10 if i else 10)
 fitted('Research_Chair','/Game/Art/PolyHaven/SchoolChair_01/SM_SchoolChair_01',(x,y+95,720),95,180)
 for dx in [-50,0,50]:box('Abandoned_Research_Paper',(x+dx,y+18,812),(24,30,1),'paper',dx/10,collision=False)
 light('Console_Cool_Task',(x,y,1000),(.4,.65,1),45,360)
# Layered wall panels are restricted to intact wall segments; retain the east Room02 opening.
for side in [-1,1]:
 x=cx+side*1268
 for y in [-6810,-6170,-4490,-3780]:
  if side>0 and -5565<y<-4755:continue
  box('Recessed_Wall_Panel',(x,y,950),(10,250,350),'metal');box('Wall_Panel_Upper_Trim',(x-side*12,y,1125),(24,270,22),'steel')
 for y in [-6600,-6000,-4500,-3800]:
  box('Structural_Pier',(x-side*22,y,960),(60,80,480),'wall');box('Pier_Foot',(x-side*27,y,750),(80,100,60),'steel')
 for y in [-6270,-4650]:
  box('Warm_Wall_Fixture',(x-side*50,y,1040),(25,40,85),'metal');box('Warm_Wall_Diffuser',(x-side*66,y,1040),(4,25,65),'light',collision=False);light('Warm_Wall_Light',(x-side*95,y,1020),(1,.62,.3),35,360)
# Both front side doors are sealed landmarks on existing solid wall, not false exits.
door_mesh=unreal.load_asset(G+'SM_R04_Reinforced_Storage_Leaf')
for x in [cx-850,cx+850]:
 if door_mesh:
  a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(x,-3552,870));a.set_actor_label('R01_RefMatch_Sealed_Side_Door');a.set_folder_path('Facility/Room01_ReferenceMatch');a.static_mesh_component.set_static_mesh(door_mesh);a.set_actor_scale3d(unreal.Vector(1.4,1,1.2));a.static_mesh_component.set_collision_profile_name('BlockAll')
 for dx in [-110,110]:box('Side_Door_Jamb',(x+dx,-3560,880),(25,55,320),'steel')
 box('Side_Door_Lintel',(x,-3560,1040),(245,55,25),'steel');box('Door_Alarm_Housing',(x,-3590,1070),(95,16,20));box('Door_Alarm_Lens',(x,-3600,1070),(75,3,10),'red',collision=False);light('Red_Door_Accent',(x,-3680,1040),(1,.025,.005),28,320)
 box('Door_Reader',(x+145,-3565,870),(25,20,45));box('Reader_Status',(x+145,-3577,880),(12,3,8),'red',collision=False)
 text('Sealed_Door_Label','RESTRICTED / SEALED',(x,-3595,1115),12,-90)
# Preserve the broad established stair, add attached-looking industrial rail structure.
stairs=[a for a in sub.get_all_level_actors() if a.get_actor_label().startswith('Stair_Main_Stair_Plan_Link_')]
top_points=[]
for a in sorted(stairs,key=lambda a:a.get_actor_location().y):
 o,e=a.get_actor_bounds(False);top_points.append((o.y,o.z+e.z))
for side in [-1,1]:
 x=cx+side*390
 for idx,(y,z) in enumerate(top_points):
  if idx%4==0:box('Stair_Rail_Post',(x,y,z+50),(8,8,100),'steel')
 for (y,z),(y2,z2) in zip(top_points,top_points[1:]):
  p=unreal.Vector(x,y,z+98);q=unreal.Vector(x,y2,z2+98);d=q-p;a=box('Stair_Handrail',tuple(((p+q)*.5).to_tuple()),(7,7,d.length()),'steel',shape=cylinder,collision=False);a.set_actor_rotation(unreal.MathLibrary.make_rot_from_z(d),True)
# Surface cables remain low and nonblocking; all connections follow perimeter equipment.
for points in [[(-2100,-6495),(-2370,-6270),(-2530,-5800)], [(-940,-6495),(-660,-6280),(-450,-5880)], [(-2180,-4190),(-2450,-4350),(-2690,-4590)]]:
 for (x,y),(xx,yy) in zip(points,points[1:]):
  p=unreal.Vector(x,y,724);q=unreal.Vector(xx,yy,724);v=q-p;a=box('Floor_Cable',tuple(((p+q)*.5).to_tuple()),(3,3,v.length()),'metal',shape=cylinder,collision=False);a.set_actor_rotation(unreal.MathLibrary.make_rot_from_z(v),True)
# Existing ceiling and all old connected architecture retain visibility and collision.
for a in sub.get_all_level_actors():
 if a.get_actor_label()=='Ceiling_009':a.set_is_temporarily_hidden_in_editor(False);a.set_actor_hidden_in_game(False)
 if a.get_actor_label().startswith('R01_RefMatch_') and isinstance(a,unreal.StaticMeshActor) and a.static_mesh_component.get_collision_enabled()!=unreal.CollisionEnabled.NO_COLLISION:a.static_mesh_component.set_collision_profile_name('BlockAll')
out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);out['mechanism_center']=[cx,cy,floor];out['mechanism_diameter_cm']=1324;out['hall_footprint_cm']=[2580,3540];out['protected_route_note']='Original outer walls, floor, ceiling, stair and east Room02 portal retained. Added front doors and rear service door remain sealed against existing walls.'
(R/'r01-new-reference-build-result.json').write_text(json.dumps(out,indent=2))

